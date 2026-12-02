# Rain GitHub publication snapshot

This upload groups the completed whole-song numerical analysis, the report specialist's working draft and figures, and the later player-specialist rehearsal evidence. It does not claim that music listening, provenance review or full report integration is complete.

## Portability changes

- `report/draft.md` changes only four image targets from author-local absolute paths to the same packaged files under `figures/rain_full_song/`. Its numerical narrative remains the report specialist's earlier snapshot. That draft still treats the music player demonstration as pending; the later actual-device and screenshot evidence is in `PLAYER_RAIN_HANDOFF.md` and has not yet been integrated into its conclusions.
- The top-level README now identifies the selected song and points to the current report, rehearsal and demonstration guide.
- The demonstration guide and player handoff explain that a fresh clone requires the agreed MP3 separately and must generate a local excerpt before playback. Original music and generated WAVs remain outside Git.
- `.gitignore` admits only selected Rain JSON/CSV/readme/log evidence under `outputs/music/david_tao_rain/`; source and generated audio remain excluded. Report figures and player screenshots are included separately.

## Historical evidence identity

The pre-publication versions are preserved under `before_upload/`, with their original hashes and paths listed in `before_upload_snapshot.json`. This is a historical archive, not the current entry point. Its old absolute image links and historical descriptions are retained deliberately.

- `report/rain_evidence_inventory.json` identifies the report specialist's draft **before** the four link substitutions. Its `report_sha256` matches `before_upload/report/draft.md`.
- `outputs/player_music/rain_2026-12-03/evidence_manifest.json` identifies files at the time of the player rehearsal. The original demonstration guide and player handoff are preserved under `before_upload/docs/RAIN_LIVE_DEMO.md` and `before_upload/PLAYER_RAIN_HANDOFF.md`; later preparation wording changes their current hashes.
- The original evidence inventories and device records are not rewritten to disguise these later documentation edits. `publication_manifest.json` records the current publishable files and the archived identities separately.

## Checks

The publication preparation validates the proposed Git file list, confirms that no original song or generated music WAV is included, checks portable report figure paths and saved evidence identities, and runs the 55-test suite from an export of the exact staged files. The test result is stored in `fresh_export_validation.log` when complete.

The real-device run is the previously recorded rehearsal; publication preparation does not replay music or repeat the GUI session. Follow the team's branch and pull-request convention so the integration owner can review and merge the uploaded work.
