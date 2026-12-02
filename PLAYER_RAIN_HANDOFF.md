# Rain music-player rehearsal handoff

Date: **2026-12-03**, Asia/Kuala_Lumpur. Scope: verify the existing English player with the selected music excerpt and prepare a live demonstration. Human listening feedback is still pending.

## Start the demonstration

From the project root:

```sh
.venv/bin/python play.py outputs/music/david_tao_rain/demo_excerpt/comparison_original.wav --volume-db -18
```

The short English demonstration sequence is in [docs/RAIN_LIVE_DEMO.md](docs/RAIN_LIVE_DEMO.md). The launch does not automatically play audio. If using the Open dialog instead, select the exact same WAV.

The song and generated WAVs are excluded from Git. Fresh clones must obtain the agreed MP3 separately and generate a local excerpt using the preparation steps in the demonstration guide. Historical evidence paths identify the original run; do not overwrite that run when generating new results.

## Input identity and gain

- Song: **David Tao (陶喆), Rain (找自己)**.
- Input: `outputs/music/david_tao_rain/demo_excerpt/comparison_original.wav`.
- Source-recording range: **83.0–110.0 seconds**, based on the saved experiment. The player clock is excerpt-relative, from 00:00 to 00:27.
- Decoded WAV: **44,100 Hz, 2 channels, 1,190,700 frames, 27.000 seconds, PCM 24-bit**.
- WAV SHA-256: `09db6b2d981255d588f14d8a255cfed309040f7a890cebbe9e7a8f7e5f46c9be`.
- This comparison-original WAV has the experiment's shared attenuation of **−5.675546308654118 dB**. It has no EQ, but it is not an unscaled MP3 decode.
- Playback adds a fixed **−18 dB** gain in both EQ and bypass modes. The final sample guard remains **±0.95 FS**. Bypass does not cancel either gain stage.
- Source provenance remains under the integration owner's review in `report/music_review_rain.json`; playback verification does not resolve that review.

## What was actually checked

### Visible English application

The unbundled Python window was initially inaccessible to the desktop tool. A temporary, local macOS app wrapper under `tmp/player_validation/` ran the same `play.py`, project environment and GUI, without editing production code. After resetting the desktop tool's expired session, it could target this window. The wrapper is validation infrastructure, not a distributable installer or a required launch method.

CUA keyboard navigation was used because Tk exposed no accessible tree for its internal controls. The following were observed in the actual visible application:

1. The native **Open audio…** dialog selected the exact WAV path above. The player showed its filename, 44,100 Hz, two channels and 27-second length.
2. Music playback reached **00:27 / 00:27**, displayed the ended message, and restarted with **Play / Resume**. A subsequent pass reached the end again.
3. **Bass +12 dB**, **Mid +12 and −12 dB**, and **Treble −12 dB** appeared while playback was advancing, with the other two bands at zero in the corresponding screenshots.
4. **Bypass EQ** was checked during playback with Treble at −12 dB. The slider value remained unchanged. Unchecking Bypass during a later pass retained that value while playback continued. The GUI calls the existing flat/restore settings path; screenshots demonstrate control state, not an acoustic measurement.
5. **Reset** and **Stop** returned all gains and source position to zero. The captured layout was readable and showed the English controls and status text without clipping.

The GUI screenshots visibly showed the MacBook Air output, −18 dB playback gain, zero underflows and no peak-protection activity for those GUI passes. Exact machine-readable totals below belong to the separate scripted device run.

### Actual output-device run

Executed:

```sh
.venv/bin/python scripts/check_music_playback.py outputs/music/david_tao_rain/demo_excerpt/comparison_original.wav --report outputs/player_music/rain_2026-12-03/device_check.json --volume-db -18
```

The new validation script uses the existing `AudioPlayer` and an actual `sounddevice.OutputStream`, not a fake stream. It does not create or automate GUI controls. Its flat/restore commands exercise the same underlying settings changes used by GUI Bypass; the visible control behavior was checked separately above.

The run verified loading metadata, initial flat playback, independent **Bass +6 dB**, **Mid −6 dB**, **Treble +6 dB**, flat/restore transitions, reset, pause with a stable paused position, resume, exact EOF drain, direct replay after EOF, a complete second pass, Stop at zero, and unchanged input SHA-256. Each settings check waited for requested and applied settings to match and for the crossfade to finish, then allowed at least 0.5 seconds of settled output.

