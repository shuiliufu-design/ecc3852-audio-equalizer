# Runaway Baby report handoff

Updated 3 December 2026 (Asia/Kuala_Lumpur). The English report uses **Bruno Mars's “Runaway Baby”** and incorporates the player specialist's rehearsal evidence.

## Updated chapters

| Draft location | New content |
| --- | --- |
| Opening / §1 | Song and controlled preset objectives; 22 s demonstration scope |
| §2.1 | 128 kbps MP3, 44.1 kHz stereo, 6,543,118 samples/channel, input identity and source-review limits |
| §2.3–2.4 | 19,764 STFT frames, 1,200 peak-PSD display intervals (about 0.124 s each), −40 dB definition |
| §3 | Whole-song peak/time/channel, RMS/DC, strongest STFT point, highest significant frequency/time and Welch proportions |
| §5.3 | New song-stage saved log: 55 passed / 1.537 s, separate from older synthetic tests |
| §6 | Flat and three presets' raw/decoded levels, RMS ratios, band shares, strongest-event changes and export headroom |
| §7.3 | Source **0:29–0:51**, **22 s**, samples [1,278,900, 2,249,100); recorded device/GUI rehearsal and Figure M5 |
| §8 | Mid-band-dominated input, measured changes and limitations specific to this MP3 |
| Appendix | Current-song paths and commands, evidence snapshot and outstanding submission items |

The report workspace, requirements matrix and internal experiment plan point to the current selection. The song-review record tracks source verification, report completion, screenshot review and listening separately.

## Figures

Originals: `outputs/music/bruno_mars_runaway_baby/full_song/`. All four were visually inspected and copied without alteration, with English captions in the draft.

| Figure | Report copy | Use |
| --- | --- | --- |
| M1 | `figures/runaway_baby_full_song/01_original_analysis.png` | §3.1 waveform and Welch PSD |
| M2 | `figures/runaway_baby_full_song/02_equalizer_responses.png` | §6.1 theoretical responses |
| M3 | `figures/runaway_baby_full_song/03_psd_comparison.png` | §6.2 measured before/after PSD |
| M4 | `figures/runaway_baby_full_song/04_spectrogram_comparison.png` | §6.4 common-scale time-frequency overview |
| M5 | `../outputs/player_music/runaway_baby_2026-12-03/bypass_live.png` | §7.3 GUI rehearsal with treble at +12 dB and bypass active |

M4 displays interval maxima independently per frequency, and exact event values use all 19,764 analysis frames. Figure links use repository-relative paths.

## Checked results and limits

- Whole song: **148.370 s** (148.370022676 s at sample precision); main tables and figures cover the complete input.
- Original absolute/signed peak: **+1.154797316 FS**, **87.109229 s**, channel **1**, zero-based sample **3,841,517**.
- Strongest original STFT: **818.261719 Hz / 25.249048 s**.
- Highest significant original bin at −40 dB: **16,472.900391 Hz / 47.413288 s**; not an exact codec cutoff or physical bandwidth.
- Shared export gain: **0.5041710808763096 / −5.948441379 dB**.
- Bass +6 / mid −6 / treble +6 dB broadband RMS changes: **+2.983 / −1.287 / +0.367 dB** vs flat.
- Bass and mid strongest STFT events change to **107.666016 Hz / 55.099093 s**; original/flat/treble retain the approximately 818 Hz event.
- Bass's **14.212 kHz** highest-significant estimate is conditional on its increased global reference peak; it does not prove removal of all higher frequencies.
- Treble's absolute peak is negative: **−1.579067 FS**, at 32.032562 s/channel 1; its signed maximum is different.
- Bass decoded export peak **0.949999928474 FS** is below 0.95 within PCM24 quantization tolerance. Raw ≥1 FS counts are not exported clipping counts.

The MP3, results and config hashes match the review; CSV agrees with JSON. Independent read-only WAV checks confirm decoded peaks/metadata and that flat is byte-identical to the original comparison. `runaway_baby_evidence_inventory.json` records hashes, figure mapping and ratios calculated from unrounded saved values.

The report draws on the saved numerical results and the two recorded device passes. The device check measured zero output underflows and zero protected channel-samples on MacBook Air speakers. The separate GUI rehearsal recorded the bypass and replay controls. [Player rehearsal handoff](../PLAYER_RUNAWAY_BABY_HANDOFF.md)

## Pending materials

1. Verify release/distributor and acquisition provenance. The album tag and reference URL do not authenticate the analysed MP3; retain source-pending status and the raw result flag.
2. Record listener observations and any audible artefacts from the **29–51 s** passage. Validate classroom playback and longer playback separately.
3. Complete group details/contributions, final design decisions if refined, report layout, actual deadline and Challenge arrangements and submission confirmation.

## Copyable integration summary

```text
Runaway Baby report updated in report/draft.md. The analysis covers 148.370 s of the supplied 128 kbps MP3. Section 7.3 covers the 22 s rehearsal at 0:29–0:51, with two complete runs and zero underflows or protected channel-samples. Figures M1–M5 have relative links.
The source/result/config hashes and CSV/JSON were checked. The saved song-stage test log records 55 passes in 1.537 s. Release provenance, listener observations and longer playback remain pending.
Peak +1.154797316 FS at 87.109229 s/channel 1; strongest original STFT 818.261719 Hz at 25.249048 s; highest significant −40 dB bin 16,472.900391 Hz at 47.413288 s. Shared gain −5.948441379 dB. Bass/mid/treble RMS changes +2.983/−1.287/+0.367 dB. Full handoff: RUNAWAY_BABY_REPORT_HANDOFF.md.
```
