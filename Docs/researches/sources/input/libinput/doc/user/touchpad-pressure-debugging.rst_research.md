# Research: sources/input/libinput/doc/user/touchpad-pressure-debugging.rst

Source group: `group-022656-b138eb5b23ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

# Research Notes — group-022656-b138eb5b23ad

## `sources/input/libinput/doc/user/tablet-support.rst`
- **Purpose:** Comprehensive behavior spec for libinput graphics tablet handling (tool/pad/touch, axes, proximity, modes, arbitration, bounds, handedness, eraser semantics).
- **Important symbols/config:** `LIBINPUT_DEVICE_CAP_TABLET_TOOL`, `...TABLET_PAD`, `...TOUCH`, `...POINTER`; key APIs include tool motion/axes getters, `libinput_tablet_tool_config_pressure_range_set()`, area/left-handed config, pad mode/button APIs.
- **Dependencies:** Kernel event nodes/capabilities, `libinput_device_group` for cross-node association, `libwacom` for semantic mappings (button meanings, left-handed capability), vendor firmware behavior (e.g., Wacom IDs, Microsoft eraser-state behavior).
- **Integration role:** Defines application-facing contracts for tablet UX policy decisions (absolute vs relative, pressure/tip interpretation, out-of-bounds handling, mode-aware pad bindings, unique tool tracking).
- **Risks:** Misinterpreting tip vs pressure; assuming pad buttons are semantic; relying on bounds-clamped transformed coords; pressure offset heuristics can fail; custom pressure range disables pressure-offset detection; tool ID format is vendor-specific/non-guaranteed.
- **Study notes:** Treat proximity/mode/tool identity as dynamic state machines; separate tool stream vs pad stream logic in callers.

## `sources/input/libinput/doc/user/tapping.rst`
- **Purpose:** Defines tap-to-click defaults and behavior, plus tap-and-drag and drag-lock variants.
- **Important symbols/config:** `libinput_device_config_tap_set_enabled()`, `_set_drag_enabled()`, `_set_drag_lock_enabled()`, tap mapping (1/2/3 finger to button mapping variants).
- **Dependencies:** Hardware finger-count capability and touch sensing quality; interactions with palm detection and clickpad button zones.
- **Integration role:** Core touchpad click emulation path where physical click UX is absent or optional.
- **Risks:** Default-disabled on most devices (except tap-only devices) can surprise integrators; tap recognition constrained by timing/motion/pressure/edge heuristics; multi-finger drag semantics depend on initial tap finger count.
- **Study notes:** Validate gesture conflicts and timeout UX under compositor-specific settings.

## `sources/input/libinput/doc/user/test-suite.rst`
- **Purpose:** Operational guide for libinput test execution, filtering, permissions, and CI-oriented suite partitioning.
- **Important symbols/config:** `libinput-test-suite`, `--filter-test`, `--filter-device`, `--filter-group`, `--list`, `--jobs`, `--verbose`; Meson suites: `valgrind`, `root`, `hardware`, `all`.
- **Dependencies:** `udev`, kernel `uinput`, root privileges for many tests, optional Xorg ignore config (`50-litest.conf`).
- **Integration role:** Regression safety net for behavior changes and distribution/CI validation.
- **Risks:** Running tests can interfere with active desktop; installed `libinput test-suite` can cause data loss on production hosts; non-root exits with code 77 (skip).
- **Study notes:** For debugging, disable parallelism and narrow filters before full-suite runs.

## `sources/input/libinput/doc/user/timestamps.rst`
- **Purpose:** Clarifies libinput event timestamp semantics and non-monotonic delivery cases.
- **Important symbols/config:** `CLOCK_MONOTONIC`; tap-generated delayed button events may carry earlier timestamps.
- **Dependencies:** Timeout-driven gesture recognizers (e.g., tapping/tap-and-drag) and multi-device event interleaving.
- **Integration role:** Guides consumers not to assume global event timestamp ordering across emitted stream.
- **Risks:** Logic that sorts or deduplicates strictly by timestamp can break; cross-device ordering bugs likely.
- **Study notes:** Use sequence/context-aware processing rather than monotonic-time assumptions.

## `sources/input/libinput/doc/user/tools.rst`
- **Purpose:** User guide for `libinput` helper CLI ecosystem (inspection, debugging, recording/replay, analysis, quirks).
- **Important symbols/config:** Subcommands `list-devices`, `list-kernel-devices`, `debug-events`, `debug-gui`, `record/replay`, `measure`, `analyze`, `quirks`.
- **Dependencies:** Root access to `/dev/input/event*`; installed manpages for sub-tool details.
- **Integration role:** Primary troubleshooting and reproducibility workflow (especially bug capture via record/replay).
- **Risks:** Output format explicitly unstable/human-oriented; `record` logs can become too large/noisy; incorrect option parity with desktop config can mislead debugging.
- **Study notes:** Bug reports should include concise `record` captures and verbose debug context.

## `sources/input/libinput/doc/user/touchpad-jitter.rst`
- **Purpose:** Explains jitter mitigation via hysteresis and fuzz calibration.
- **Important symbols/config:** Kernel axis `fuzz`, `libinput measure fuzz`, hwdb `EVDEV_ABS_*` overrides, `LIBINPUT_FUZZ_XX` udev properties.
- **Dependencies:** Kernel-provided ABS metadata and udev hwdb override pipeline.
- **Integration role:** Device calibration path for stable cursor motion on noisy touchpads.
- **Risks:** Wrong fuzz degrades responsiveness or allows jitter; auto hwdb generation may fail and require manual entry authoring.
- **Study notes:** libinput disables kernel-side fuzz behavior (sets to 0) and reapplies own hysteresis using remembered values.

## `sources/input/libinput/doc/user/touchpad-jumping-cursors.rst`
- **Purpose:** Documents cursor jump pathology, diagnostics, and bug-report expectations.
- **Important symbols/config:** Log warning text `"Touch jump detected and discarded."`; `libinput record` for evidence capture.
- **Dependencies:** Firmware/kernel correctness of MT coordinate continuity.
- **Integration role:** Field-debug reference for a common touchpad defect class.
- **Risks:** libinput can mitigate only some jumps; warning is rate-limited; residual smaller jumps may remain.
- **Study notes:** Special-case known ALPS devices emitting transient `4095/0` second-finger coordinates.

## `sources/input/libinput/doc/user/touchpad-pressure-debugging.rst`
- **Purpose:** Procedure for deriving and validating local quirks for pressure/size thresholds.
- **Important symbols/config:** `libinput measure touchpad-pressure`, `libinput measure touch-size`, `--touch-thresholds`, `--palm-threshold`, `--thumb-threshold`; quirks attrs `AttrPressureRange`, `AttrPalmPressureThreshold`, `AttrThumbPressureThreshold`, `AttrTouchSizeRange`.
- **Dependencies:** Device axes support (`ABS_*PRESSURE`, `ABS_MT_MAJOR`), local quirks file `/etc/libinput/local-overrides.quirks`, DMI matching.
- **Integration role:** Hardware bring-up/tuning path feeding upstream quirk data.
- **Risks:** Quirk schema is not stable public API; bad matching can over-apply; interactive calibration is hardware-specific and non-portable.
- **Study notes:** Validate with `libinput quirks list` before compositor restart; upstream bug report is expected endpoint.

## `sources/input/libinput/doc/user/touchpad-pressure.rst`
- **Purpose:** Conceptual model of pressure/touch-size-based touch detection and threshold sourcing.
- **Important symbols/config:** Kernel signals `BTN_TOUCH`, `ABS_PRESSURE`, `ABS_MT_PRESSURE`, `ABS_MT_TOUCH_MAJOR/MINOR`, `ABS_MT_WIDTH_MAJOR/MINOR`; device quirks-backed thresholds.
- **Dependencies:** Kernel axis availability and per-device quirk database quality.
- **Integration role:** Foundational logic for touch-down gating, accidental-touch filtering, and palm/thumb support.
- **Risks:** Pressure/size data often unreliable or device-specific; touch-size logic needs quirk presence to be effective.
- **Study notes:** Preference for touch-size when available, otherwise pressure or BTN_TOUCH fallback.

## `sources/input/libinput/doc/user/touchpad-thumb-detection.rst`
- **Purpose:** Describes multi-signal thumb classification strategy.
- **Important symbols/config:** Detection modes: pressure/size thresholds, positional thumb zones, speed-based inference, relative finger-position inference.
- **Dependencies:** Touchpad geometry, pressure/size support, and device quirks thresholds.
- **Integration role:** Prevents false gesture/button interpretations, especially on clickpads during button-hold interactions.
- **Risks:** Bottom-edge sensing unreliability can complicate classification; interaction-dependent heuristics may misclassify in edge cases.
- **Study notes:** Thumb handling is contextual, not a single-threshold binary.

## `sources/input/libinput/doc/user/touchpads.rst`
- **Purpose:** Taxonomy of touchpad hardware properties and behavioral implications.
- **Important symbols/config:** Kernel properties/events `INPUT_PROP_BUTTONPAD`, `INPUT_PROP_SEMI_MT`, `BTN_TOOL_*TAP`; categories: physical buttons/clickpad/forcepad, single/partial/pure/semi-MT.
- **Dependencies:** Kernel-reported capabilities (slots, props), device form factor (internal vs external).
- **Integration role:** Background model for feature availability (scrolling, gestures, palm/thumb quality, arbitration on tablet hybrids).
- **Risks:** Capability detection vs tracking capacity mismatch can mislead feature assumptions; semi-MT coordinate ambiguity affects gesture quality.
- **Study notes:** Distinguish “detects N fingers” from “tracks N fingers”.

## `sources/input/libinput/doc/user/trackpoint-configuration.rst`
- **Purpose:** Guidance for calibrating/overriding the trackpoint normalization multiplier via quirks.
- **Important symbols/config:** `AttrTrackpointMultiplier`; validation with `libinput quirks list`; debug with `libinput debug-gui`.
- **Dependencies:** Device quirks system, local override deployment, DMI/name matching for narrow scope.
- **Integration role:** Normalizes device delta ranges before standard acceleration profile is applied.
- **Risks:** Multiplier affects all users on matched hardware; misuse as personal preference control is discouraged; broad match patterns can cause regressions.
- **Study notes:** Only pursue when speed setting range cannot cover usable behavior.

## `sources/input/libinput/doc/user/trackpoints.rst`
- **Purpose:** Overview of trackpoint behavior and data characteristics.
- **Important symbols/config:** Default button-scrolling behavior; “Magic Trackpoint Multiplier” reference.
- **Dependencies:** Trackpoint firmware reporting rates/delta ranges, button wiring conventions (including T440 caveats).
- **Integration role:** Explains why trackpoints need separate normalization and default scroll modality.
- **Risks:** Middle-button drag conflicts with default button scrolling; highly variable delta scales across laptops.
- **Study notes:** Pressure-to-motion mapping is non-physical and nonlinear.

## `sources/input/libinput/doc/user/troubleshooting.rst`
- **Purpose:** Toctree index for troubleshooting documentation cluster.
- **Important symbols/config:** Aggregates tools, quirks, touchpad/trackpoint/tablet and specific issue guides.
- **Dependencies:** Sphinx doc linking structure.
- **Integration role:** Entry point tying diagnostic workflows together.
- **Risks:** None technical in-file; discoverability depends on keeping linked pages current.
- **Study notes:** Use as navigation hub, not a normative behavior spec.

## `sources/input/libinput/doc/user/what-is-libinput.rst`
- **Purpose:** Defines libinput scope, non-goals, and stack placement in Wayland/X.Org ecosystems.
- **Important symbols/config:** Capability-centric model (not “device type” API), support boundaries for common vs experimental devices.
- **Dependencies:** Compositor or X driver (`xf86-input-libinput`) integration layers.
- **Integration role:** Architectural and product-boundary reference for contributors and downstream integrators.
- **Risks:** Misaligned expectations around feature modularity (“not a box of legos”) and niche device support.
- **Study notes:** Core framing: broad common-case support with constrained maintenance surface.

## `sources/input/libinput/doc/user/wheel-api.rst`
- **Purpose:** Specifies wheel scrolling event APIs, deprecation path, and high-resolution semantics.
- **Important symbols/config:** Deprecated `LIBINPUT_EVENT_POINTER_AXIS` vs preferred `LIBINPUT_EVENT_POINTER_SCROLL_WHEEL` (since 1.19); `libinput_event_pointer_get_scroll_value_v120()`.
- **Dependencies:** Kernel high-resolution wheel support (Linux 5.0+), device click angle/resolution behavior.
- **Integration role:** Guides consumers to a stable, cross-device scroll abstraction (`v120`) and migration away from legacy axis handling.
- **Risks:** Handling both axis and wheel streams causes double-processing and ordering bugs; event streams are independent and not correlatable.
- **Study notes:** Treat each event type as separate pipeline; normalize user-facing scroll using `v120` multiples/fractions.

