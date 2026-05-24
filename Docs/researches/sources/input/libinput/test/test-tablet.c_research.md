# Research: sources/input/libinput/test/test-tablet.c

Source group: `group-022678-b74f97173b87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/test/test-tablet.c`

- **Purpose:** End-to-end regression suite for libinput tablet-tool behavior. It validates event ordering, state transitions, tool identity, configuration APIs, and device-quirk handling across pen/eraser/mouse/totem-like tablet inputs.

- **Important symbols/configuration:**
- `pick_stylus_or_btn0()` chooses the primary stylus button abstraction (`BTN_STYLUS` vs `BTN_0` for totem devices).
- Core helper functions: `rotate_event()`, `device_has_calibration()`, `get_tool_xy()`, `assert_pressure()`, `paired_device()`, `assert_touch_is_arbitrated()`, plus left-handed verification helpers.
- Test entrypoints are `START_TEST(...)` blocks; grouped at end via `TEST_COLLECTION(tablet)`, `TEST_COLLECTION(tablet_left_handed)`, `TEST_COLLECTION(tablet_eraser)`, `TEST_COLLECTION(tablet_proximity)`, `TEST_COLLECTION(tablet_tip)`.
- Extensive parameterized coverage via `litest_with_parameters(...)` for axis choice, tilt cases, left-handed transitions, pressure-range modes, eraser mappings, and Huion quirk toggles.
- Key libinput configs exercised: left-handed, calibration matrix, tablet area rectangle, pressure range, eraser-button mode/button, send-events modes, accel profile behavior for relative tools.
- Compile-time branch: `#ifdef HAVE_LIBWACOM` changes expectations for left-handed availability/tool naming/rotation paths.

- **Dependencies:**
- External APIs: `libinput` event/config APIs, `libevdev` capability/absinfo/event injection.
- Test framework: `litest` helpers/macros (`litest_tablet_*`, `litest_touch_*`, assertions, timeout helpers, parametrization).
- Optional libwacom database lookup for calibration/left-handed-related capability inference.

- **Integration role:**
- Serves as high-signal behavioral contract for `evdev-tablet` pipeline and related quirks.
- Validates cross-device, cross-tool consistency (serial/tool object identity, capability reporting, pressure normalization).
- Protects tricky state logic: forced proximity-out timer, button/tip release synthesis on device removal/prox transitions, direct pen↔eraser switching, touch arbitration between paired tablet+finger devices.
- Encodes known edge cases and historical regressions (comments reference specific bug/quirk scenarios, including timing/order-sensitive sequences).

- **Risks / fragility points:**
- Time- and order-sensitive tests (`litest_timeout_tablet_proxout`, tap/hold/arbitration timers) can be flaky under slow CI.
- Many tests depend on smoothing workarounds and exact event sequencing; small internal pipeline changes can break assertions without functional regressions.
- Device-specific constants and assumptions (hardcoded ranges/IDs/tool IDs) increase maintenance cost when fixtures evolve.
- Behavior diverges significantly with/without `HAVE_LIBWACOM`, so coverage differs by build environment.
- Some tests acknowledge known imperfect behavior (`FIXME` in pressure-range across multiple tablets), so they may codify current quirks rather than ideal semantics.

- **Study notes:**
- Start from the `TEST_COLLECTION(...)` blocks to map feature coverage quickly.
- Then read helper functions to understand recurring event patterns (`dispatch`, `drain`, synthetic EV_* sequences).
- Pay close attention to “config applies after prox-out/prox-in” semantics; many tests assert deferred effect.
- For debugging failures, first classify by domain: tip/proximity, tool identity, pressure normalization, arbitration, or left-handed transforms.
- Use this file as behavioral spec for tablet state machine transitions before touching `evdev-tablet` logic.

