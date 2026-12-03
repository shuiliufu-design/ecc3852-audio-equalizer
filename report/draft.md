# Audio Equalizer for Music: Analysis and a Three-Band IIR Design

**Working draft, updated 3 December 2026.** Sections 3 and 6 report whole-song measurements on the user-supplied 128 kbps MP3 of Bruno Mars's “Runaway Baby.” Section 7 records a live player rehearsal using the 22 s excerpt. Release and acquisition provenance, listener observations and longer playback checks are pending. Group members: `[TO FILL — names, student IDs and actual contributions]`.

## 1. Introduction and objectives

This project develops a Python workflow for analysing audio and adjusting its spectral balance with independently controlled bass, mid and treble filters. The objectives are to locate sample peaks, describe time-varying spectral content, implement an inspectable digital equalizer, and compare the original and processed signals using reproducible measurements. The player reuses the same causal filtering core.

The three-control design follows the conventional tone-control structure discussed by Välimäki and Reiss [R5]. More recent work explores multi-shelf graphic equalization [R6] and real-time linear-phase octave equalization [R7]. These provide design context; the present implementation does not reproduce those systems or inherit their reported performance.

The selected song is “Runaway Baby” by Bruno Mars. The complete supplied recording is analysed to locate song-wide events and compare three controlled changes: bass +6 dB, mid −6 dB and treble +6 dB, each against a flat reference. This tests the response of the implemented controls on music without assuming that any setting improves perceived quality. A separate 22 s passage, 0:29–0:51 in the source, is reserved for the live demonstration; it does not replace the whole-song analysis.

## 2. Input and analysis methodology

### 2.1 Software and source preservation

The saved music run records Python **3.12.16**, NumPy 2.5.4, SciPy 1.18.1, Matplotlib 3.11.2 and SoundFile 0.14.0 in `outputs/music/bruno_mars_runaway_baby/full_song/results.json`. The historical synthetic run used Python 3.12.14. The lock file records package versions; each result file records its own runtime. Online documentation is cited separately with its access date.

Audio is decoded to a float64 array of shape samples × channels at its actual sample rate. The offline pipeline applies no resampling, waveform downmix, automatic loudness normalization or limiter. The original file is retained and its SHA-256 is checked before and after processing. A requested segment start is rounded down to a sample; duration is rounded to a sample count and limited by the file end. Metadata records the actual start and end-exclusive samples and times.

All reported event times initially refer to the first sample of the selected segment. Original-file time is obtained by adding the saved `source.start_s`. For the whole-song run this offset is zero, so the event times in §3 are also source-file times. Empty, complex or non-finite audio and invalid settings are rejected. Analysis requires at least two samples.

| Input property | Whole-song experiment |
| --- | --- |
| Song / performer | “Runaway Baby” / Bruno Mars |
| File | `audio/original/Runaway Baby - Bruno Mars.mp3` |
| Encoding | MPEG Layer III (MP3), **128 kbps**, lossy |
| Decoded sample rate / channels | 44,100 Hz / 2 |
| Samples per channel | 6,543,118 |
| Analysis range | [0, 6,543,118) samples; [0, 148.370023) s (**148.370 s**, rounded) |
| Source identity | SHA-256 `c697b024666324263c4812e6dae03f99f6a5cb1f83b6d79888ce2e683efa6274` |
| Review state | Computation completed; release/acquisition provenance pending |

The user supplied the complete MP3. Embedded tags identify the title, performer and *Doo-Wops & Hooligans (Deluxe Version)* album, but tags do not authenticate a release or distributor. The selection record [music_review_runaway_baby.json](music_review_runaway_baby.json) preserves this distinction; its external reference URL is not established as the source of the analysed bytes. These measurements describe this particular decoded MP3, not an independently verified lossless master. `[TO FILL — confirmed release/distributor and acquisition details.]`

### 2.2 Sample amplitude and time-domain measures

For sample array \(x[n,c]\), the absolute peak is

\[
P=\max_{n,c}|x[n,c]|.
\]

The implementation retains its signed sample value, zero-based sample index, one-based channel and time \(n/F_s\). Ties select the earliest sample and then the lowest channel index. The maximum signed sample is reported separately. Aggregate RMS is

\[
x_{\mathrm{RMS}}=\sqrt{\frac{1}{NC}\sum_{n=0}^{N-1}\sum_{c=1}^{C}x[n,c]^2}.
\]

Per-channel RMS and DC means are also recorded. Amplitude is expressed relative to digital full scale (FS), without acoustic calibration. RMS is not a perceptual loudness measurement.

### 2.3 Time-frequency representation

`analyze_audio` uses `ShortTimeFFT` [R3] with a periodic Hann window and one-sided PSD scaling. With the current/default settings, let \(L=\min(N,\max(2,\operatorname{round}(0.030F_s)))\), hop \(H=\max(1,\operatorname{round}(0.25L))\), and FFT length \(M\) be the next power of two at least \(L\). Window duration and overlap are configurable. Only complete windows inside the selected audio are included; the final incomplete window is omitted. Frame \(m\) is timestamped at \((mH+\lfloor L/2\rfloor)/F_s\).

