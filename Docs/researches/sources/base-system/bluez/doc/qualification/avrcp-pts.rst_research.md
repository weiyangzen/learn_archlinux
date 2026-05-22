# Research: sources/base-system/bluez/doc/qualification/avrcp-pts.rst

## Purpose
This file is a Bluetooth qualification execution log for AVRCP against PTS (Profile Tuning Suite), documenting test outcomes and operator actions needed to pass specific AVRCP Controller (CT), Target (TG), and interoperability cases.

## Important symbols and configuration
- Document metadata:
  - `PTS version: 8.5.2 Build 5`
  - SPDX/license and Collabora copyright header.
- Reusable environment setup:
  - Remove previously paired PTS device before test cycles.
  - IXIT override: `TSPX_player_feature_bitmask = 1FFAFFBBF3BFF9040800000000000000`.
  - Keep `mpris-proxy` running for all AVRCP tests.
- Frequently used BlueZ control interfaces:
  - `org.bluez.MediaControl1` methods: `VolumeUp`, `VolumeDown`.
  - `org.bluez.MediaTransport1` property: `Volume` via `busctl set-property`/`get-property`.
- Baseline versions claimed as oldest known passing stack:
  - Kernel `6.1`, BlueZ `5.69`.

## Dependencies
- BlueZ userspace D-Bus APIs (`MediaControl1`, `MediaTransport1`).
- Linux Bluetooth stack behavior tied to kernel + BlueZ combination.
- Userland media players (`VLC`, `Lollypop`) and MPRIS bridging (`mpris-proxy`).
- PTS harness prompts and manual human-in-the-loop responses.

## Integration role
- Serves as qualification evidence and a reproducible operator runbook for AVRCP certification/validation workflows.
- Bridges protocol-level test cases to concrete local commands and GUI/audio checks.
- Captures known caveats (inconclusive runs, audio route ambiguity) that are not obvious from formal test specs alone.

## Risks and caveats
- Heavily manual and timing-sensitive; reproducibility can drift across desktops/audio routing.
- Object paths in examples vary (`.../sep1/fd0` vs `.../fd0`); hardcoded scripts may fail if path assumptions differ.
- Some tests are marked “Sometimes inconclusive, retry,” so PASS status may require retries and operator judgment.
- Media-player-specific behavior differences are explicitly noted (e.g., VLC vs Lollypop handling of play/stop).

## Study notes
- CT and TG coverage is broad: CEC/CRC/CFG/ICC/INV/MDI/MPS/NFY/PTT/RCR/VLH families are represented.
- Many cases rely on preconditioning rather than protocol logic alone (fresh pairing, player state, cancel-first-attempt patterns).
- Volume-related tests are validated through both D-Bus writes and audible/UI confirmation, indicating combined functional + UX validation.
- This is not a declarative ICS/PICS capability matrix; it is a pragmatic, test-execution results artifact.
