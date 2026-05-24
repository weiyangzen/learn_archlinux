# Research: sources/input/libinput/test/test-touchpad-buttons.c

Source group: `group-022679-311a194727f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/test/test-totem.c`

- **Purpose**: Validates libinput handling for a “totem” tablet tool type (Dell Canvas-style puck): tool classification, axes, proximity/tip lifecycle, button behavior, suspend/init edge cases, and touch-vs-totem arbitration.
- **Important symbols/configuration**:
  - Test cases: `totem_type`, `totem_axes`, `totem_proximity_*`, `totem_motion`, `totem_rotation`, `totem_size`, `totem_button*`, `totem_arbitration_*`.
  - Device/types: `LITEST_TOTEM`, `LITEST_DELL_CANVAS_TOTEM`, `LITEST_DELL_CANVAS_TOTEM_TOUCH`.
  - Expected capabilities/events: `LIBINPUT_TABLET_TOOL_TYPE_TOTEM`, rotation/size/button support (`BTN_0`), `PROXIMITY_IN/OUT`, `TIP_DOWN/UP`, `TABLET_TOOL_AXIS/BUTTON`.
  - Registration in `TEST_COLLECTION(totem)` with `litest_add*`.
- **Dependencies**:
  - libinput tablet APIs and event types.
  - litest helpers (`litest_tablet_proximity_in`, `litest_tablet_motion`, queue/assert helpers).
  - libevdev/uinput for device node/context recreation and absolute axis metadata.
- **Integration role**:
  - Guards regressions in libinput’s tablet-tool pipeline and compositor-facing event ordering/state transitions.
  - Confirms arbitration rules between totem and touch streams (cancel/suppress semantics).
- **Risks**:
  - Hardcoded value check (`size_major/minor == 71.8`) is brittle if device modeling/calibration changes.
  - Ordering-sensitive assertions assume deterministic event sequence; backend timing differences may cause flakiness.
  - Arbitration tests are geometry-threshold dependent; behavior can shift if heuristics evolve.
- **Study notes**:
  - Strong edge-case coverage for “device already active at init/suspend/delete”.
  - Good model for writing state-machine tests: explicit drain/dispatch/get/assert cadence.

## `sources/input/libinput/test/test-touch.c`

- **Purpose**: Broad validation of touch input semantics across single/multi-touch, protocol-A paths, calibration transforms, seat-slot mapping, fuzz filtering, invalid ranges, touch-count APIs, palm detection, and unplug cancellation behavior.
- **Important symbols/configuration**:
  - Core tests: frame/down/up/motion (`touch_frame_events`, `touch_downup_no_motion`, protocol-A variants).
  - Calibration suite: `touch_calibration_scale/rotation/translation`, `touch_calibration_config`, calibrated-matrix-from-path/udev tests.
  - Special devices/features: fake MT (`LITEST_FAKE_MT`), fuzz screen, invalid-range touchscreen, mtdev-guarded tests (`#ifdef HAVE_MTDEV`).
  - Palm detection path keyed on `ABS_MT_TOOL_TYPE` with `MT_TOOL_PALM`.
  - `TEST_COLLECTION(touch)` uses device filters and parameterization (`axis` param for initial-state test).
- **Dependencies**:
  - libinput touch and config APIs (calibration, left-handed availability, touch count).
  - libevdev and udev (axis properties, fuzz props, udev-backed calibrated device lookup).
  - litest synthetic event machinery and assertion macros.
- **Integration role**:
  - Verifies libinput normalization layer from raw ABS/event streams to stable touch API behavior.
  - Protects config-facing behavior expected by higher layers (matrix setting/getting, event timestamps, seat-wide slot uniqueness).
- **Risks**:
  - `touch_assert_seat_slot()` appears to contain a self-check bug (`slot` overwritten then compared to itself), reducing slot assertion strength.
  - Several tests depend on rounding tolerances and specific axis/resolution assumptions.
  - Protocol-A/mtdev coverage is compile-time conditional, so some regressions can escape builds without `HAVE_MTDEV`.
- **Study notes**:
  - Good reference for transform-matrix semantics (scale/rotate/translate via 3x2 affine form).
  - Good examples of robustness tests: out-of-range coordinates and fuzz suppression.

## `sources/input/libinput/test/test-touchpad-buttons.c`

- **Purpose**: Validates touchpad/clickpad button interpretation and configuration: physical button events, clickfinger mapping, software button areas (bottom/top), method switching, tap/click interaction, drag/pin behavior, and middle-emulation interactions.
- **Important symbols/configuration**:
  - Click method config APIs: `libinput_device_config_click_get/set_method`, clickfinger map LRM/LMR.
  - Behavioral suites:
    - Clickfinger finger-count mapping (`1fg`/`2fg`/`3fg`/`4fg`, including BTN_TOOL fallbacks).
    - Method-switch correctness (`clickfinger <-> buttonareas`) including “while button down”.
    - Softbutton zones (`left/middle/right`, top-buttonpad variants, timeout behavior).
    - Middle emulation (`enable/disable/config delayed`).
  - Device-targeted cases: Apple clickpads, Synaptics quirk devices, topbuttonpads, phantom-click model, TrackPoint-combo scenario.
  - Extensive registration via `TEST_COLLECTION(touchpad_buttons)` and parameterized `map`/`fingers`.
- **Dependencies**:
  - libinput click/middle-emulation/send-events config APIs.
  - litest touch/button generators, timeout helpers, and per-device fixtures.
  - libevdev for capability checks (e.g., `BTN_TOOL_TRIPLETAP`, `BTN_TOOL_QUADTAP`).
- **Integration role**:
  - Ensures compositor-visible pointer button behavior matches libinput policy under varied hardware capabilities/quirks.
  - Covers dynamic runtime config transitions that are common in desktop settings daemons.
- **Risks**:
  - Many tests are heuristic/threshold dependent (thumb area, distance, timeouts), so they can be fragile when tuning algorithms.
  - Heavy device/quirk specialization may leave gaps for unmodeled hardware combinations.
  - “While-down” config-switch tests are sensitive to event ordering and may hide race-like regressions if backend behavior differs.
- **Study notes**:
  - Strong source for understanding legacy softbutton area behavior vs clickfinger policy.
  - Useful map of how libinput reconciles slot-based fingers with BTN_TOOL-reported finger counts.