For each channel, windowed DFT power is normalized by \(F_s\sum_n w[n]^2\), with interior positive-frequency bins doubled. DC and the Nyquist bin are not doubled. The channel powers are then averaged:

\[
\overline{S}[k,m]=\frac{1}{C}\sum_{c=1}^{C} S_c[k,m].
\]

Averaging powers avoids cancellation of opposite-phase stereo waveforms. It produces an aggregate spectrum, not a channel-specific event location. PSD units are FS²/Hz; logarithmic figures use \(10\log_{10}(\overline{S}/(1\,\mathrm{FS}^2/\mathrm{Hz}))\).

| Parameter | Whole-song MP3 run | Historical synthetic run |
| --- | ---: | ---: |
| Sample rate | 44,100 Hz | 44,100 Hz |
| Hann window | 1,323 samples = 30 ms | Same |
| Hop / actual overlap | 331 samples / 74.9811% | Same |
| FFT length / bin spacing | 2,048 / 21.533203125 Hz | Same |
| Frame spacing | 7.505668934 ms | Same |
| Complete frames | 19,764 | 1,595 |

A 30 ms window retains short-time variation across the 148.370 s recording while resolving broad spectral regions for the three controls. It is an engineering compromise, not a music-specific optimum established by a window-length comparison. The 7.51 ms frame spacing is not event-time accuracy. Zero padding gives a denser frequency grid without improving the resolving power of the 30 ms observation.

All 19,764 frames are used for the numerical event estimates. For the long-track spectrogram only, the drawing routine groups them into 1,200 displayed time intervals and retains the maximum PSD at each frequency within each interval. A displayed column spans approximately 0.124 s and may combine peaks occurring at different frame times. It is a peak-preserving overview, not a time average or a single-frame spectrum; exact event timestamps come from the saved full-resolution results. The waveform is also drawn using sampled display points, while its peak marker comes from the full sample search.

### 2.4 Two distinct frequency/time descriptors

Because the assignment's maximum-frequency/energy wording is ambiguous, two operational measures are retained. They are project definitions, subject to clarification by the lecturer.

1. **Strongest time-frequency PSD bin:** \((k_*,m_*)=\arg\max_{k,m}\overline{S}[k,m]\). Report its frequency, window-center time and PSD. This is not integrated total energy.
2. **Highest significant frequency bin:** find the highest \(k\) for which at least one frame satisfies \(\overline{S}[k,m]\geq S_{\max}10^{T/10}\), with initial threshold \(T=-40\) dB. At that frequency, report the time of the maximum PSD frame, not its first threshold crossing.

The threshold is relative to **each analysed signal's own** global spectrogram peak. Noise, leakage, window choice and EQ-induced changes of that peak can alter the estimate. It is neither a guaranteed physical bandwidth nor simply \(F_s/2\). Silence returns null spectral events rather than invented frequencies. The song result in §3 uses the saved −40 dB threshold; a comparison across alternative thresholds has not been performed for this report.

### 2.5 Recording-wide PSD and band power proportions

Welch PSD [R4] uses Hann segments of \(\min(N,8192)\) samples, half-segment overlap, `detrend=False` and density scaling. Per-channel estimates are averaged. The recording-wide dominant frequency is the maximum Welch bin, distinct from the strongest short-time bin.

The low/mid/high analysis intervals are [0,200), [200,4000) and [4000,\(F_s/2\)] Hz. Each reported proportion is the sum of Welch PSD bins in an interval divided by the sum over all bins. The constant bin width cancels in this ratio. These are relative power proportions, not absolute acoustic energies or ideal filterbank outputs. A proportion may increase merely because another band is attenuated.

## 3. Whole-song analysis: “Runaway Baby”

### 3.1 Sample peak and signal level

The maximum absolute amplitude of the decoded full recording is **1.154797316 FS**, with signed sample value **+1.154797316 FS**, at zero-based sample **3,841,517**, **channel 1**, time **87.109229 s** (1:27.109). It is also the largest signed sample. The location is relative to the start of the original MP3, not the 29–51 s demonstration excerpt.

The aggregate RMS is **0.308405532 FS**; channel 1 and channel 2 RMS values are **0.313010041** and **0.303731229 FS**, respectively. Their DC means are approximately −8.2912×10⁻⁵ and −1.0980×10⁻⁴ FS. These describe digital level, without calibration to sound pressure or perceptual loudness.

The decoded float signal exceeds the nominal ±1 FS reference. Floating-point processing preserves these samples; this observation alone does not establish clipping in the source master, corruption or audible distortion. It makes explicit headroom management necessary before PCM export (§6.3).

