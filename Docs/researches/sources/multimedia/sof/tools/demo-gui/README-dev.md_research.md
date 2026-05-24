# Research: sources/multimedia/sof/tools/demo-gui/README-dev.md

Source group: `group-026146-98c6f53697f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/demo-gui/README-dev.md`

**Purpose**
- Developer-facing architecture and extension guide for SOF demo interfaces (GUI + TUI).
- Explains how control logic is split from presentation and how to add new SOF components.

**Important symbols / configuration**
- Core scripts:
  - `sof_controller_engine.py`: Linux/SOF interaction layer.
  - `sof_demo_gui.py`: GTK frontend wired to controller engine.
  - `sof_demo_tui.py`: text UI wired to controller engine.
- Data folders:
  - `eq_configs/` for EQ command/config examples.
  - `audios/` for demo audio files.
- Required topology naming pattern:
  - `sof-<hardware-name>-gui-components-wm8960.tplg`.
- Extension touchpoints:
  - Add control logic and command routing in `execute_command` (controller engine).
  - Add UI controls/buttons in GUI/TUI init paths.
  - Expose needed controls in pipeline/topology and enable target build in CMake.

**Dependencies**
- Linux userspace control tooling (`sof-ctl` implied by command flow).
- SOF topology pipeline support and target-specific build configuration.
- GTK dependency for GUI path; terminal runtime for TUI path.

**Integration role**
- Acts as the “how to extend” contract between control backend, UI layers, and topology definitions.
- Emphasizes generic behavior via autodetection so features can work across SOF-supported hardware.

**Risks / gaps**
- Heavy reliance on autodetection may fail or mis-map controls on atypical card/control naming.
- Topology naming appears wm8960-specific in pattern; portability may depend on strict build/load discipline.
- No concrete API schema for `execute_command`; risk of ad hoc command growth.
- Future items (DRC, real-time EQ generation, Python bindings for `sof-ctl`) are aspirational, not implemented here.

**Study notes**
- Read next: `sof_controller_engine.py` for actual autodetection and command dispatch behavior.
- Verify topology build/load workflow in CMake + deployment docs before extending controls.
- Track planned migration from shelling out to `sof-ctl` toward direct Python bindings (potential architecture shift).

---

## FILE: `sources/multimedia/sof/tools/demo-gui/README.md`

**Purpose**
- User/operator guide for deploying and running SOF demo GUI/TUI on target hardware.
- Summarizes current feature scope and runtime preparation steps.

**Important symbols / configuration**
- Runtime entrypoints:
  - `sof-demo-gui.py`
  - `sof-demo-tui.py`
- Control abstraction:
  - `sof-controller-engine` bridges user inputs to generic `sof_ctl` interactions.
- Required assets/setup:
  - Copy built `sof-ctl` into GUI folder base directory.
  - Optional local audio in `audios/` or pass `--audio-path "path"`.
  - Optional EQ configs copied from `tools/ctl/ipc3` into `eq_configs/`.
  - Deploy full GUI folder to target.
  - Build/load topology `sof-<hardware-name>-gui-components-wm8960.tplg` for target hardware.
- Launch commands:
  - `python3 sof-demo-gui`
  - `python3 sof-demo-tui`

**Dependencies**
- Built `sof-ctl` binary for the target environment.
- SOF firmware/topology correctly loaded on board.
- ALSA path for playback/record features.
- Python 3 runtime; GTK likely required for GUI mode.

**Integration role**
- Defines operational handoff from build artifacts (topology, `sof-ctl`, configs) to demo runtime on device.
- Connects user-facing flows (playback/record/volume/EQ) to backend generic control plumbing.

**Risks / gaps**
- Manual copy/deploy steps are error-prone (binary mismatch, stale configs, missing topology).
- “Self-explanatory” UI claim may hide missing troubleshooting paths for card/topology detection failures.
- No explicit version compatibility matrix between `sof-ctl`, topology, and scripts.
- Topology pattern may not generalize cleanly if codec/components differ from wm8960-oriented examples.

**Study notes**
- Confirm actual CLI flags and autodetection behavior in script sources (README is high-level).
- Validate whether EQ “realtime control” depends on specific control naming conventions in topology.
- For reproducible demos, create a checklist/script to automate asset copy + topology verification.