| Measurement | Result |
| --- | --- |
| Actual output device | MacBook Air扬声器, device index 3 at this run |
| Sample rate / channels | 44,100 Hz / 2 |
| Block size | 512 frames |
| Fixed player gain | −18 dB |
| Complete passes in the final scripted run | 2 × 27 seconds |
| Output underflows across both passes | **0** |
| Protected channel samples across both passes | **0** |
| Highest pre-protection sample peak | **0.1108375765 FS** |
| PortAudio-reported output latency | **246.258503 ms** |
| Maximum measured DSP/output-preparation time per block | **1.698625 ms** |
| Input changed | No |

The 512-frame block lasts about 11.61 ms at 44.1 kHz. Processing time excludes blocking device writes. Device-reported latency is not an acoustic or loopback measurement. No microphone recording or human listening judgment was performed by the agent.

The initial device run also completed two passes with zero underflows and zero protection. Code review then found two recording issues: underflows persist across EOF replay and must not be summed twice; settings-request annotations were being attached to a different dictionary from the saved stage entry. Both were fixed in the validation script, and the complete device run was repeated. `device_check_initial.json` preserves the earlier record; use **device_check.json**, report schema 2, as the final evidence.

### Regression checks

`.venv/bin/python -B run.py test` passed **55 tests in 1.480 seconds**. The log is in this rehearsal's evidence directory. No changes were made to `equalizer.py`, `player.py`, `gui.py`, `play.py`, `config.json`, source audio, or saved music experiment outputs.

## Evidence files

All rehearsal evidence is under **`outputs/player_music/rain_2026-12-03/`**:

- `device_check.json`: final actual-device run, 14 stages, requested/applied settings, two complete passes and summary.
- `device_check_initial.json`: preserved first run before recording-script corrections.
- `ui_observations.json`: observed native Open, English UI, live controls, EOF and replay, with screenshot mapping.
- `loaded_english_ui.png`: loaded excerpt, 00:00 / 00:27, English controls.
- `bass_live.png`, `mid_live.png`, `mid_cut_live.png`, `treble_live.png`: respective live control states.
- `bypass_live.png`, `bypass_restored_live.png`: checked and unchecked Bypass during playback with retained Treble setting.
- `first_playback_ended.png`, `replay_ended.png`: end-of-file states after GUI playback and replay.
- `stopped_reset_ui.png`: clean, stopped English interface after reset, with the excerpt loaded and output-device information visible.
- `validation.log`: 55-test regression result.
- `input_code_hashes.json`: initial code/input snapshot. Its validation-script hash belongs to the first run.
- `evidence_manifest.json`: final evidence and code hashes, with artifact descriptions.

The visible screenshots contain the generic export filename `comparison_original.wav`; the selected full path, file hash and saved experiment identify it as this song excerpt. Screenshots are captured from the actual application, not generated mockups.

## Changes and ownership

New files: `scripts/check_music_playback.py`, `docs/RAIN_LIVE_DEMO.md`, this handoff and the new evidence directory. `STATUS.md` receives a separate, dated summary. The shared DSP and production player remain unchanged. Report/music-source files being edited by other specialist chats are not overwritten. Nothing was committed, pushed, uploaded, or sent to another chat in this rehearsal.

## Still to confirm

- The user's actual music listening observations for Bass, Mid, Treble and Bypass, including clicks, distortion, interruptions and preferences if any.
- The user's system volume and output device during the personal rehearsal. The agent did not change system volume.
- Longer continuous music playback, full-song streaming and the actual classroom output system. Two short excerpt passes do not establish long-duration stability or performance on other devices.
- MP3 acquisition/release provenance, final music-report integration, original assignment PDF and course submission/Challenge arrangements, owned by the main/report chats.

Do not mark the human-listening or long-duration fields complete from this technical rehearsal. The screenshots are available for integration review; do not silently change another specialist's source-review checklist.

## Copyable integration summary

```text
Rain player rehearsal completed on 2026-12-03. Use PLAYER_RAIN_HANDOFF.md and docs/RAIN_LIVE_DEMO.md.
Input: outputs/music/david_tao_rain/demo_excerpt/comparison_original.wav; original range 83–110 s, 27 s, 44.1 kHz stereo. Playback adds -18 dB to the WAV's existing shared export attenuation.
Actual MacBook Air output completed two 27-second passes, parameter changes, pause/resume, EOF replay and Stop. Final underflows: 0; protected channel samples: 0; pre-protection peak: 0.1108375765 FS; device-reported latency: 246.26 ms. Existing 55 tests passed.
Visible English Open-dialog, three-band, Bypass-preservation/restore and EOF/replay evidence and screenshots are in outputs/player_music/rain_2026-12-03/. Final scripted evidence is device_check.json (schema 2); initial run is kept separately.
Shared DSP, production player/UI/configuration and existing music outputs were not modified. Human music listening, classroom/long-duration playback and source-provenance review remain pending. The user will listen using the English sequence and report observations.
```
