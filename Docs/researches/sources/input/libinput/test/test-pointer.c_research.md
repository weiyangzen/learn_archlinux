# Research: sources/input/libinput/test/test-pointer.c

Source group: `group-022677-7515ca208012`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libinput/test/test-pointer.c`

- **Purpose**: Comprehensive behavioral test suite for pointer-class devices in libinput: relative/absolute motion, buttons, wheel/hi-res wheel, natural scrolling, rotation effects, left-handed remap, accel profiles/custom accel config, middle-button emulation, button-scroll lock state machine, and debounce/spurious-click filtering.
- **Important symbols/configuration**:
  - Helpers: `test_relative_event`, `test_absolute_event`, `test_unaccel_event`, `test_wheel_event`, `test_hi_res_wheel_event`, `test_high_and_low_wheel_events_value`, `disable_button_scrolling`, `litest_enable_scroll_button_lock`.
  - Uses udev properties to derive expectations: `MOUSE_DPI`, `MOUSE_WHEEL_CLICK_COUNT(_HORIZONTAL)`, `MOUSE_WHEEL_CLICK_ANGLE(_HORIZONTAL)`.
  - Heavy use of configurable libinput APIs: scroll method/button/button-lock, natural scroll, rotation, left-handed, accel speed/profile/custom points, middle emulation.
  - `TEST_COLLECTION(pointer)` wires large parameter matrices (`direction`, wheel axis, rotation angle, debounce button sets, etc.) and device filters (`LITEST_*` include/exclude masks).
- **Dependencies**:
  - libinput event/config APIs, libevdev event capabilities/grab, udev-backed device metadata, litest harness utilities/macros, math (`atan2`, `hypot`, `sqrt`).
- **Integration role**:
  - Regression net for core pointer pipeline and multiple interacting state machines (button scrolling, middle emulation, lock/grace timing, debounce).
  - Confirms that runtime config changes and device quirks/property interpretation alter emitted events as intended.
- **Risks / fragile areas**:
  - Timing-sensitive tests (`msleep`, timeout helpers, valgrind gating) can be flaky under slow CI.
  - Assertions sometimes encode internal thresholds/heuristics (e.g., hi-res delta inhibition behavior), so algorithm retuning may require broad test updates.
  - Behavior depends on synthetic device capability matrices and udev properties; mismatches in fixtures can cause hard-to-diagnose failures.
  - File is very large and multi-domain; change impact analysis is non-local.
- **Study notes**:
  - Read by feature clusters: motion → wheel → button-scroll lock → accel → middle emu → debounce.
  - `test_high_and_low_wheel_events_value` is central for wheel semantics; many tests funnel through it.
  - `TEST_COLLECTION(pointer)` is the fastest map from feature to device class/parameter coverage.

## FILE: `sources/input/libinput/test/test-quirks.c`

- **Purpose**: Parser/semantics validation for libinput quirks subsystem, including config file syntax rules, match keys, attribute value parsing, model flags, override precedence, and API robustness.
- **Important symbols/configuration**:
  - Temp test data infra: `data_dir_new`, `data_dir_destroy` creates ephemeral `.quirks` files.
  - Parser entrypoint under test: `quirks_init_subsystem(...)` expected to succeed/fail per input.
  - Generic attribute test harness: `test_attr_parse(...)` plus typed getter checks (`quirks_get_dimensions/range/uint32/double/string/bool`).
  - Match-key coverage: bus/vendor/product/version/name/uniq/udev type/DMI and invalid forms.
  - Model behavior checks: `QUIRK_MODEL_*` bools, explicit `0/1`, section override order.
- **Dependencies**:
  - quirks library (`quirks.h`) internals exposed via public test helpers, litest assertion framework, libinput device→udev bridge for fetching effective quirks.
- **Integration role**:
  - Guards correctness/safety of device-quirk ingestion, which affects runtime behavior across pointer/touchpad/switch stacks.
  - Acts as contract tests for accepted quirks file grammar and value domains.
- **Risks / fragile areas**:
  - Some tests intentionally document known parser leniency (duplicate attrs accepted), which may mask desired strictness.
  - One test (`quirks_parse_error_model_not_one`) lacks an explicit assert, so pass/fail intent is weaker there.
  - Parser edge cases are string-heavy; subtle whitespace/comment handling regressions are easy to introduce.
- **Study notes**:
  - Treat this file as specification-by-example for quirks file format.
  - `test_attr_parse` is the key reusable pattern for adding new attribute type tests.
  - `TEST_COLLECTION(quirks)` clearly separates deviceless parser tests from device-backed effective-quirk checks.

## FILE: `sources/input/libinput/test/test-switch.c`

- **Purpose**: Validates switch-device behavior (lid/tablet-mode/keypad-slide), including capability reporting, toggle event emission, init-state handling, suspend/resume state sync, and downstream disabling/enabling of touchpad/keyboard/trackpoint.
- **Important symbols/configuration**:
  - Capability helpers: `switch_has_lid`, `switch_has_tablet_mode`, reliability gates (`tablet_mode_switch_is_reliable`, `lid_switch_is_reliable` via quirks).
  - Cross-device interaction tests: switch effects on paired touchpad (`switch_init_paired_touchpad`), keyboard, trackpoint.
  - Special paths: lid-open-on-key behavior and kernel state propagation checks via direct `libevdev` reads (`lid_update_hw_on_key*`).
  - Collection parameterization over `LIBINPUT_SWITCH_*` values in `TEST_COLLECTION(switch)`.
- **Dependencies**:
  - libinput switch APIs/events, libevdev capability/state access, litest synthetic devices and timing helpers, quirks lookups for reliability policy.
- **Integration role**:
  - Ensures switch state machines correctly gate other input classes and survive lifecycle transitions (device add/remove, suspend/resume, pre-existing ON state).
  - Verifies coherence between libinput logical events and kernel-level switch state updates in key-triggered lid-open scenarios.
- **Risks / fragile areas**:
  - Multi-device orchestration and timing (`dispatch`, grab/ungrab, suspend/resume) can produce intermittent failures if event ordering changes.
  - Behavior depends on reliability quirks; incorrect quirk classification can invert expected init-state semantics.
  - Tests intentionally mix stateful interactions (e.g., key held during tablet-mode transition), so hidden coupling across helpers is possible.
- **Study notes**:
  - Read in layers: capability/reporting → toggle semantics → init/reliability → disable/enable downstream devices → suspend/resume edge cases.
  - `lid_update_hw_on_key*` tests are especially important for validating that “logical lid open” also updates kernel switch state, not just libinput event stream.

