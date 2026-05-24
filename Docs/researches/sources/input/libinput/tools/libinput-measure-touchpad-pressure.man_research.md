# Research: sources/input/libinput/tools/libinput-measure-touchpad-pressure.man

Source group: `group-022683-3ebeb8ddbc73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libinput/tools/libinput-analyze-buttons.man`
- **Purpose:** Man page for `libinput analyze buttons`; documents analyzing button-state timing from `libinput record` YAML.
- **Key options:** `--threshold=<ms>` (documented as highlighting deltas *less than* threshold), `--help`.
- **Integration:** Part of `libinput(1)` analyze subtools; positioned as unstable debugging output.
- **Risks/notes:** Keep in sync with Python tool behavior/help text.

### `sources/input/libinput/tools/libinput-analyze-buttons.py`
- **Purpose:** Reads recorded evdev frames and prints per-button timeline with inter-frame delta.
- **Important symbols:** `Timestamp`, `ButtonFrame`, `frames(events)` generator, BTN filter excluding `BTN_TOOL_*`, terminal color constants.
- **Dependencies:** `yaml`, `libevdev`, recording schema (`devices[0].events[*].evdev`), stdout TTY detection.
- **Integration role:** One `libinput analyze` feature backend for post-mortem button debugging.
- **Risks/study notes:** CLI help says “above threshold” but logic colors when `delta_ms < threshold`; only first device is used; assumes expected YAML structure.

### `sources/input/libinput/tools/libinput-analyze-per-slot-delta.man`
- **Purpose:** Documents touch-slot delta analyzer output, semantics, and symbols (`++++++`, arrows, slot columns).
- **Key options:** `--use-mm`, `--use-st`, `--use-absolute`, `--threshold`, `--ignore-below`, `--show-distance`.
- **Integration:** Debug-only analyzer under `libinput analyze`.
- **Risks/notes:** Dense output semantics; docs are essential to interpret tool output correctly.

### `sources/input/libinput/tools/libinput-analyze-per-slot-delta.py`
- **Purpose:** Computes and prints per-slot movement direction/magnitude across SYN frames.
- **Important symbols:** `SlotFormatter`, `SlotState`, `Slot`, `Point`; slot lifecycle via `ABS_MT_SLOT`/`ABS_MT_TRACKING_ID`; ST fallback path.
- **Dependencies:** `libevdev`, `yaml`, math functions, recording format including absinfo/resolution.
- **Integration role:** Touch-motion diagnostics for MT/ST and pressure-threshold visualization.
- **Risks/study notes:** ST mode comment notes ordering dependency (KEY before XY); many format/color branches increase regression risk; relies on valid absinfo for mm conversion.

### `sources/input/libinput/tools/libinput-analyze-recording.man`
- **Purpose:** Docs for tabular recording summarizer (`libinput analyze recording`).
- **Key output model:** Time + selected axes + key state per frame.
- **Integration:** Analyze subcommand in libinput tool suite.
- **Risks/notes:** Output contract explicitly unstable.

### `sources/input/libinput/tools/libinput-analyze-recording.py`
- **Purpose:** Builds per-frame table of non-key/non-switch axes plus key states from recording YAML.
- **Important symbols:** `format_value()`, `is_tracked_axis()`, `interesting_axes()`, continuation compression (`... +N`), `--ignore/--only/--print-state`.
- **Dependencies:** `yaml`, `libevdev`, TTY behavior.
- **Integration role:** General-purpose recording introspection, complementary to specialized analyzers.
- **Risks/study notes:** Likely bug at tail: references `code` instead of loop variable when checking MT range (can raise `NameError`); only first device processed; axis allow/deny conflicts are CLI-guarded.

### `sources/input/libinput/tools/libinput-analyze-touch-down-state.man`
- **Purpose:** Documents tool that prints per-slot touch-down transitions to detect stuck touches.
- **Key option:** `--use-st` for BTN_TOOL-based simplified output.
- **Integration:** Analyze feature in libinput suite.
- **Risks/notes:** Minor manpage typo in command string (`touch-down\state`) is visible doc quality issue.

### `sources/input/libinput/tools/libinput-analyze-touch-down-state.py`
- **Purpose:** Tracks slot state machine (`NONE/BEGIN/UPDATE/END`) and prints only on state changes.
- **Important symbols:** `Slot` class with transition asserts, `tool_slot_map`, SYN_REPORT boundary logic.
- **Dependencies:** `yaml`, `libevdev`, MT slot absinfo.
- **Integration role:** Fast stuck-touch forensic output.
- **Risks/study notes:** `--use-st` sizing logic appears fragile (`nslots` handling and `max(..., mapped_index)` without clear `+1`), worth focused validation.