![Whole-song waveform and Welch PSD for Bruno Mars's Runaway Baby](figures/runaway_baby_full_song/01_original_analysis.png)

**Figure M1.** Full **148.370 s** recording (148.370023 s at sample precision) of the supplied 128 kbps MP3. The upper panel shows both channels and marks the sample peak found using all samples. The lower panel shows Welch PSD averaged across channel powers, in dB re 1 FS²/Hz, before common export attenuation. Display sampling of the waveform does not change the numerical peak search. The source-review wording in the original figure is retained because release provenance remains pending.

### 3.2 Strongest time-frequency point and highest significant frequency

| Descriptor | Saved whole-song result |
| --- | --- |
| Strongest channel-mean STFT PSD bin | **818.261719 Hz at 25.249048 s** |
| PSD at the strongest bin | 0.005651543001 FS²/Hz |
| Highest significant frequency at −40 dB | **16,472.900391 Hz (16.473 kHz) at 47.413288 s** |
| PSD at that highest-frequency event | 6.850938822×10⁻⁷ FS²/Hz |
| Global PSD threshold used | 5.651543001×10⁻⁷ FS²/Hz |
| Nyquist limit | 22,050 Hz |

The highest significant frequency is the highest FFT bin that passes the relative threshold in any complete window. Its reported time, 47.413288 s (0:47.413), is the center of the strongest window **at that frequency**, not its first occurrence. Both spectral event estimates use the arithmetic mean of per-channel powers and therefore have no single-channel attribution.

The two descriptors answer different questions: the strongest time-frequency component does not set the upper significant frequency. In particular, **16.473 kHz is a threshold-dependent estimate for this decoded MP3**, not the recording's exact physical bandwidth, an authenticated master cutoff, or a consequence established solely from its 128 kbps encoding. Finite-window leakage, coding and noise can affect the estimate. The six-decimal tabulation preserves the saved grid values; it does not imply frequency resolution finer than the 21.533203 Hz FFT spacing or exact event localization within a 30 ms window.

### 3.3 Recording-wide spectral balance

The recording-wide Welch PSD has its largest bin at **69.982910 Hz**. This differs from the strongest STFT bin because Welch averages over time and uses 8,192-sample segments with a different frequency grid.

| Welch analysis interval | Share of total PSD-bin power |
| --- | ---: |
| Low: [0, 200) Hz | **37.64%** |
| Mid: [200, 4,000) Hz | **58.95%** |
| High: [4,000, 22,050] Hz | **3.41%** |

The mid-band interval contributes the largest recording-wide share, followed by the low band. These figures support a comparison of a low shelf, a mid peaking cut and a high shelf on the selected input; they do not establish an instrument identity or a preferred sound. Figure M4 provides the common-scale time-frequency overview, while §6 quantifies the resulting changes.

## 4. Equalizer design and implementation

### 4.1 Topology and initial parameters

Three second-order sections are cascaded: low shelf → peaking mid band → high shelf. The design uses the RBJ biquad equations documented in the W3C *Audio EQ Cookbook* [R1]. The tone-control discussion in [R5, §6.1] provides context for this simple structure. The song experiment retains the initial frequencies and Q to compare one control at a time on a fixed design. Its substantial measured low/mid power and smaller high-band share (§3.3) make the three contrasts informative, but no tuning experiment has established these parameters as optimal for this song.

| Control | Structure | Frequency interpretation | Initial value | Gain range |
| --- | --- | --- | ---: | ---: |
| Bass | Low shelf, slope S=1 | Midpoint between shelf levels in dB | 200 Hz | −12 to +12 dB |
| Mid | Peaking, Q=1 | Peak/cut center | 1,000 Hz | −12 to +12 dB |
| Treble | High shelf, slope S=1 | Midpoint between shelf levels in dB | 4,000 Hz | −12 to +12 dB |

The frequencies are not brick-wall crossover boundaries. For an isolated +6 dB shelf its control frequency has +3 dB gain; full shelf gain occurs toward the appropriate spectral end. The isolated mid filter has its requested gain at 1 kHz. Each gain changes only its own section, while section responses overlap in frequency. The combined response is therefore evaluated explicitly.

IIR sections provide a compact causal structure for the intended streaming reuse. No comparative FIR benchmark or measured CPU/latency advantage of this IIR design has been established here. The device-reported output latency in §7 is a separate observation. The choice accepts a non-linear phase response; linear-phase alternatives have their own implementation and latency considerations [R7].

### 4.2 Coefficients and transfer function

For gain \(G\) dB and control frequency \(f_0\), define \(A=10^{G/40}\), \(\omega_0=2\pi f_0/F_s\), and \(c=\cos\omega_0\). For the peaking section, \(\alpha=\sin\omega_0/(2Q)\):

\[
\mathbf b=[1+\alpha A,\;-2c,\;1-\alpha A],\qquad
\mathbf a=[1+\alpha/A,\;-2c,\;1-\alpha/A].
\]

For shelves with S=1, \(\alpha=\sin\omega_0/\sqrt{2}\), \(\beta=2\sqrt{A}\alpha\), \(u=A+1\), \(v=A-1\). The low-shelf coefficients are

\[
\begin{aligned}
\mathbf b_L&=A[u-vc+\beta,\;2(v-uc),\;u-vc-\beta],\\
\mathbf a_L&=[u+vc+\beta,\;-2(v+uc),\;u+vc-\beta].
\end{aligned}
\]

The high-shelf coefficients are

\[
\begin{aligned}
\mathbf b_H&=A[u+vc+\beta,\;-2(v+uc),\;u+vc-\beta],\\
\mathbf a_H&=[u-vc+\beta,\;2(v-uc),\;u-vc-\beta].
\end{aligned}
\]

Every section is divided by its own \(a_0\) and stored as \([b_0,b_1,b_2,1,a_1,a_2]\). Its transfer function and the total response are

\[
H_i(z)=\frac{b_{0i}+b_{1i}z^{-1}+b_{2i}z^{-2}}{1+a_{1i}z^{-1}+a_{2i}z^{-2}},\qquad
H(z)=H_L(z)H_M(z)H_H(z).
\]

Zero-gain sections are explicitly replaced with `[1,0,0,1,0,0]`, ensuring exact flat filtering rather than relying on numerical pole-zero cancellation. With all sections active the cascade has up to sixth-order numerator and denominator; the single-band demonstration presets have two identity sections.

The following active rows are copied from the saved **synthetic** run at 44.1 kHz; rounded values are for exposition. Full precision and all three rows per preset remain in `results.json:presets.*.sos`.

| Preset / active section | b0 | b1 | b2 | a1 | a2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bass_boost / low shelf +6 dB | 1.007017440 | −1.965814454 | 0.959924831 | −1.966095739 | 0.966660986 |
| mid_cut / peaking −6 dB | 0.954535451 | −1.799290976 | 0.863173510 | −1.799290976 | 0.817708962 |
| treble_boost / high shelf +6 dB | 1.742695375 | −2.322910674 | 0.880675015 | −1.089276603 | 0.389736320 |

### 4.3 Causal processing and stability

`apply_equalizer` uses a single causal `sosfilt` pass [R2] along the sample axis with zero initial state. It does not use forward/backward filtering. Design checks reject non-finite coefficients and any denominator root with magnitude at least one. The response utility evaluates the total SOS response on 4,096 points including DC and Nyquist; displayed curves are magnitude in dB, not measured acoustic responses.

`EqualizerProcessor` retains two delay states per section per channel, with state shape `(3,2,channels)`. Reusing the instance across blocks preserves filter history. `reset()` clears it for a new stream or seek. This core processor has fixed settings; the separate player layer handles gain transitions using multiple core instances, as described in §7.

When a segment is filtered independently, zero initial state does not reproduce filtering the full song before cropping. Startup transients and causal phase shifts must be considered in interpreting peaks and segment boundaries. The current output has the input length and does not append the filter's decay tail.

### 4.4 Shared export attenuation

Let \(P_{\max}\) be the largest absolute sample across the unprocessed segment and all raw preset outputs. The common export gain is

\[
g=\begin{cases}\min(1,0.95/P_{\max}),&P_{\max}>0,\\1,&P_{\max}=0.\end{cases}
\]

The same gain is applied to `comparison_original.wav` and every preset before PCM24 export. No preset is normalized separately and quiet audio is not boosted. The plots and `raw_analysis` describe signals **before** this shared attenuation. Decoded WAV peaks are separately saved as `presets.*.export.decoded_peak`. In the preserved schema-1 evidence under `outputs/demo/`, CSV `export_peak_fs` is the pre-quantization prediction. New schema-2 runs use explicit CSV columns `estimated_export_peak_fs` and `decoded_export_peak_fs`; the latter is measured from the saved WAV. Original comparison WAV decoding is recorded as `export.original_comparison_decoded_peak`. This field clarification does not change the filter or the baseline measurements in §5; see `INTEGRATION_REVIEW.md`.

This is a sample-peak export policy, not a true-peak or perceptual loudness guarantee. PCM quantization and playback reconstruction are separate considerations. The common gain preserves relative preset levels but does not loudness-match a listening comparison.

## 5. Synthetic verification — existing evidence only

### 5.1 Known signal and figures

The 12 s stereo PCM24 input has 529,200 samples at 44.1 kHz. It contains 100 Hz during 0–4 s, 1 kHz during 4–8 s and 8 kHz during 8–12 s, with 50 ms fades and a quiet 250–10,000 Hz linear chirp. Right-channel tones have 0.8 times left amplitude and a 0.4 rad phase offset. These are generated components, not music or identified instruments.

Existing figure evidence (all explicitly labelled SYNTHETIC DEMO):

- **S1** `outputs/demo/01_original_analysis.png`: per-channel waveform, marked sample peak and channel-mean Welch PSD.
- **S2** `outputs/demo/02_equalizer_responses.png`: theoretical total magnitude responses. Each non-flat preset has one active section, so it also illustrates that section's isolated response.
- **S3** `outputs/demo/03_psd_comparison.png`: original/processed Welch PSD before shared attenuation, on common axes.
- **S4** `outputs/demo/04_spectrogram_comparison.png`: original and four presets using the same PSD color scale. The 80 dB displayed color span and numerical display floor do not define measured noise levels.

### 5.2 Saved measurements

The input absolute peak is **0.164999008 FS**, with signed value **−0.164999008**, at sample **146,302**, channel **1**, time **3.317505669 s**. Aggregate RMS is **0.073667331 FS**. The strongest short-time PSD bin is **107.666016 Hz at 0.135079365 s**; the highest significant bin at −40 dB is **10,012.939453 Hz at 11.971519274 s**. The latter is a finite-window threshold estimate; it does not establish a physical component above the chirp endpoint. The recording-wide Welch maximum is **102.282715 Hz**, reflecting a different estimator and grid from the spectrogram.

| Setting | Bass/mid/treble (dB) | Raw peak (FS) | Raw RMS (FS) | Decoded EQ WAV peak (FS) |
| --- | --- | ---: | ---: | ---: |
| Original | — | 0.164999008 | 0.073667331 | — |
| Flat | 0 / 0 / 0 | 0.164999008 | 0.073667331 | 0.164999008 |
| Bass boost | +6 / 0 / 0 | 0.302874465 | 0.115992617 | 0.302874446 |
| Mid cut | 0 / −6 / 0 | 0.162942535 | 0.064294353 | 0.162942529 |
| Treble boost | 0 / 0 / +6 | 0.169118925 | 0.086126219 | 0.169118881 |

All comparisons use common export gain **1.0 (0 dB)** for this run. None of the raw preset samples reaches full scale. The changes are consistent with processing known synthetic components; they establish no song-specific or perceptual benefit. The dash in the original's decoded column means no decoded-peak field for the original is supplied in the result schema, rather than a zero value.

### 5.3 Automated validation and its scope

`outputs/validation.log` records the main conversation's actual command `.venv/bin/python run.py test`, **29 tests passed**, on 10 November 2026. The report preparation reviewed that log and the test definitions; it did not rerun the complete test suite. Independent read-only checks are recorded in `technical_review.md`.

The tests cover known-signal amplitude/time/channel location, independent FFT comparison, PSD normalization, opposite-phase channel power, threshold behaviour, silence and invalid inputs. Equalizer checks cover exact zero-gain identity, coefficient control independence, no channel crosstalk, steady-tone gain agreement, state reset and exact fixed-setting block/offline agreement. Stability tests cover the default frequencies/Q at 44.1 and 48 kHz for the −12/0/+12 dB gain combinations, not every possible frequency/Q combination. Pipeline checks cover source preservation, crop metadata, PCM24 quantization, config rejection and a loud synthetic case requiring common attenuation.

These baseline tests validate implemented numerical behaviour. They do not establish musical quality, all time-varying filter transitions, real device performance or end-to-end latency. The subsequent player tests and limited device checks are described separately in §7. The saved music-stage log, `outputs/music/bruno_mars_runaway_baby/validation.log`, records **55 tests passed in 1.537 s**; this report update reviewed that saved log without rerunning the suite. Earlier 29- and 53-test logs remain historical evidence. User feedback on synthetic comparisons exists in `listening_log.csv`; it is not a listening assessment of Runaway Baby.

## 6. Whole-song equalizer comparisons

### 6.1 Settings and measured digital levels

The complete decoded MP3 was passed through four settings with the same frequencies and analysis configuration: flat (0/0/0 dB), bass boost (+6/0/0 dB), mid cut (0/−6/0 dB) and treble boost (0/0/+6 dB). Figure M2 shows the theoretical responses calculated from the saved design; Figures M3–M4 show the audio measurements. Digital measurements are not acoustic or subjective quality ratings.

![Theoretical three-band IIR magnitude responses used for the whole-song comparison](figures/runaway_baby_full_song/02_equalizer_responses.png)

**Figure M2.** Total magnitude responses at 44.1 kHz for the four saved settings: 200 Hz low shelf, 1 kHz peaking section (Q=1) and 4 kHz high shelf. Each non-flat preset activates one section, so its plotted response is also that active section's isolated response. This is a theoretical filter response, not a measured change in the song's global RMS.

| Setting (bass / mid / treble dB) | Raw absolute peak (FS) | Raw RMS (FS) | RMS change vs flat (dB) | Decoded WAV peak (FS) |
| --- | ---: | ---: | ---: | ---: |
| Flat: 0 / 0 / 0 | 1.154797 | 0.308406 | 0.000 | 0.582215309 |
| Bass boost: +6 / 0 / 0 | 1.884281 | 0.434804 | +2.983 | 0.949999928 |
| Mid cut: 0 / −6 / 0 | 1.102691 | 0.265931 | −1.287 | 0.555944681 |
| Treble boost: 0 / 0 / +6 | 1.579067 | 0.321701 | +0.367 | 0.796120048 |

Raw values precede shared export attenuation. The original and flat results agree at the displayed precision; their exported WAV files are byte-identical. RMS changes are calculated from the unrounded saved values as `20*log10(RMS_preset/RMS_flat)`; they describe broadband digital level rather than gain at a control frequency or perceived loudness. The original comparison WAV has the same decoded peak as flat, **0.582215309 FS**.

The bass-boost absolute peak occurs at **44.119569 s in channel 1**, with signed value **+1.884281 FS**. The mid-cut peak occurs at **47.056984 s in channel 1**, with signed value **+1.102691 FS**. The treble-boost absolute peak occurs at **32.032562 s in channel 1**, with signed value **−1.579067 FS**. This last negative peak must not be confused with the largest signed sample. Causal phase and waveform changes can alter the time of the maximum sample; a raw peak is not a substitute for frequency-response analysis.

### 6.2 Spectral comparisons

![Whole-song Welch PSD before and after the three equalizer presets](figures/runaway_baby_full_song/03_psd_comparison.png)

**Figure M3.** Channel-mean Welch PSD for the complete supplied Runaway Baby MP3, before common export attenuation. The original and the three adjusted outputs share frequency and PSD axes; flat is omitted as an overlapping reference curve. The low shelf raises the low-frequency PSD, the peaking cut reduces the region around 1 kHz, and the high shelf raises the upper-frequency PSD. The common display floor does not measure the noise floor.

| Setting | Low share (%) | Mid share (%) | High share (%) |
| --- | ---: | ---: | ---: |
| Original / flat | 37.64 | 58.95 | 3.41 |
| Bass boost | 64.37 | 33.92 | 1.71 |
| Mid cut | 49.59 | 46.03 | 4.38 |
| Treble boost | 34.59 | 55.83 | 9.57 |

The intervals are the same as in §3.3. Bass boost increases broadband RMS by **2.983 dB** and the low-band share to **64.37%**. Mid cut reduces broadband RMS by **1.287 dB** and the mid-band share to **46.03%**. Treble boost increases RMS by **0.367 dB** while raising the high-band share to **9.57%**, consistent with the smaller initial contribution of this region. Shares are relative: the higher low/high proportions after mid cut do not demonstrate amplification of those bands.

The location of the strongest STFT point changes after the bass boost and mid cut:

| Setting | Strongest STFT bin (Hz) | Window-center time (s) |
| --- | ---: | ---: |
| Original / flat | 818.261719 | 25.249048 |
| Bass boost | 107.666016 | 55.099093 |
| Mid cut | 107.666016 | 55.099093 |
| Treble boost | 818.261719 | 25.249048 |

The original/flat maximum is near 818 Hz; low-frequency weighting and attenuation near 1 kHz change which event is strongest in the bass and mid outputs. This is a ranking of PSD events in the processed music, not a pitch shift. The threshold-based upper-frequency descriptor also changes:

| Setting | Highest significant frequency (Hz) | Window-center time (s) |
| --- | ---: | ---: |
| Original / flat | 16,472.900391 | 47.413288 |
| Bass boost | 14,211.914062 | 25.031383 |
| Mid cut | 16,472.900391 | 47.413288 |
| Treble boost | 16,494.433594 | 47.413288 |

Each −40 dB threshold is referenced to that output's own global spectrogram peak. In particular, the bass-boost estimate of **14.212 kHz** does not mean that the low shelf removed all higher-frequency content: raising the reference peak changes the absolute threshold. These conditional descriptors must not be interpreted as created components, removed signal components or a changed source bandwidth.

### 6.3 Headroom and export

The bass-boost raw peak, **1.884281023 FS**, sets the largest level across this comparison. The shared export gain is **0.5041710808763096**, or **−5.948441379 dB**. It is applied to the original reference and every preset; no individual output is normalized separately. The saved figures and raw analyses precede this gain. All five full-song WAVs contain **6,543,118 frames** at 44.1 kHz, stereo, PCM24.

Before attenuation, the flat, bass, mid and treble arrays contain **2,239, 403,859, 135 and 29,217** channel-samples with absolute value at least 1 FS, respectively. These counts are **not exported clipping counts**: the floating-point filter preserves headroom, and PCM export follows the explicit common attenuation. The largest decoded export peak is **0.949999928474 FS** for bass boost, approximately **7.15×10⁻⁸ FS below** the target 0.95 because of PCM24 quantization. The difference is below one quantization step (2⁻²³ FS), and every decoded export peak is below 1 FS. This is a sample-peak check, not a true-peak measurement or a guarantee about audible distortion.

### 6.4 Time-frequency overview

![Common-scale, peak-preserving whole-song spectrogram comparisons](figures/runaway_baby_full_song/04_spectrogram_comparison.png)

**Figure M4.** Whole-song STFT PSD for original, flat, bass boost, mid cut and treble boost, with shared axes and one common color scale in dB re 1 FS²/Hz. Analysis uses all **19,764** complete 30 ms Hann windows (hop 331 samples, FFT 2,048); the rendered overview retains the maximum PSD per frequency in each of **1,200** displayed time intervals. A column spans approximately **0.124 s** and is not a single instant or a time-average spectrum. Event frequencies and times in §3 come from the unaggregated numerical results, not visual readout of this overview. All panels precede export attenuation.

### 6.5 Provenance and listening status

The saved music result remains `signal_kind=user_audio` and `is_formal_music_experiment=false`; the separate review record says `analysis_completed_source_review_pending`. The measurements above are completed music calculations on the selected file. This wording does not turn the unverified release/acquisition source into an authenticated release, and the raw result flag is not manually changed.

`[TO FILL — listener, date, device, system volume, settings, observed changes and any audible artefacts during the Runaway Baby comparison.]`

## 7. Real-time Challenge and music rehearsal

### 7.1 Player design

During report preparation, the player conversation completed `PLAYER_HANDOFF.md` and saved its evidence separately under `outputs/player/`. The report subsequently reviewed that handoff, relevant player/GUI implementation and the saved logs; it did not rerun playback.

One worker loads the file, owns DSP/transport state and writes C-contiguous float32 blocks through blocking `sounddevice.OutputStream.write()`. There is no Python audio callback. Blocks normally contain 512 frames, with a shorter final block allowed. The Tk interface provides loading, play/pause/stop, three independent gain sliders, reset and an EQ bypass comparison; updates are submitted about every 40 ms in 0.5 dB steps. Bypass selects flat processing while retaining the slider values for restoration. Pause preserves filter state; stop aborts the stream and resets position/state.

For a new setting, a second core processor is warmed with available input history: at least 250 ms when available, extended using pole-decay estimates up to a 2 s cap. Both processors then run on the same input during a 30 ms sample-counted linear crossfade. Further changes are coalesced to the latest target after the active fade. Finite warm-up is not exact infinite-history equivalence or a strict transient-error guarantee.

Playback uses a fixed gain, default −18 dB. Transport operations apply approximately 10 ms amplitude ramps, and the final safety stage hard-clips samples to ±0.95 FS while counting affected channel-samples. The excerpt WAV already contains the offline shared export attenuation recorded in §6.

### 7.2 Historical synthetic device verification and scope

| Evidence | Recorded outcome |
| --- | --- |
| `outputs/player/validation.log` | 53 tests passed: original 29 plus 24 player tests; saved run 1.442 s |
| `device_check.json` | Synthetic input; MacBook Air speakers, 44.1 kHz, stereo, 512-frame blocks, −24 dB playback gain; parameter changes, pause/resume, stop/replay and full 12 s EOF drain passed |
| Underflows / safety activations | 0 / 0 during that recorded synthetic check |
| Largest recorded pre-clipping peak | 0.033816132 FS, after fixed playback gain and transport ramps; counters reset on stop |
| PortAudio-reported output latency | 246.258503 ms |
| Largest recorded block DSP/output-preparation time | 2.293500 ms; includes render, ramps, safety and float32 preparation, excluding blocking write |
| `gui_check.json` | Seven Tk widget/event checks passed using a simulated audio backend; screenshot review unavailable |

For \(B=512\) at 44.1 kHz, \(B/F_s=11.609977\) ms is the block duration. It is neither acoustic end-to-end latency nor a hard real-time guarantee. The device latency above is host-reported, not microphone-measured. Successful scripted device output and separate simulated-backend widget checks do not constitute a human evaluation of GUI/speaker interaction or audibility of transitions.

### 7.3 Runaway Baby rehearsal

The selected music passage is **0:29–0:51**, that is **[29.0, 51.0) s**, lasting **22 s**. The source sample interval is **[1,278,900, 2,249,100)** at 44.1 kHz, giving **970,200 frames**. Its separate outputs are in `outputs/music/bruno_mars_runaway_baby/demo_excerpt/`; this report's quantitative tables and Figures M1–M4 instead refer to the **full 148.370 s recording** (148.370023 s at sample precision). The excerpt's first sample is 29 s into the source, so add 29 s to any excerpt-relative timestamp. Each run computes its own shared attenuation; the excerpt's saved export settings must be used for the demonstration rather than assumed from the rounded whole-song gain.

On 3 December 2026, the MacBook Air speakers played two complete passes of the 22 s excerpt. The scripted check applied Bass +6 dB, Mid −6 dB and Treble +6 dB independently, and checked flat playback, restoration, pause/resume, reset, EOF replay and stop. The separate GUI rehearsal checked the visible English controls and confirmed that bypass preserved the slider setting during playback. [Device results](../outputs/player_music/runaway_baby_2026-12-03/device_check.json) · [Loaded player](../outputs/player_music/runaway_baby_2026-12-03/loaded_english_ui.png) · [Replay completion](../outputs/player_music/runaway_baby_2026-12-03/replay_ended.png)

| Music rehearsal measurement | Recorded value |
| --- | --- |
| Excerpt format and block size | Stereo PCM24, 44.1 kHz, 512 frames per block |
| Shared export gain and additional playback gain | −5.948442 dB and −18 dB |
| Scripted complete passes | 2 × 22 s |
| Output underflows and protected channel-samples | 0 and 0 |
| Highest peak before the protection stage | 0.110195 FS |
| PortAudio-reported output latency | 246.26 ms |
| Longest block preparation time, excluding the blocking write | 6.867 ms |

![English player with bypass active and the treble slider retained at +12 dB](../outputs/player_music/runaway_baby_2026-12-03/bypass_live.png)

**Figure M5.** The GUI rehearsal captured bypass during playback with the treble slider retained at +12 dB. The actual device metrics above describe the separate scripted rehearsal. Listener feedback, whole-song playback, classroom playback and acoustic latency measurements are pending. [Player rehearsal handoff](../PLAYER_RUNAWAY_BABY_HANDOFF.md) · [English demonstration guide](../docs/RUNAWAY_BABY_LIVE_DEMO.md)

[R7] concerns a different linear-phase IFIR system; its performance or listening outcomes are not transferred here. The assignment calls this functionality “Challenge” without specifying optional status, bonus marks or a scoring allocation.

## 8. Discussion and provisional conclusion

The selected MP3 has a mid-band-dominated Welch power distribution: **58.95%** from 200 Hz to 4 kHz, **37.64%** below 200 Hz and **3.41%** above 4 kHz. On this input, the isolated +6 dB bass shelf produces the largest broadband RMS increase (**+2.983 dB**) and raw peak (**1.884281 FS**). The −6 dB mid cut reduces broadband RMS by **1.287 dB** and changes the strongest STFT event from 818.262 Hz/25.249048 s to 107.666 Hz/55.099093 s. The +6 dB high shelf raises broadband RMS by **0.367 dB** and increases the high-band share to **9.57%**. These are measured digital effects of the controls, not evidence that one preset sounds better.

The whole-song peak at **87.109229 s**, strongest original STFT bin at **818.261719 Hz/25.249048 s**, and highest −40 dB significant bin at **16.473 kHz/47.413288 s** demonstrate why sample peaks, short-time PSD maxima and upper-frequency estimates must be reported separately. The bass-boost upper significant estimate is lower because the descriptor is conditional on the output's own global peak; it is not proof of a lower physical bandwidth. Full-resolution analysis supports these event locations; the aggregated spectrogram is an overview. Common attenuation of **−5.948441 dB** retains relative preset levels while providing PCM export headroom; it is not perceptual loudness matching.

The frequency estimates apply to the decoded 128 kbps MP3 and the chosen analysis window and threshold. Release and acquisition provenance, comparative tuning, listener observations and longer playback checks remain open. The music rehearsal measured a 22 s excerpt on one output device.

The complete supplied recording supports the numerical preset comparison, and the 22 s rehearsal verifies real-time interaction and replay on the tested output. Listener preference and operation on classroom equipment remain to be evaluated.

## References

Stable project keys are used during drafting; the final required citation style has not been specified. Bibliographic metadata, verification scope and source links are maintained in `references/verified_sources.md` and `references/references.bib`.

- **[R1]** W3C, *Audio EQ Cookbook*, Working Group Note, 8 June 2021. R. Toy, ed.; adapted from R. Bristow-Johnson. [Fixed version](https://www.w3.org/TR/2021/NOTE-audio-eq-cookbook-20210608/).
- **[R2]** The SciPy community, “scipy.signal.sosfilt,” *SciPy Manual*. [Official documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.sosfilt.html). Accessed 10 Nov. 2026.
- **[R3]** The SciPy community, “scipy.signal.ShortTimeFFT,” *SciPy Manual*. [Official documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.ShortTimeFFT.html). Accessed 10 Nov. 2026.
- **[R4]** The SciPy community, “scipy.signal.welch,” *SciPy Manual*. [Official documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.welch.html). Accessed 10 Nov. 2026.
- **[R5]** V. Välimäki and J. D. Reiss, “All About Audio Equalization: Solutions and Frontiers,” *Applied Sciences*, vol. 6, no. 5, art. 129, 2016. [doi:10.3390/app6050129](https://doi.org/10.3390/app6050129).
- **[R6]** S. J. Schlecht, T. Sinjanakhom and V. Välimäki, “Multi-shelf graphic equalizer,” *Signal Processing*, vol. 226, art. 109630, Jan. 2025. [doi:10.1016/j.sigpro.2024.109630](https://doi.org/10.1016/j.sigpro.2024.109630).
- **[R7]** V. Bruschi, S. Cecchi, A. Nicolini and V. Välimäki, “Real-Time Implementation of a Linear-Phase Octave Graphic Equalizer,” in *Proc. 27th Int. Conf. Digital Audio Effects (DAFx24)*, Guildford, UK, 2024, pp. 459–466. [Conference paper](https://www.dafx.de/paper-archive/2024/papers/DAFx24_paper_69.pdf).

## Appendix: reproducibility and submission — pending completion

The whole-song evidence consists of `outputs/music/bruno_mars_runaway_baby/full_song/results.json`, `summary.csv`, `config_used.json`, four original English figures and five WAVs. The reviewed source/result/configuration hashes, figure mapping, display limitations and derived RMS ratios are saved in [runaway_baby_evidence_inventory.json](runaway_baby_evidence_inventory.json). Figures M1–M4 are unchanged copies under `report/figures/runaway_baby_full_song/`. Earlier report versions and evidence remain historical records; none is relabelled as this experiment.

The main conversation's recorded commands were:

```sh
.venv/bin/python run.py process 'audio/original/Runaway Baby - Bruno Mars.mp3' --output outputs/music/bruno_mars_runaway_baby/full_song
.venv/bin/python run.py process 'audio/original/Runaway Baby - Bruno Mars.mp3' --start 29 --duration 22 --output outputs/music/bruno_mars_runaway_baby/demo_excerpt
```

This report update read the saved measurements, cross-checked CSV against JSON/configuration, reviewed all four figures, and checked source/result/configuration identities. Independent read-only checks of the WAV files confirmed the saved decoded peaks and lengths. It did not rerun whole-song DSP, the test suite, an audio device or a listening session. The saved music-stage test result is 55 passed in 1.537 s; it must not be described as 55 songs or device trials.

`[TO FILL — confirmed release/acquisition source, group members and actual contributions, Runaway Baby listener observations, longer and classroom playback checks, final code/version snapshot and report layout, original assignment PDF check, actual course deadline/Challenge arrangements and submission/signature confirmation.]`
