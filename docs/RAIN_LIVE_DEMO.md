# Live demonstration: David Tao — Rain (找自己)

Use the **27-second comparison-original excerpt**, corresponding to **01:23–01:50** in the supplied recording. The player clock starts at **00:00**, relative to this excerpt.

## Start

The repository includes numerical evidence and screenshots, but excludes the song and generated WAVs. On a fresh clone, obtain the agreed source MP3 separately and place it at `audio/original/找自己 - 陶喆.mp3`. Check its SHA-256 against `report/music_review_rain.json`, install the player dependencies with `sh scripts/setup_player.sh`, then generate the excerpt locally:

```sh
.venv/bin/python run.py process "audio/original/找自己 - 陶喆.mp3" --start 83 --duration 27 --output outputs/music/david_tao_rain/local_demo_excerpt
```

Use `local_demo_excerpt/comparison_original.wav` in the launch command below for that regenerated run. The original `demo_excerpt/` contains the preserved experiment metadata; generated audio is already present there on the author's machine. Keep new experiment outputs separate from saved evidence.

From the project directory:

```sh
.venv/bin/python play.py outputs/music/david_tao_rain/demo_excerpt/comparison_original.wav --volume-db -18
```

Alternatively, click **Open audio…** and select that same WAV. Confirm **comparison_original.wav**, **44100 Hz**, **2 channels**, and **00:00 / 00:27**. Playback does not start automatically.

## Demonstration order

1. **Introduce the excerpt.** “This is David Tao's *Rain*, using the passage from 83 to 110 seconds. We will change frequency-band levels while the music plays.”
2. **Play the reference.** Click **Reset all bands to 0 dB**, leave **Bypass EQ** unchecked, and click **Play / Resume**. Listen for a few seconds at a comfortable system volume.
3. **Demonstrate Bass.** Change only **Bass to +6 dB**. Check **Bypass EQ (original sound)** for a few seconds, then uncheck it. The slider should remain at +6 dB throughout. Describe any difference you actually hear.
4. **Demonstrate Mid.** Click **Stop**, reset all bands, and replay the same excerpt. Change only **Mid to −6 dB**, then compare with Bypass on and off.
5. **Demonstrate Treble.** Stop, reset and replay again. Change only **Treble to +6 dB**, then compare with Bypass on and off. Keep the system volume unchanged during comparisons.
6. **Show transport controls.** Click **Pause**, then **Play / Resume**. Explain: “Pause preserves the position and filter state. Stop returns to the beginning.”
7. **Show the ending and replay.** Let the excerpt reach **00:27 / 00:27**. Confirm the ended message, then click **Play / Resume** to restart. Finish with **Stop** and reset all bands.
8. **Close with the evidence.** “The device check confirms the playback workflow. My listening observations are recorded separately.”

Use extra replays if 27 seconds is too short for an explanation. Changes take a short time to reach the output because of parameter smoothing and device buffering. EQ changes the balance of frequency bands; it does not transpose the recording.

## What to report after listening

- Which band(s) and Bypass comparisons were distinguishable, and at what settings?
- Did you hear clicks, distortion, interruptions, or unexpected pitch changes?
- Which output device and system volume did you use? Did the underflow or protection count increase?
- Were all English controls readable, and did pause, ending and replay behave as expected?

Do not infer an EQ effect solely from the song's changing arrangement. Replaying the same passage improves comparison, but this is not a controlled, loudness-matched listening study.

## Signal and verification boundaries

The WAV has already received the experiment's shared export attenuation of **−5.675546 dB**. The player's **−18 dB** gain is additional and is identical in EQ and bypass modes. Bypass selects a flat response while preserving slider settings; it does not remove those two gain stages. The hard sample-peak guard is at **±0.95 FS**. If its count increases, reduce playback gain and repeat; guard activation can distort the output.

Verification evidence is stored separately under `outputs/player_music/rain_2026-12-03/`. Source provenance remains subject to the integration owner's review. This rehearsal checks a music excerpt; it does not establish whole-song stability or a final music-quality assessment.