### `sources/input/libinput/tools/libinput-analyze.c`
- **Purpose:** Thin dispatcher for `libinput analyze <feature>`.
- **Important symbols:** `usage()`, getopt `--help`, `tools_exec_command("libinput-analyze", ...)`.
- **Dependencies:** shared tool launcher (`shared.h`).
- **Integration role:** Stable CLI entrypoint delegating to feature executables.
- **Risks/notes:** Minimal logic; failures mostly delegation/path-related.

### `sources/input/libinput/tools/libinput-analyze.man`
- **Purpose:** Top-level manual for `libinput analyze` umbrella command.
- **Important content:** Feature index to buttons/per-slot/recording/touch-down tools.
- **Integration:** User-facing discoverability layer.
- **Risks/notes:** Must stay synchronized with actual compiled/installed subtools.

### `sources/input/libinput/tools/libinput-debug-events.c`
- **Purpose:** Live libinput event stream printer with optional motion-event compression and runtime configuration application.
- **Important symbols/config:** `handle_and_print_events`, `compress_motion_events`, `be_quiet`, backend selection (`--udev`/`--device`), `tools_parse_option`.
- **Dependencies:** `libinput`, `libevdev` names, polling/signals, shared helper stack (`tools_open_backend`, `tools_device_apply_config`).
- **Integration role:** Core interactive debug CLI for raw libinput behavior.
- **Risks/study notes:** Compression relies on ANSI cursor movement + TTY; subtle event-repeat logic depends on `log_serial`; broad option surface increases compatibility/test burden.

### `sources/input/libinput/tools/libinput-debug-events.man`
- **Purpose:** Full CLI/behavior docs for `debug-events`, including shared configuration options.
- **Important content:** Security note about obfuscated keycodes and `--show-keycodes`.
- **Integration:** Primary user/operator reference for runtime diagnostics.
- **Risks/notes:** Large option matrix; drift against implementation is a key maintenance risk.

### `sources/input/libinput/tools/libinput-debug-gui.c`
- **Purpose:** GTK visualizer for libinput + optional evdev side-channel rendering.
- **Important symbols:** massive `struct window` state, per-event handlers (pointer/touch/gesture/tablet/pad), Wayland/X11 pointer lock paths.
- **Dependencies:** GTK(3/4), Cairo, GLib main loop, libinput/libevdev, optional Wayland/X11 protocol APIs, shared tooling.
- **Integration role:** Rich graphical diagnostics beyond textual debug-events.
- **Risks/study notes:** High complexity and platform-conditional code (`#ifdef HAVE_GTK_*`); pointer lock backend differences and evdev/libinput dual state can diverge.

### `sources/input/libinput/tools/libinput-debug-gui.man`
- **Purpose:** Describes visual semantics of each on-screen diagnostic widget.
- **Important content:** Esc-to-exit, exclusive grab behavior, feature-by-feature interpretation.
- **Integration:** Critical for interpreting GUI signals correctly during debugging.
- **Risks/notes:** Documentation breadth must track implementation changes in rendering logic.

### `sources/input/libinput/tools/libinput-debug-tablet-pad.c`
- **Purpose:** Interactive terminal dashboard for tablet-pad libinput state plus raw evdev state.
- **Important symbols:** `struct context` dual-state fields, `print_bar()`, `handle_libinput_events()`, `handle_libevdev_events()`.
- **Dependencies:** libinput + libevdev + udev, polling, ANSI terminal control.
- **Integration role:** Specialized diagnostics for rings/strips/dials/buttons.
- **Risks/study notes:** Usage text says `debug-tablet` (likely copy/paste typo); verify fd lifecycle for evdev path and dial accumulation semantics.

### `sources/input/libinput/tools/libinput-debug-tablet-pad.man`
- **Purpose:** Manual for tablet-pad debug tool behavior and invocation.
- **Integration:** User guidance for interactive pad diagnostics.
- **Risks/notes:** Keep command naming/examples aligned with binary (`debug-tablet-pad`).

### `sources/input/libinput/tools/libinput-debug-tablet.c`
- **Purpose:** Interactive terminal dashboard for tablet tool axes/buttons, plus evdev comparison.
- **Important symbols:** `update_tablet_axes`, tool proximity/tip/button handlers, normalized bar output.
- **Dependencies:** libinput/libevdev, udev device lookup, ANSI terminal redraw.
- **Integration role:** Tablet-focused low-level diagnostics and quirk validation aid.
- **Risks/study notes:** Parallel libinput+evdev state tracking is useful but sensitive to mismatched event timing.

