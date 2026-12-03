# Runaway Baby player verification

The **Bruno Mars — Runaway Baby** excerpt was verified on **3 December 2026** in the Asia/Kuala_Lumpur time zone.

## Entry point and demonstration

```sh
.venv/bin/python play.py outputs/music/bruno_mars_runaway_baby/demo_excerpt/comparison_original.wav --volume-db -18
```

See [the short English demonstration guide](docs/RUNAWAY_BABY_LIVE_DEMO.md). The guide also explains how another machine can generate a local excerpt from the agreed MP3, since audio is not bundled with the repository.

## Verified input

| Property | Value |
| --- | --- |
| Input | `outputs/music/bruno_mars_runaway_baby/demo_excerpt/comparison_original.wav` |
| Source range | **29.0–51.0 s**, corresponding to original samples [1,278,900, 2,249,100) |
| WAV format | 44,100 Hz, 2 channels, PCM24 |
| Frames and duration | **970,200 frames / 22.000 s** |
| Decoded sample peak | **0.5812336206436157 FS** |
| Shared export gain already in WAV | **−5.94844161447165 dB** |
| Additional fixed playback gain | **−18 dB**, unchanged between EQ and Bypass |
| WAV SHA-256 | `7151253208f0d7e546459a5c2531e2593d8ddd8ff48cf6acf366dedd72920ade` |

The saved experiment results and source range match `report/music_review_runaway_baby.json`. This comparison-original WAV has no EQ but includes the shared export attenuation; it is not an unscaled MP3 decode. Source/release provenance remains under separate review.

## Actual device validation

Executed:

```sh
.venv/bin/python scripts/check_music_playback.py outputs/music/bruno_mars_runaway_baby/demo_excerpt/comparison_original.wav --report outputs/player_music/runaway_baby_2026-12-03/device_check.json --volume-db -18
```

The existing script previously rejected inputs shorter than 24 seconds, although its last scheduled pause is at 17 seconds. The validation-only minimum was changed to 20 seconds to allow this 22-second excerpt while retaining room to resume and reach EOF. No production player, UI, EQ formula or shared configuration was changed. The new script hash is recorded in this run, leaving older records' historical hashes intact.

The run used a real `AudioPlayer`/`sounddevice.OutputStream`, not a fake stream. It checked:

- Loading and exact sample rate/channel/frame metadata.
- Flat playback, then independent Bass +6 dB, Mid −6 dB, Treble +6 dB.
- Flat settings and restoration of Treble +6 dB, equivalent to the underlying parameter transitions used by GUI Bypass.
- Requested/applied parameter agreement after the 30 ms crossfade, followed by at least 0.5 seconds of settled output.
- Reset, pause with a stable paused position, and resume.
- First EOF drain at exactly 970,200 samples; direct Play after EOF; a complete second pass ending at the same sample count; Stop returning to zero.
- Unchanged input-file SHA-256 before and after playback.

| Final device-run measurement | Value |
| --- | --- |
| Actual device | **MacBook Air扬声器**, index 3 at this run |
| Format and block | 44,100 Hz, 2 channels, 512 frames |
| Fixed player gain | **−18 dB** |
| Complete scripted passes | **2 × 22 seconds** |
| Total output underflows | **0** |
| Total protected channel samples | **0** |
| Highest pre-protection sample peak | **0.1101950105 FS** |
| PortAudio-reported output latency | **246.258503 ms** |
| Maximum DSP/output-preparation time per block | **6.866708 ms** |

Processing time excludes blocking output writes. The device-reported latency is not a measured acoustic end-to-end delay. A 512-frame block lasts about 11.61 ms at 44.1 kHz. The record describes this short rehearsal, not a hard real-time or long-duration guarantee.

## Visible English GUI verification

A temporary local macOS app wrapper under `tmp/player_validation/Runaway Baby Player.app` ran the existing `play.py` with the project environment. It allowed the desktop tool to identify the otherwise unbundled Tk window; it is not a required launcher or a distributable app. CUA used native file selection and keyboard navigation, because Tk's internal controls had no accessible control tree.

In this separate actual GUI session, the agent observed:

1. The native **Open audio…** dialog selecting the exact new-song WAV, and the loaded window displaying **44100 Hz / 2 channels / 00:22**.
2. The first GUI playback reaching **00:22 / 00:22** and showing the ended message; direct replay starting from zero and reaching the end again.
3. **Bass +12 dB**, **Mid −12 dB** and **Treble −12 dB** independently displayed while music playback advanced. These extreme settings were control checks; the personal listening guide uses ±6 dB examples.
4. A later **Treble +12 dB** setting retained while Bypass was checked and unchecked during playback. Screenshots show both states. GUI state alone is not an acoustic measurement; the real-device parameter transitions above are recorded separately.
5. Reset and Stop returning all gains and playback position to zero. The English controls and status labels were inspected in the screenshots and were readable without clipping.

The GUI displayed MacBook Air output, −18 dB playback gain, zero underflows and no protection activity in the captured states. These GUI checks are additional to the two scripted passes; their counters are not combined with the scripted totals. The test window was closed afterward. System output volume was not changed or measured.

After the device and GUI sessions, `.venv/bin/python -B run.py test` passed **55 tests in 1.448 seconds**. The command and result are saved in this rehearsal's `validation.log`; the regression run did not access the audio device.

## Evidence paths

All new evidence is under **`outputs/player_music/runaway_baby_2026-12-03/`**:

- `device_check.json`: actual output, 14 stages, requested/applied settings and two complete passes.
- `ui_observations.json`: visible control observations and screenshot mapping.
- `loaded_english_ui.png`: initial loaded window.
- `bypass_live.png`, `bypass_restored_live.png`: Bypass on/off while retaining Treble +12 dB.
- `replay_ended.png`: end-of-playback state after replay.
- `validation.log`: regression command and actual test result.
- `evidence_manifest.json`: input, code, screenshot, document and evidence hashes.

The excerpt's relative path, length and hash identify the audio used in this check. The published evidence includes four screenshots from the GUI session.

## Remaining confirmation

- The user will follow the English guide and report actual music listening observations, including distinguishability, clicks, distortion or interruptions, device and system volume.
- Whole-song/long-duration playback, classroom audio equipment and acoustic latency have not been checked in this rehearsal.
- Source-provenance review and the course's submission and Challenge arrangements remain pending.
