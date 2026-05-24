# Research: sources/input/libinput/test/test-touchpad-tap.c

Source group: `group-022680-fd9c10a379b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libinput/test/test-touchpad-tap.c`

- **Purpose**: End-to-end behavioral test suite for libinput touchpad tapping. It validates tap recognition, multi-finger button mapping, tap-and-drag/drag-lock state transitions, palm interactions, and interaction with physical clicks/scroll/gestures across many device classes.
- **Important symbols/configuration**:
  - `START_TEST(...)` blocks define scenario tests; naming is behavior-driven (`touchpad_*`, `clickpad_*`).
  - `TEST_COLLECTION(touchpad_tap)`, `TEST_COLLECTION(touchpad_tap_drag)`, `TEST_COLLECTION(touchpad_tap_palm)` register tests into three major domains.
  - Parameterized runs via `litest_with_parameters(...)` cover combinatorics (`fingers`, `taps`, `map`, `edge`, `which`, etc.).
  - Core config toggles exercised: tap enable/disable, tap map (`LRM`/`LMR`), drag enable, drag-lock modes (`timeout`, `sticky`), hold gestures, 2fg scroll.
  - Local helper `touchpad_has_palm_pressure()` gates palm-pressure tests based on device capabilities.
  - Input simulation is done with `litest_touch_*`, `litest_event(...)`, plus timeout helpers (`litest_timeout_tap`, `litest_timeout_tapndrag`, `litest_timeout_dwt_long`), then verified with `litest_assert_*`.
- **Dependencies**:
  - libinput public API (`libinput.h`) for event/config verification.
  - litest test framework (`litest.h`, `libinput-util.h`) for device emulation, dispatch, assertions, parametrization.
  - libevdev capability checks (`libevdev_has_event_code`, properties like `INPUT_PROP_SEMI_MT`) to skip/apply device-specific expectations.
- **Integration role**:
  - Acts as a regression safety net for libinput tap state machine behavior and configuration APIs.
  - Encodes cross-feature contracts: tapping vs physical button clicks, tapping vs scroll/swipe, drag-lock vs auto edge drag-lock, palm detection vs tap/drag continuity.
  - Device filters in registration (`LITEST_TOUCHPAD`, `LITEST_CLICKPAD`, `LITEST_SINGLE_TOUCH`, etc.) ensure scenarios run only where meaningful.
- **Risks / fragility points**:
  - Timing-sensitive assertions (`msleep`, timeout helpers) can be flaky if scheduling/dispatch timing changes.
  - Heavy dependence on synthetic event ordering and exact press/release sequencing means internal state-machine refactors may break many tests at once.
  - Capability-gated paths (`BTN_TOOL_TRIPLETAP`, pressure availability, slot count) create fragmented coverage; regressions may hide on unrepresented hardware profiles.
  - Some tests intentionally rely on nuanced behavior (“special behavior may change in the future”), so expected outcomes are policy-coupled.
- **Study notes**:
  - Read by collection first (`tap` -> `tap_drag` -> `tap_palm`) to understand state-machine layering.
  - Track one canonical flow (tap -> pressed/released timing -> drag continuation -> release conditions) before diving into edge variants.
  - Use parameter blocks at file end as the authoritative map of intended device/feature matrix and scenario breadth.