### `sources/input/libinput/tools/libinput-debug-tablet.man`
- **Purpose:** Docs for tablet axis debug tool.
- **Integration:** Operator-facing usage for interactive calibration/debug.
- **Risks/notes:** Should remain consistent with supported options and behavior.

### `sources/input/libinput/tools/libinput-list-devices.c`
- **Purpose:** Enumerates libinput-recognized devices and prints default config capabilities.
- **Important symbols:** many `*_default()` helpers; `print_device_notify()`; pad mode-group introspection.
- **Dependencies:** libinput config APIs, libudev, libevdev name lookups, shared backend open.
- **Integration role:** Baseline inventory + default-policy visibility for troubleshooting.
- **Risks/study notes:** Very broad API surface means frequent updates when libinput config options evolve; output is diagnostic, not stable API.

### `sources/input/libinput/tools/libinput-list-devices.man`
- **Purpose:** Documents device listing behavior, defaults vs runtime config, and caveats.
- **Integration:** Explains interpretation limits (defaults only, not compositor/Xorg-modified runtime state).
- **Risks/notes:** Important to avoid user misinterpretation of “supported vs configurable”.

### `sources/input/libinput/tools/libinput-list-kernel-devices.man`
- **Purpose:** Manual for listing kernel input devices (`event*` or HID view with `--hid`).
- **Integration:** Complements `list-devices` by showing kernel-level availability.
- **Risks/notes:** Distinguishes “kernel visible” from “libinput handled”, useful triage hint.

### `sources/input/libinput/tools/libinput-list-kernel-devices.py`
- **Purpose:** Enumerates input devices via `pyudev`; optional HID grouping with hidraw+evdev mapping.
- **Important symbols:** `list_devices()`, `HidDevice`, `list_hid_devices()`.
- **Dependencies:** `pyudev`, Linux udev properties (`DEVPATH`, `HID_ID`, `NAME`).
- **Integration role:** Python-side kernel inventory tool used via `libinput list-kernel-devices`.
- **Risks/study notes:** Assumes specific udev property presence/format; nested loops over devices may be costly on very large systems but acceptable for debug tool.

### `sources/input/libinput/tools/libinput-measure-fuzz.man`
- **Purpose:** Docs for fuzz inspection/suggestion helper.
- **Key point:** Explicitly states it currently suggests/prints rather than true measurement.
- **Integration:** `libinput measure fuzz` feature documentation.
- **Risks/notes:** User expectations must be managed (advisory tool, not automated calibration).

### `sources/input/libinput/tools/libinput-measure-fuzz.py`
- **Purpose:** Inspects current fuzz settings (udev property + axis), proposes hwdb overrides, can test via `systemd-hwdb`/`udevadm trigger`.
- **Important symbols:** `Device`, `check_property`, `check_axes`, `write_udev_rule`, `test_hwdb_entry`.
- **Dependencies:** `libevdev`, `pyudev`, subprocess calls to system tools, DMI modalias parsing.
- **Integration role:** Guided workflow for generating/updating fuzz-related hwdb overrides.
- **Risks/study notes:** Edits system hwdb paths and triggers udev; rule matching heuristics are best-effort and explicitly imperfect.

### `sources/input/libinput/tools/libinput-measure-touch-size.man`
- **Purpose:** Documents interactive touch-size/orientation capture and threshold options.
- **Key options:** `--touch-thresholds`, `--palm-threshold`.
- **Integration:** Measurement subtool for touch size/palm tuning.
- **Risks/notes:** Single-finger expectation matters for data validity.

### `sources/input/libinput/tools/libinput-measure-touch-size.py`
- **Purpose:** Records touch major/minor/orientation over sequences and tags logical down/palm/thumb using thresholds.
- **Important symbols:** `Range`, `Touch`, `TouchSequence`, `Device._init_thresholds_from_quirks`.
- **Dependencies:** `libevdev`, `pyudev`, `libinput quirks list` subprocess output.
- **Integration role:** Empirical data collection for touch-size-related bug reports/quirk tuning.
- **Risks/study notes:** Warns it cannot handle multi-finger reliably; depends on quirks command availability and output format.

### `sources/input/libinput/tools/libinput-measure-touchpad-pressure.man`
- **Purpose:** Manual for interactive pressure-threshold measurement and threshold overrides.
- **Key options:** `--touch-thresholds`, `--palm-threshold`, `--thumb-threshold`.
- **Integration:** Measurement workflow for touchpad pressure behavior tuning.
- **Risks/notes:** Docs tie output to palm/pressure interpretation; explicit bug-report use case.

