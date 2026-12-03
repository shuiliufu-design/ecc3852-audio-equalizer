# Report workspace

Current selection: **“Runaway Baby” by Bruno Mars**. Updated 3 December 2026. The English [working draft](draft.md) uses the supplied **128 kbps MP3** and saved whole-song measurements. Release/distributor and acquisition provenance remain unverified.

The analysis covers **148.370 s** (148.370023 s at decoded sample precision). The player rehearsal used the **22 s passage from 0:29 to 0:51** and completed two passes without underflows or peak-protection activations. Listener observations and longer playback checks remain pending. [Player rehearsal handoff](../PLAYER_RUNAWAY_BABY_HANDOFF.md)

## Current music deliverables

| File | Purpose |
| --- | --- |
| [draft.md](draft.md) | English source/methods, whole-song analysis (§3), preset comparisons (§6), music rehearsal (§7.3), discussion and commands |
| [music_review_runaway_baby.json](music_review_runaway_baby.json) | Original input identity, full-song/excerpt ranges and separate review/completion states |
| [runaway_baby_evidence_inventory.json](runaway_baby_evidence_inventory.json) | Checked hashes, numerical cross-checks, derived RMS ratios, figures and evidence limits |
| [RUNAWAY_BABY_REPORT_HANDOFF.md](RUNAWAY_BABY_REPORT_HANDOFF.md) | Changed chapters, verified figures and remaining materials |
| [Figure M1](figures/runaway_baby_full_song/01_original_analysis.png) | Whole-song waveform and Welch PSD |
| [Figure M2](figures/runaway_baby_full_song/02_equalizer_responses.png) | Theoretical equalizer magnitude responses |
| [Figure M3](figures/runaway_baby_full_song/03_psd_comparison.png) | Measured before/after Welch PSD |
| [Figure M4](figures/runaway_baby_full_song/04_spectrogram_comparison.png) | Common-scale, peak-preserving time-frequency overview |
| [Figure M5](../outputs/player_music/runaway_baby_2026-12-03/bypass_live.png) | English player with bypass active during playback |

Figures M1–M4 come from `outputs/music/bruno_mars_runaway_baby/full_song/`; Figure M5 comes from the GUI rehearsal. The working draft includes English captions. Source verification, listener observations, group details and final submission formatting are pending.

## Supporting records

- [Requirements matrix](requirements_matrix.md) maps assignment clauses to chapters and outstanding evidence. The original assignment PDF still needs to be recovered and checked.
- [Music experiment plan](music_experiment_plan.md) is internal coordination for remaining materials.
- [Listening log](listening_log.csv) preserves observations with their own input identities; observations from another stimulus are not Runaway Baby findings.
- [Verified sources](../references/verified_sources.md) and [BibTeX bibliography](../references/references.bib) preserve R1–R7 method/background references. This song replacement did not add or reverify literature.
- [Integration review](INTEGRATION_REVIEW.md) explains schema 1/2 export-peak fields and separate music-source review.

## Historical evidence

The [synthetic inventory](evidence_inventory.json), [read-only verification](verification.json), [technical notes](technical_review.md), [player evidence](real_time_evidence.md) and [initial report handoff](HANDOFF_REPORT.md) document earlier implementation checks. The [song-stage test log](../outputs/music/bruno_mars_runaway_baby/validation.log) records **55 tests passed in 1.537 s**.
