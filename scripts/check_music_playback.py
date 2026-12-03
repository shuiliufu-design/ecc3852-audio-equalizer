"""Validate music playback with actual output and per-stage evidence.

This produces sound; it does not record a microphone or assess audibility.
The GUI's Bypass control is checked separately. Flat/restore commands here
exercise the same player-layer settings transitions, without GUI automation.
"""

import argparse
from dataclasses import asdict, replace
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
import time
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ecc3852.audio_io import load_audio
from ecc3852.equalizer import EQSettings
from ecc3852.player import AudioPlayer, output_devices


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--device", type=int)
    parser.add_argument("--volume-db", type=float, default=-18)
    args = parser.parse_args(argv)
    source = args.input.expanduser().resolve()
    destination = args.report.expanduser().resolve()
    if destination.exists():
        parser.error("Choose a new report path to preserve prior evidence")
    settings = EQSettings(**json.loads((ROOT / "config.json").read_text())["equalizer"])
    report = dict(report_schema_version=2,
                  timestamp=datetime.now(ZoneInfo("Asia/Kuala_Lumpur")).isoformat(),
                  validation_script_sha256=sha256(Path(__file__).resolve()),
                  input=str(source), signal_kind="music_excerpt", stages=[], passes=[],
                  playback_gain_db=args.volume_db, block_size=512, crossfade_ms=30,
                  actual_audio_device_accessed=False, human_listening="pending_user_feedback",
                  microphone_recording=False, gui_bypass_test="separate_ui_evidence",
                  result="failed")
    player = None

    def record(name, view):
        entry = dict(stage=name, elapsed_s=time.monotonic()-began, **view)
        report["stages"].append(entry)
        print(f"{name}: {view['state']} {view['position_samples']}/{view['total_samples']} "
              f"underflows={view['underflows']} protected={view['limited_samples']}", flush=True)
        return entry

    def wait(predicate, label, timeout=8):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            view = player.snapshot()
            if view["error"]:
                raise RuntimeError(view["error"])
            if predicate(view):
                return view
            time.sleep(0.01)
        raise TimeoutError(f"Timed out waiting for {label}: {player.snapshot()}")

    def at(seconds):
        return wait(lambda v: v["position_samples"] >= round(seconds * fs),
                    f"source position {seconds}s", timeout=duration+5)

    def change(name, target, seconds):
        at(seconds)
        requested = player.snapshot()["position_samples"]
        player.set_settings(target)
        view = wait(lambda v: v["requested_settings"] == asdict(target)
                    and v["settings"] == asdict(target) and not v["transitioning"], name)
        # Let at least half a second of settled output reach the stream.
        view = at(view["position_samples"] / fs + 0.5)
        stage = record(name, view)
        stage["request_position_samples"] = requested
        stage["expected_settings"] = asdict(target)
        if stage["position_samples"] <= requested:
            raise AssertionError("Source did not advance after settings change")

    began = time.monotonic()
    try:
        audio, fs, metadata = load_audio(source)
        duration = len(audio) / fs
        # The last scheduled pause is at 17 seconds; retain room to resume
        # and reach EOF. This includes the 22-second Runaway Baby excerpt.
        if duration < 20:
            raise ValueError("This rehearsal sequence requires at least 20 seconds")
        report.update(input_sha256=sha256(source), input_metadata=metadata,
                      input_duration_s=duration, input_peak_fs=float(abs(audio).max()),
                      settings=asdict(settings), configuration_sha256=sha256(ROOT / "config.json"))
        report["available_outputs"] = output_devices()
        if not report["available_outputs"]:
            raise RuntimeError("No output devices available")
        player = AudioPlayer(settings, device=args.device, volume_db=args.volume_db)
        player.load(source)
        view = record("loaded", wait(lambda v: v["state"] == "stopped", "load"))
        if (view["total_samples"], view["sample_rate_hz"], view["channels"]) != (len(audio), fs, audio.shape[1]):
            raise AssertionError("Player metadata differs from decoded input")
        player.play()
        view = record("playing_flat", at(0.5))
        report["actual_audio_device_accessed"] = view["device"] is not None
        change("bass_plus_6", replace(settings, bass_db=6), 2)
        change("mid_minus_6", replace(settings, mid_db=-6), 5)
        change("treble_plus_6", replace(settings, treble_db=6), 8)
        change("flat_bypass_equivalent", settings, 11)
        change("restore_treble_plus_6", replace(settings, treble_db=6), 13)
        change("reset_flat", settings, 15)
        at(17)
        player.pause()
        paused = record("paused", wait(lambda v: v["state"] == "paused", "pause"))
        time.sleep(0.25)
        if player.snapshot()["position_samples"] != paused["position_samples"]:
            raise AssertionError("Position changed while paused")
        player.play()
        record("resumed", wait(lambda v: v["position_samples"] > paused["position_samples"]+fs/2, "resume"))
        first = record("first_eof_drained", wait(lambda v: v["state"] == "ended", "first EOF", duration+5))
        if first["position_samples"] != len(audio):
            raise AssertionError("First pass did not end at exact source length")
        report["passes"].append(dict(number=1, underflows_this_pass=first["underflows"],
                                     final_snapshot=first))
        # Direct Play after EOF must start a complete second pass.
        player.play()
        replay = record("replay_started", wait(lambda v: v["state"] == "playing"
                                              and 0 < v["position_samples"] < len(audio), "replay"))
        if replay["position_samples"] >= first["position_samples"]:
            raise AssertionError("Replay did not restart from the beginning")
        second = record("second_eof_drained", wait(lambda v: v["state"] == "ended", "second EOF", duration+5))
        if second["position_samples"] != len(audio):
            raise AssertionError("Replay did not reach the exact source length")
        report["passes"].append(dict(number=2,
                                     underflows_this_pass=second["underflows"]-first["underflows"],
                                     final_snapshot=second))
        player.stop()
        record("stopped_at_zero", wait(lambda v: v["state"] == "stopped" and v["position_samples"] == 0, "stop"))
        if sha256(source) != report["input_sha256"]:
            raise AssertionError("Input file changed during playback")
        report["summary"] = dict(
            output_device=first["device"], device_reported_latency_s=first["latency_s"],
            maximum_processing_s=max(v["max_processing_s"] for v in report["stages"]),
            # Underflows persist across EOF replay; safety counts reset.
            underflow_count_total=second["underflows"],
            protected_channel_samples_total=sum(p["final_snapshot"]["limited_samples"] for p in report["passes"]),
            maximum_peak_before_protection_fs=max(v["peak_before_limit"] for v in report["stages"]),
            complete_passes=2, input_unchanged=True)
        report["result"] = "passed" if report["summary"]["underflow_count_total"] == 0 else "completed_with_underflows"
    except Exception as exc:
        report["error"] = f"{type(exc).__name__}: {exc}"
        if player is not None:
            report["failure_snapshot"] = player.snapshot()
        print(report["error"], file=sys.stderr)
    finally:
        if player is not None:
            try:
                player.close()
            except Exception as exc:
                report.update(close_error=str(exc), result="failed")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n")
    print(f"Evidence: {destination}")
    return 0 if report["result"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
