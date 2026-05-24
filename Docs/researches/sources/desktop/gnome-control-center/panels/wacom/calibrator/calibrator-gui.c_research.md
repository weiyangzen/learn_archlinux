# Research: sources/desktop/gnome-control-center/panels/wacom/calibrator/calibrator-gui.c

Source group: `group-010142-fbc69697e354`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `COPYING`
- **Purpose**: Declares licensing terms for the calibrator source subtree, using MIT/X11 wording and warranty disclaimer.
- **Important symbols/configuration**: No code symbols; legal text requires copyright + permission notice retention.
- **Dependencies**: None at runtime/build; legal dependency on keeping notices in redistributed copies.
- **Integration role**: Governs reuse/distribution expectations for files that follow this license in the calibrator component.
- **Risks**: This directory also contains GPL-licensed files; mixed-license provenance must be tracked per-file to avoid incorrect relicensing assumptions.
- **Study notes**: Treat `COPYING` as umbrella guidance, but trust each file header for authoritative license in compliance reviews.

## `calibrator-gui.c`
- **Purpose**: Implements full-screen GTK calibration UI flow (`CcCalibArea`) around click capture, progress/timeout handling, and finish callback dispatch.
- **Important symbols/configuration**: `CcCalibArea`, `MAX_TIME` (15s), `END_TIME` (0.75s), `set_active_target()`, `on_gesture_press()`, `set_calibration_status()`, `cc_calib_area_get_padding()`.
- **Dependencies**: GTK4 event controllers/gestures/revealers/stack/window APIs; GLib main loop (`g_timeout_add`, `g_idle_add`); `CcCalibrator`; `CcClock`; `GsdDeviceManager` device filtering.
- **Integration role**: Orchestrates user interaction and delegates math/state validation to `calibrator.c`; exports public lifecycle API (`new/finish/free/get_axis/get_padding`) used by the Wacom panel.
- **Risks**: `display` parameter in `cc_calib_area_new()` is unused; finish callback is mandatory but not null-guarded after construction; device filtering may ignore valid inputs if device identity mapping changes; timeout auto-finishes even on partial progress.
- **Study notes**: Follow signal chain: fullscreen notification reveals title/subtitle and activates first target; each valid click advances calibrator state and resets clock; completion path differs for success (brief success page) vs failure (immediate close).

## `calibrator-gui.h`
- **Purpose**: Public interface for calibration UI object and axis/padding data exchange.
- **Important symbols/configuration**: `XYinfo` min/max normalized axis struct; `CcCalibArea` final type; `FinishCallback`; API entry points for construction, completion, axis retrieval, and padding retrieval.
- **Dependencies**: GTK types (`GtkWindow` inheritance), GLib macros, and `gsd-device-manager.h` (`GsdDevice` in constructor signature).
- **Integration role**: Contract layer between Wacom panel logic and calibrator UI implementation.
- **Risks**: Header exposes `GsdDevice` dependency directly, tightening coupling to gsd device manager APIs.
- **Study notes**: `XYinfo` is shared between GUI and core calibrator math, so it is a key data contract.

## `calibrator.blp`
- **Purpose**: Blueprint UI template for `CcCalibArea`, defining layout, target markers, clock widget, revealers, and success page.
- **Important symbols/configuration**: Template `$CcCalibArea`; `Stack stack`; 8x8 `Grid`; `target1..target4` image nodes (initially `sensitive: false`); `title_revealer`, `subtitle_revealer`, `error_revealer`; success icon `check-plain-symbolic`.
- **Dependencies**: GTK 4 blueprint compiler output consumed as `calibrator.ui`; custom widget `$CcClock`.
- **Integration role**: Bound in `calibrator-gui.c` via template child bindings and drives runtime widget references.
- **Risks**: Static geometry assumptions (`width-request`/`height-request` for targets, fixed icon sizing) may scale poorly on unusual DPI/screens.
- **Study notes**: Visual state is mostly controlled through sensitivity toggles and revealer animations from code, not multiple templates.

## `calibrator.c`
- **Purpose**: Core calibration state machine and coordinate transformation logic, independent from UI toolkit details.
- **Important symbols/configuration**: `NUM_BLOCKS`=8 model; `CcCalibratorState`; thresholds `threshold_doubleclick` and `threshold_misclick`; `cc_calibrator_add_click()` misclick/double-click checks; `cc_calibrator_finish()` normalization + corner-offset compensation + optional axis swap.
- **Dependencies**: GLib/GObject type system; `GdkRectangle` geometry storage; `XYinfo` from GUI header.
- **Integration role**: Supplies deterministic calibration behavior to `calibrator-gui.c`, which feeds clicks and reads final axis/swap results.
- **Risks**: `cc_calibrator_finish()` divides by geometry width/height without explicit zero checks (depends on geometry being set via size allocation first); orientation heuristic (`swap_xy = width < height`) is simplistic and noted by in-code FIXME.
- **Study notes**: Misclick logic enforces expected axis alignment between sequential targets; failed check resets full state to upper-left, which directly explains “restart” UX behavior.

