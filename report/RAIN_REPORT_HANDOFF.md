# Rain whole-song report update

Date: 3 December 2026 (Asia/Kuala_Lumpur). The report specialist updated the English draft from the saved full-song experiment. This handoff supersedes older statements that no song has been selected or that music results are entirely pending; the older synthetic evidence and handoffs remain historical records.

## Changed chapters

| Draft location | Change |
| --- | --- |
| Opening and §1 | Names David Tao's “找自己 (Rain)”; distinguishes whole-song numerical comparisons from the planned 27 s demonstration |
| §2.1 | Records 128 kbps lossy MP3, 44.1 kHz stereo, 13,437,564 samples per channel, 304.706667 s, input hash and unverified release/acquisition provenance; music Python version 3.12.16 |
| §2.3–2.4 | Adds 40,593 music STFT frames, full-resolution event calculation, 1,200-interval peak-PSD display aggregation and threshold limits |
| §3 | Writes the whole-song peak/time/channel, RMS/DC, strongest STFT point, −40 dB upper significant frequency/time and Welch band fractions |
| §4.1 | Explains fixed-control comparison rationale; does not claim optimized song-specific parameters |
| §5.3 | Keeps synthetic tests distinct; cites saved music-stage 55-pass log without claiming a rerun |
| §6 | Adds measured flat/bass/mid/treble comparisons, derived RMS differences, power proportions, event/peak locations, common attenuation and PCM24 quantization caveat |
| §7 | Retains historical synthetic device evidence; describes bypass and reserves source 83–110 s for the music demonstration, awaiting its evidence |
| §8 | Replaces the no-song conclusion with measured music findings, lossy-source/provenance limits and remaining perceptual evidence |
| Appendix | Adds experiment commands, evidence identity, figure mapping and outstanding submission items |

`report/README.md` now points to the current music deliverables; the internal requirements matrix and experiment plan also acknowledge the completed numerical write-up. `music_review_rain.json` changes only `completion.report_updated` to true after this update; provenance, listening, screenshot and longer-playback flags are not promoted. `rain_evidence_inventory.json` is a new music snapshot; the old `evidence_inventory.json` and `verification.json` are preserved.

## Figures referenced

| Figure | Original full-song output | Report copy / use |
| --- | --- | --- |
| M1 | `01_original_analysis.png` | `figures/rain_full_song/01_original_analysis.png`; §3.1, full waveform and Welch PSD |
| M2 | `02_equalizer_responses.png` | `figures/rain_full_song/02_equalizer_responses.png`; §6.1, theoretical responses |
| M3 | `03_psd_comparison.png` | `figures/rain_full_song/03_psd_comparison.png`; §6.2, measured PSD comparisons |
| M4 | `04_spectrogram_comparison.png` | `figures/rain_full_song/04_spectrogram_comparison.png`; §6.4, common-scale peak-PSD overview |

All four original figures were visually inspected, copied without alteration and given English captions. Their existing “USER AUDIO — review source before report” labels are retained. Figure M4 aggregates only the display; reported event values use all STFT frames. Current inline image paths are absolute for local preview; final document export should resolve the packaged copies under `figures/rain_full_song/`.

## Key measurements

- Whole-song decoded absolute peak: **+1.204724908 FS**, sample **11,543,739**, channel **2**, time **261.762789 s**.
- Strongest channel-mean STFT PSD bin: **86.132813 Hz at 39.614898 s**.
- Highest significant frequency at the saved −40 dB relative threshold: **16,559.033203 Hz at 199.095351 s**. Its time is the strongest window at that frequency, not first occurrence; the value is not a verified physical or codec cutoff.
- Whole-song shared export gain: **0.5153399972914989 (−5.758122983 dB)**, applied to original and every preset.
- Bass +6 dB / mid −6 dB / treble +6 dB give broadband RMS changes **+3.780 / −0.868 / +0.445 dB**, calculated from saved raw RMS values relative to flat.
- Bass export peak **0.950000047684 FS** differs from the 0.95 target by less than a PCM24 step; raw ≥1 FS sample counts are not exported clipping counts.

## Verification performed

The source MP3, full-song results and configuration hashes match the music review record. CSV level columns match JSON; derived RMS ratios and displayed percentages are calculated from unrounded saved values. Read-only WAV checks confirmed 44.1 kHz, stereo, PCM24, 13,437,564 frames and the saved decoded peaks; original comparison and flat are byte-identical. The music-stage log records **55 tests passed in 1.447 s**.

The report update did not rerun whole-song DSP, tests, GUI or device playback, and did not invent a listening session. It modified only files under `report/`; source code, shared configuration, references, original audio and experiment outputs were left unchanged. No new literature search was performed: existing R1–R7 remain method/background references, while music claims cite the saved local experiment.

## Still required

1. Verify release/distributor and acquisition details for the supplied MP3. Embedded tags and the reference URL do not authenticate the source of the analysed bytes. Keep `source_confirmed=false` and the raw result's `is_formal_music_experiment=false` until the appropriate review is completed.
2. Obtain player-specialist evidence for the **1:23–1:50 (27 s)** passage: device, playback gain/volume, slider/bypass settings, actual listening observations, screenshots, errors/overload and any longer playback check. The whole-song event times and gain are not excerpt values.
3. Keep prior synthetic user feedback separate from Rain listening. The existing historical synthetic device latency does not validate this music demonstration.
4. Confirm any final design refinements or alternative-window/threshold studies if performed; current settings support a fixed-design comparison, not optimality.
5. Complete group details/contributions, original assignment PDF verification, actual deadline/Challenge arrangements, final layout and submission materials. The current working draft is not a fully approved final report.

## Copyable integration summary

```text
Rain report update completed in report/. Read RAIN_REPORT_HANDOFF.md. draft.md now contains 128 kbps MP3 input/provenance scope, whole-song analysis (§3), measured three-preset comparison (§6), 27 s demonstration plan (§7.3) and evidence-based discussion (§8). Figures M1–M4 are unchanged copies of the full-song outputs with English captions.
Peak +1.204724908 FS at 261.762789 s/channel 2; strongest STFT 86.132813 Hz at 39.614898 s; highest significant frequency at −40 dB 16,559.033203 Hz at 199.095351 s. Whole-song exports share −5.758122983 dB attenuation. Bass/mid/treble broadband RMS changes are +3.780/−0.868/+0.445 dB vs flat.
Only completion.report_updated is marked true in music_review_rain.json; source review, music listening, screenshots and long-run flags remain pending. The report cites the saved 55-pass log; no DSP/test/device rerun or new listening was performed. Input/results/config hashes, numeric checks and copied figure hashes are in rain_evidence_inventory.json. Wait for the player-specialist Rain evidence before filling the listening/demo conclusions.
```
