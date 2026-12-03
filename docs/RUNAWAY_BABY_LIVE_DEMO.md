# Live demonstration: Bruno Mars — Runaway Baby

Use the **22-second comparison-original excerpt**, corresponding to **00:29–00:51** in the supplied recording. The player clock starts at **00:00** for this excerpt.

## Launch

From the project directory:

```sh
.venv/bin/python play.py outputs/music/bruno_mars_runaway_baby/demo_excerpt/comparison_original.wav --volume-db -18
```

Alternatively, click **Open audio…** and select the same WAV. Confirm **comparison_original.wav**, **44100 Hz**, **2 channels**, and **00:00 / 00:22**. Playback does not start automatically.

The original song and generated WAVs are local files, not bundled with the repository. On another machine, obtain the agreed MP3 separately, verify its SHA-256 against `report/music_review_runaway_baby.json`, install the player dependencies with `sh scripts/setup_player.sh`, and generate a new excerpt in a separate output directory:

```sh
.venv/bin/python run.py process "audio/original/Runaway Baby - Bruno Mars.mp3" --start 29 --duration 22 --output outputs/music/bruno_mars_runaway_baby/local_demo_excerpt
```

Then launch that directory's `comparison_original.wav`. Preserve the saved experiment outputs.

## Short presentation sequence

1. **Introduce.** “This is Bruno Mars's *Runaway Baby*, using the passage from 29 to 51 seconds. EQ changes frequency-band levels, not pitch.”
2. **Play flat.** Reset all bands to **0 dB**, leave **Bypass EQ** unchecked, then click **Play / Resume**. Listen at a comfortable system volume.
3. **Bass.** Set only **Bass to +6 dB**. Toggle **Bypass EQ (original sound)** on and off. Explain: “Bypass selects the flat response while keeping the slider position.”
4. **Mid.** Stop, reset and replay the same passage. Set only **Mid to −6 dB**, then compare with Bypass on and off.
5. **Treble.** Stop, reset and replay. Set only **Treble to +6 dB**, then compare using Bypass. Keep the system volume unchanged between comparisons.
6. **Transport and replay.** Demonstrate Pause/Resume. Let the excerpt reach **00:22 / 00:22**, show the ended message, and press Play to restart. Finish with Stop and Reset.

Use a new replay for each band; 22 seconds need not cover the entire presentation. Describe only differences actually heard. This is a demonstration, not a controlled, loudness-matched listening study.

## Listening feedback to record

- Which of Bass, Mid, Treble and Bypass comparisons were distinguishable? Record the settings used.
- Were there clicks, distortion, interruptions or unexpected pitch changes?
- What output device and system volume were used? Did underflows or protection counts increase?
- Were the English controls readable, and did pause, ending and replay work normally?

The song's arrangement also changes with time. Replay the same passage when comparing, rather than attributing every natural change to EQ. Allow a short time for smoothing and output buffering after moving a control.

## Gain and evidence

The WAV already contains the experiment's shared export attenuation of **−5.948442 dB**. The player's fixed **−18 dB** gain is additional and applies equally in EQ and bypass modes. Bypass does not remove either attenuation. The hard sample-peak guard is **±0.95 FS**; reduce playback gain and repeat if its count rises, since guard activation can distort the output.

Actual-device records, English screenshots and regression results are under `outputs/player_music/runaway_baby_2026-12-03/`. The complete scope and remaining work are documented in `PLAYER_RUNAWAY_BABY_HANDOFF.md`. Device success does not replace the user's listening feedback or validate whole-song/long-duration playback.