### `sources/input/libinput/tools/libinput-measure-touchpad-pressure.py`
- **Purpose:** Interactive pressure sequence capture with live threshold adjustment keys and summary fields.
- **Important symbols:** `TableFormatter`, `TouchSequence`, device threshold init from quirks, keyboard tuning loop (`qawsedrf`).
- **Dependencies:** `libevdev`, `pyudev`, terminal raw mode (`termios`, `tty`, `select`), quirks subprocess.
- **Integration role:** Operator-in-the-loop calibration of down/up/palm/thumb pressure thresholds.
- **Risks/study notes:** Terminal-mode handling is delicate; tool states it is invalid for multi-finger data; thresholds must preserve `down > up`.

### `sources/input/libinput/tools/libinput-measure-touchpad-size.man`
- **Purpose:** Documents interactive touchpad physical-size calibration from observed axis range.
- **Input contract:** Mandatory physical size `WxH`.
- **Integration:** Measurement tool producing hwdb snippet suggestions.
- **Risks/notes:** Output intended for hwdb editing workflow; user validation required.

### `sources/input/libinput/tools/libinput-measure-touchpad-size.py`
- **Purpose:** Captures edge traversal to infer effective ABS range, computes resolution, prints candidate hwdb override entry.
- **Important symbols:** `Touchpad` class (range tracking + ASCII visualization), `dimension()`, `dmi_modalias_match()`.
- **Dependencies:** `libevdev`, `pyudev`, DMI modalias, ABS axis metadata.
- **Integration role:** Bridges physical dimensions to kernel axis/resolution override recommendations.
- **Risks/study notes:** DMI rule matching is heuristic; warns when overrides already exist; requires careful human review before deployment.

### `sources/input/libinput/tools/libinput-measure-touchpad-tap.man`
- **Purpose:** Docs for tap timing measurement with `summary` and `dat` formats.
- **Important content:** Explicit warning that output groups use different sort orders.
- **Integration:** Measurement feature for tap-to-click behavior analysis.
- **Risks/notes:** Known limitation: no pressure integration in measurement model.

### `sources/input/libinput/tools/libinput-measure-touchpad-tap.py`
- **Purpose:** Captures BTN_TOUCH down/up timing and reports tap-duration stats or structured `.dat` output.
- **Important symbols:** `Touch` (`down/up/tdelta`), `Device.handle_btn_touch`, `print_summary`, `print_dat`.
- **Dependencies:** `libevdev`, `pyudev`, optional non-tty output redirection behavior.
- **Integration role:** Fast tap-latency profiling for user behavior vs tap detection thresholds.
- **Risks/study notes:** Single-finger only; assumes balanced BTN_TOUCH press/release ordering; contains some dead/legacy code paths (`handle_syn`-style remnants).

### `sources/input/libinput/tools/libinput-measure.c`
- **Purpose:** Thin dispatcher for `libinput measure <feature>`.
- **Important symbols:** getopt `--help`, `tools_exec_command("libinput-measure", ...)`.
- **Dependencies:** shared launcher infra.
- **Integration role:** Stable umbrella entrypoint for measure subtools.
- **Risks/notes:** Minimal direct risk; feature dispatch path correctness is key.

### `sources/input/libinput/tools/libinput-measure.man`
- **Purpose:** Top-level man page for measure umbrella command and feature index.
- **Integration:** Discoverability and coarse behavior contract.
- **Risks/notes:** Feature list must track installed subcommands.

### `sources/input/libinput/tools/libinput-quirks.c`
- **Purpose:** CLI for quirks DB inspection (`list`) and parser validation (`validate`).
- **Important symbols:** `log_handler` with verbosity mapping, data-dir/override-file resolution, `quirks_init_subsystem`, device resolution from `/sys` or devnode.
- **Dependencies:** quirks subsystem APIs, udev, shared helpers, builddir detection.
- **Integration role:** Primary diagnostic tool for quirk provenance and DB integrity.
- **Risks/study notes:** Error path typo (“Unnkown”) is minor; behavior differs in build-tree vs installed env due data-dir selection logic.

### `sources/input/libinput/tools/libinput-quirks.man`
- **Purpose:** Documentation for quirks `list` and `validate` modes and `--data-dir`/`--verbose`.
- **Integration:** User-facing contract for quirks DB debugging.
- **Risks/notes:** Should remain aligned with actual action parsing and defaults in C tool.