## `calibrator.h`
- **Purpose**: Public API for the core calibrator object/state machine.
- **Important symbols/configuration**: `CcCalibratorState` enum order defines click progression; constructor + threshold getter/reset/geometry update/state getter/add_click/finish APIs.
- **Dependencies**: GLib and `calibrator-gui.h` (for `XYinfo` type).
- **Integration role**: Shared boundary used by UI layer and potentially tests/static libs built in `meson.build`.
- **Risks**: Constructor declaration typo `threshold_mislick` (missing `c`) differs from implementation parameter naming; harmless at ABI level but maintenance/readability hazard.
- **Study notes**: Enum terminal `CC_CALIBRATOR_STATE_COMPLETE` is used both as final state and array bound sentinel in implementation.

## `cc-clock.c`
- **Purpose**: Custom GTK widget rendering/animating a circular countdown and emitting `finished` when elapsed.
- **Important symbols/configuration**: `CcClock` fields (`duration`, `start_time`, `running`); property `duration` (construct-only param but mutable via setter); signal `finished`; constants `CLOCK_RADIUS`, `CLOCK_LINE_WIDTH`, `CLOCK_LINE_PADDING`.
- **Dependencies**: GTK4 drawing lifecycle (`snapshot`, `measure`, `map`), `GdkFrameClock` update loop, Cairo drawing APIs, GLib monotonic time.
- **Integration role**: Timeout engine for calibration UI; `calibrator-gui.c` resets duration on each click and finalizes flow on `finished`.
- **Risks**: Frame-clock `update` connection occurs on map and is not explicitly disconnected here (lifecycle relies on object teardown/map semantics); duration unit is milliseconds but converted with `*1000` to microseconds, easy to misuse if callers assume seconds.
- **Study notes**: `cc_clock_set_duration()` immediately resets/restarts clock, so duration updates are behavioral, not just configuration.

## `cc-clock.h`
- **Purpose**: Public declaration for the countdown widget type and control API.
- **Important symbols/configuration**: `CC_TYPE_CLOCK`, `cc_clock_new()`, `cc_clock_reset()`, `cc_clock_set_duration()`, `cc_clock_get_duration()`.
- **Dependencies**: GLib/GTK declarations.
- **Integration role**: Included by UI controller (`calibrator-gui.c`) and referenced in widget template binding (`g_type_ensure(CC_TYPE_CLOCK)`).
- **Risks**: Manual `GType cc_clock_get_type(void);` is redundant with `G_DECLARE_FINAL_TYPE`; usually harmless but unnecessary duplication.
- **Study notes**: API surface is intentionally minimal: duration and reset only, no pause/resume semantics.

## `meson.build`
- **Purpose**: Build definition for calibrator component sources, UI compilation, and static library targets (normal + test-flavored cflags).
- **Important symbols/configuration**: `common_sources`, `ui_sources`, blueprint `custom_target` batch compile to `.ui`, `calibrator_deps = deps + [libdevice_dep, m_dep]`, static libs `libwacom_calibrator` and `libwacom_calibrator_test`.
- **Dependencies**: Meson `fs` module, `blueprint_compiler`, external deps (`libdevice_dep`, math lib `m_dep`), shared vars (`deps`, `cappletname`, `top_inc`, `cflags`, `test_cflags`).
- **Integration role**: Produces reusable static artifacts linked into the Wacom panel and test binaries; ensures UI blueprint becomes runtime resource input.
- **Risks**: If blueprint compilation output/resource wiring elsewhere is misconfigured, runtime template loading in `calibrator-gui.c` will fail.
- **Study notes**: Separate test static library suggests same code is built under stricter/different flags for test harnesses.

## `target.svg`
- **Purpose**: Vector asset for calibration target marker (crosshair + concentric circles) used by target `Image` widgets.
- **Important symbols/configuration**: 200x200 canvas with `viewBox 52.916666...`; white stroked horizontal/vertical lines plus two ellipses.
- **Dependencies**: SVG rendering pipeline in GTK/theme/resource packaging.
- **Integration role**: Visual affordance indicating where users should tap/click during each calibration step.
- **Risks**: White-only strokes may have low contrast on bright backgrounds depending on compositor/theme/backdrop.
- **Study notes**: Inkscape metadata indicates hand-authored asset; geometry is centered and symmetric, matching four-corner calibration workflow.

