# Research: sources/input/libinput/test/litest-device-touchpad-palm-threshold-zero.c

Source group: `group-022674-80bb6f188671`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/test/litest-device-tablet-mode-switch.c`
- **Purpose:** Defines a synthetic “unreliable tablet mode switch” device to test switch-capability handling when a quirk marks `SW_TABLET_MODE` unreliable.
- **Important symbols/config:** `events[]` includes `BTN_LEFT/BTN_RIGHT` plus `SW_TABLET_MODE`; `quirk_file` sets `ModelTabletModeSwitchUnreliable=1`; `TEST_DEVICE(LITEST_TABLET_MODE_UNRELIABLE)` with `LITEST_SWITCH`.
- **Dependencies/integration role:** Uses `litest-int.h`/`litest.h` device registration macros; integrates with libinput quirk parsing and capability classification paths.
- **Risks:** Without key buttons, quirked-out switch would produce no seat caps and device add failure (explicitly called out in comment); fragile if quirk semantics change.
- **Study notes:** Good reference for testing “device exists but capability suppressed by quirk” edge cases.

## `sources/input/libinput/test/litest-device-tablet-rel-dial.c`
- **Purpose:** Models a tablet pad that exposes a **relative** dial (`REL_DIAL`) instead of absolute ring-like controls.
- **Important symbols/config:** `LITEST_TABLET_REL_DIAL_PAD`; features `LITEST_TABLET_PAD | LITEST_DIAL`; keys `BTN_0..BTN_3`, `BTN_STYLUS`, plus `EV_REL/REL_DIAL`; minimal touch interface stubs.
- **Dependencies/integration role:** Exercises pad/dial event interpretation in libinput’s tablet-pad pipeline.
- **Risks:** Minimal down/move event tables can hide behavior coupled to richer pad state transitions.
- **Study notes:** Useful contrast against ring/strip devices that use ABS axes + `ABS_MISC`.

## `sources/input/libinput/test/litest-device-thinkpad-extrabuttons.c`
- **Purpose:** Emulates Lenovo ThinkPad extra hotkey/switch node.
- **Important symbols/config:** Large `EV_KEY` matrix (media, brightness, Fn, vendor keys), `SW_RFKILL_ALL`, `SW_TABLET_MODE`; features `LITEST_KEYS | LITEST_SWITCH`.
- **Dependencies/integration role:** Validates keycode forwarding/filtering plus switch exposure for internal integration devices.
- **Risks:** Includes uncommon/unknown keys (`KEY_UNKNOWN`) that may map differently across kernel/libinput versions.
- **Study notes:** Good target for regression tests around “special key device should not become pointer/touch.”

## `sources/input/libinput/test/litest-device-touch-screen.c`
- **Purpose:** Canonical generic multitouch touchscreen fixture with ellipse/pressure/orientation data.
- **Important symbols/config:** `down[]`/`move[]` MT slot/tracking/position/pressure/major/minor/orientation; `absinfo` includes `ABS_MT_ORIENTATION`, touch major/minor, pressure; `INPUT_PROP_DIRECT`; features `LITEST_TOUCH | LITEST_ELLIPSE`.
- **Dependencies/integration role:** Baseline for touchscreen gesture/event-path tests.
- **Risks:** Assumes type-B MT semantics and auto-assignment behavior; tests depending on exact axis fuzz/flat may not generalize.
- **Study notes:** Primary “clean” touchscreen model to compare against fuzz/invalid-range variants.

## `sources/input/libinput/test/litest-device-touchpad-palm-threshold-zero.c`
- **Purpose:** Touchpad fixture dedicated to palm-pressure-threshold corner case (`AttrPalmPressureThreshold=0`).
- **Important symbols/config:** `get_axis_default()` sets pressure defaults to `30`; quirk file sets palm threshold to zero; marked `LITEST_IGNORED` (specific tests only).
- **Dependencies/integration role:** Drives quirk-dependent palm-detection logic, not general touchpad test matrix.
- **Risks:** Easy to misuse because it is intentionally non-representative; mixing with generic touchpad expectations can cause false failures.
- **Study notes:** Read alongside palm-detection tests to see exactly which assertions this fixture supports.

## `sources/input/libinput/test/litest-device-touchscreen-fuzz.c`
- **Purpose:** Touchscreen fixture with non-zero fuzz values on axes.
- **Important symbols/config:** `absinfo` sets fuzz `10`/`12` on X/Y and MT positions; features `LITEST_TOUCH`.
- **Dependencies/integration role:** Exercises noise filtering/hysteresis behavior derived from kernel fuzz metadata.
- **Risks:** Tests can become overfit to specific fuzz magnitudes rather than behavior class.
- **Study notes:** Use for “small movements suppressed/aggregated” scenarios.

## `sources/input/libinput/test/litest-device-touchscreen-invalid-range.c`
- **Purpose:** Touchscreen with offset absolute ranges (not starting at 0), for range-normalization robustness.
- **Important symbols/config:** X range `1000..2500`, Y `2000..4500`; direct-input property; `LITEST_TOUCH`.
- **Dependencies/integration role:** Verifies coordinate transformation/scaling works with unusual min/max.
- **Risks:** Missing pressure axis may differ from real hardware expectations in some paths.
- **Study notes:** Pair with generic touchscreen to isolate range-origin assumptions.

## `sources/input/libinput/test/litest-device-touchscreen-mt-tool.c`
- **Purpose:** Touchscreen that reports `ABS_MT_TOOL_TYPE` to exercise tool-type-aware touch handling.
- **Important symbols/config:** `down[]`/`move[]` include `ABS_MT_TOOL_TYPE`; abs range for tool type `0..2`; `LITEST_TOUCH`.
- **Dependencies/integration role:** Covers MT tool discrimination logic (finger/stylus/etc.) in touch classification.
- **Risks:** Tool type semantics can be kernel-dependent; test assumptions should avoid over-specifying enum mapping.
- **Study notes:** Useful for validating transitions where tool type changes in-place.

## `sources/input/libinput/test/litest-device-trackpoint.c`
- **Purpose:** Minimal pointing-stick (TrackPoint) relative pointer fixture.
- **Important symbols/config:** `REL_X/REL_Y`, L/R/M buttons, input props `POINTER` + `POINTING_STICK`; features include `LITEST_POINTINGSTICK`.
- **Dependencies/integration role:** Validates special handling for pointing sticks vs generic mice.
- **Risks:** No wheel/advanced events; cannot catch mixed-capability regressions.
- **Study notes:** Baseline for acceleration/button behavior specific to pointing-stick class.

## `sources/input/libinput/test/litest-device-uclogic-tablet.c`
- **Purpose:** Emulates a UCLogic pen tablet with atypical proximity-out behavior.
- **Important symbols/config:** Proximity-out sends pressure zero but no explicit tool-off key; feature `LITEST_FORCED_PROXOUT`; default pressure `100`.
- **Dependencies/integration role:** Tests libinput robustness for incomplete tablet protocol implementations.
- **Risks:** Behavior is partly inferred (“who knows” comment), so fixture may encode assumptions rather than strict hardware truth.
- **Study notes:** Good example of test harness compensating for device quirks to stabilize downstream tests.

## `sources/input/libinput/test/litest-device-vmware-virtual-usb-mouse.c`
- **Purpose:** VMware virtual absolute-pointer mouse model with many buttons and wheels.
- **Important symbols/config:** Custom `touch_down/move/up` emit `ABS_X/ABS_Y + SYN`; features `LITEST_ABSOLUTE | LITEST_WHEEL | LITEST_BUTTON | LITEST_NO_DEBOUNCE`.
- **Dependencies/integration role:** Exercises absolute-pointer path that is mouse-like (not touchscreen).
- **Risks:** Single-slot assertions (`slot == 0`) constrain usage; not representative of multitouch virtualization devices.
- **Study notes:** Compare with Xen virtual pointer for similar absolute-pointer virtualization behavior.

## `sources/input/libinput/test/litest-device-wacom-bamboo-16fg-pen.c`
- **Purpose:** Wacom Bamboo pen device with hover, distance, and tool auto-selection.
- **Important symbols/config:** Proximity in/out + motion include `ABS_DISTANCE`, `ABS_PRESSURE`; `get_axis_default` sets pressure/distance defaults; features `LITEST_TABLET | LITEST_DISTANCE | LITEST_HOVER`.
- **Dependencies/integration role:** Standard Wacom pen pipeline coverage.
- **Risks:** Uses `LITEST_BTN_TOOL_AUTO`; behavior depends on framework tool auto-resolution.
- **Study notes:** Good baseline legacy Wacom pen profile.

## `sources/input/libinput/test/litest-device-wacom-bamboo-2fg-finger.c`
- **Purpose:** Finger/touch component of Bamboo 2FG combo device.
- **Important symbols/config:** `LITEST_TOUCHPAD`; MT 2-slot max (`ABS_MT_SLOT 0..1`), pointer property; udev sets both `ID_INPUT_TABLET` and `ID_INPUT_TOUCHPAD`, plus device group.
- **Dependencies/integration role:** Participates in grouped multi-node tablet+touchpad scenarios.
- **Risks:** Dual classification properties can expose ambiguity in seat/capability logic.
- **Study notes:** Device-group pairing with pen/pad nodes is key for integration tests.

## `sources/input/libinput/test/litest-device-wacom-bamboo-2fg-pad.c`
- **Purpose:** Pad/button node for Bamboo 2FG.
- **Important symbols/config:** `LITEST_TABLET_PAD`; button-only capabilities with dummy abs axes.
- **Dependencies/integration role:** Covers tablet pad button handling and grouping behavior.
- **Risks:** `LIBINPUT_DEVICE_GROUP` value here is `"1"` (different from finger/pen string), potentially intentional for specific test behavior; easy source of grouping mismatch confusion.
- **Study notes:** Check consumers expecting consistent group IDs across sibling nodes.

## `sources/input/libinput/test/litest-device-wacom-bamboo-2fg-pen.c`
- **Purpose:** Pen node for Bamboo 2FG grouped device.
- **Important symbols/config:** Hover+distance capable pen; grouped via `LIBINPUT_DEVICE_GROUP=wacom-bamboo-2fg-group`.
- **Dependencies/integration role:** Jointly validates multi-interface Wacom devices (pen/finger/pad separation).
- **Risks:** Group consistency with sibling fixtures is critical for expected integration behavior.
- **Study notes:** Compare IDs/properties across 2FG triplet when debugging grouping regressions.

## `sources/input/libinput/test/litest-device-wacom-calibrated-tablet.c`
- **Purpose:** Pre-calibrated tablet test fixture validating calibration matrix application.
- **Important symbols/config:** `inverter()` flips x/y percentages; udev `LIBINPUT_CALIBRATION_MATRIX="-1 0 1 0 -1 1"`; feature `LITEST_PRECALIBRATED`.
- **Dependencies/integration role:** Ensures libinput calibration transforms compensate intentionally inverted raw data.
- **Risks:** Assumes percentage-space inversion aligns with matrix behavior; subtle breakage if scaling path changes.
- **Study notes:** Strong fixture for end-to-end coordinate transform verification.

## `sources/input/libinput/test/litest-device-wacom-cintiq-12wx-pen.c`
- **Purpose:** Direct-input Cintiq pen with tilt, distance, serial/tool metadata.
- **Important symbols/config:** `ABS_MISC` tool id and `MSC_SERIAL`; features include `LITEST_TOOL_SERIAL`, `LITEST_TILT`, `LITEST_DIRECT`, `LITEST_HOVER`.
- **Dependencies/integration role:** Tests richer Wacom pen event stream and direct-screen behavior.
- **Risks:** Hardcoded serial/tool values may affect tests assuming uniqueness across tools.
- **Study notes:** Template for classic full-feature Wacom pen fixtures.

## `sources/input/libinput/test/litest-device-wacom-cintiq-13hdt-finger.c`
- **Purpose:** Touch node for Cintiq 13HD Touch.
- **Important symbols/config:** MT orientation/major/minor-related abs axes; direct input; grouped `wacom-13hdt-group`.
- **Dependencies/integration role:** Multinode Cintiq integration with pen/pad siblings.
- **Risks:** Orientation range `0..1` is coarse; tests requiring richer orientation dynamics need other fixtures.
- **Study notes:** Pair with sibling pen/pad files for full-device behavior.

## `sources/input/libinput/test/litest-device-wacom-cintiq-13hdt-pad.c`
- **Purpose:** Pad node with ring control for Cintiq 13HDT.
- **Important symbols/config:** Ring start/change/end event templates using `ABS_WHEEL` + `ABS_MISC`; `LITEST_RING`.
- **Dependencies/integration role:** Validates pad ring gesture/state handling.
- **Risks:** Touch down/move are empty; only ring/button paths are represented.
- **Study notes:** Good reference for ring protocol shape used across multiple Wacom pads.

## `sources/input/libinput/test/litest-device-wacom-cintiq-13hdt-pen.c`
- **Purpose:** Pen node for Cintiq 13HDT with serial, tilt, distance.
- **Important symbols/config:** Similar to other Cintiq pens; grouped by `wacom-13hdt-group`; features include direct + hover + tool serial.
- **Dependencies/integration role:** Completes 13HDT multi-node integration coverage.
- **Risks:** Range/value defaults differ across Cintiq models; cross-model assumptions can mislead tests.
- **Study notes:** Compare against 12WX/24HD/Pro16 for model-specific axis ranges.

## `sources/input/libinput/test/litest-device-wacom-cintiq-24hd-pen.c`
- **Purpose:** High-resolution Cintiq 24HD pen fixture.
- **Important symbols/config:** Wide X/Y ranges, tilt range `-64..63`, tool serial/misc; direct+hover+distance+tilt features.
- **Dependencies/integration role:** Stresses scaling/normalization on larger coordinate domains.
- **Risks:** Large ranges can reveal integer scaling precision issues.
- **Study notes:** Useful for cross-device normalization tests.

## `sources/input/libinput/test/litest-device-wacom-cintiq-24hdt-pad.c`
- **Purpose:** Pad node for Cintiq 24HDT with ring and extra keys.
- **Important symbols/config:** Custom teardown calls `litest_generic_device_teardown`; includes `ABS_THROTTLE` in absinfo; ring event sequences.
- **Dependencies/integration role:** Tablet-pad feature coverage in larger Cintiq family.
- **Risks:** Duplicate `/* clang-format off */` markers and extra includes suggest maintenance noise; teardown customization may hide lifecycle issues if reused incorrectly.
- **Study notes:** Check why custom teardown is needed when debugging fixture cleanup interactions.

## `sources/input/libinput/test/litest-device-wacom-cintiq-pro-16-finger.c`
- **Purpose:** Finger touch node for Cintiq Pro 16.
- **Important symbols/config:** 16-slot MT (`ABS_MT_SLOT 0..15`), direct input, grouped `wacom-pro16-group`.
- **Dependencies/integration role:** Modern Wacom display-touch node for group tests.
- **Risks:** No explicit pressure axis; pressure-dependent tests should not use this fixture.
- **Study notes:** Useful for high-slot-count multitouch behaviors.

## `sources/input/libinput/test/litest-device-wacom-cintiq-pro-16-pad.c`
- **Purpose:** Pad/button node for Cintiq Pro 16.
- **Important symbols/config:** `LITEST_TABLET_PAD`; keys include `KEY_BUTTONCONFIG`, `KEY_CONTROLPANEL`, `KEY_ONSCREEN_KEYBOARD`.
- **Dependencies/integration role:** Validates handling of non-standard pad keys and grouping.
- **Risks:** No ring/strip/dial axes, so only button path is covered.
- **Study notes:** Good fixture for keycode mapping in tablet-pad context.

## `sources/input/libinput/test/litest-device-wacom-cintiq-pro-16-pen.c`
- **Purpose:** Rich Pro 16 pen node with high pressure resolution and tilt.
- **Important symbols/config:** Includes `ABS_Z`, `ABS_WHEEL`, `ABS_PRESSURE` up to `8191`, `BTN_STYLUS3`, serial events; full tablet feature set.
- **Dependencies/integration role:** Exercises advanced stylus capability parsing and event handling.
- **Risks:** High-resolution pressure can expose threshold assumptions in tests.
- **Study notes:** Best modern stress fixture for stylus capability breadth.

## `sources/input/libinput/test/litest-device-wacom-ekr.c`
- **Purpose:** Wacom ExpressKey Remote pad fixture with ring.
- **Important symbols/config:** Button-heavy pad, ring start/change/end; `LITEST_TABLET_PAD | LITEST_RING`.
- **Dependencies/integration role:** External accessory pad behavior independent of screen tablet.
- **Risks:** `BTN_3` appears duplicated in `events[]`; likely harmless but can confuse key-count expectations.
- **Study notes:** Good for standalone pad device workflows.

## `sources/input/libinput/test/litest-device-wacom-hid4800-pen.c`
- **Purpose:** Wacom HID-over-I2C-like pen fixture (bus `0x18`) with serial and hover.
- **Important symbols/config:** Proximity/motion include `MSC_SERIAL`; direct property; features `LITEST_TABLET | LITEST_HOVER`.
- **Dependencies/integration role:** Covers HID pen path distinct from USB Wacom IDs.
- **Risks:** No distance/tilt axes; tests assuming those capabilities should use other fixtures.
- **Study notes:** Useful for minimal serial-capable direct pen scenarios.

## `sources/input/libinput/test/litest-device-wacom-intuos3-pad.c`
- **Purpose:** Intuos3 pad fixture with touch strip (not ring).
- **Important symbols/config:** Strip start/change/end on `ABS_RX` + `ABS_MISC`; `LITEST_STRIP`.
- **Dependencies/integration role:** Validates strip control handling in tablet pad subsystem.
- **Risks:** Strip-specific semantics differ from ring/dial; tests should not conflate controls.
- **Study notes:** Primary strip protocol exemplar in this set.

## `sources/input/libinput/test/litest-device-wacom-intuos5-finger.c`
- **Purpose:** Intuos5 touchpad-like finger node.
- **Important symbols/config:** MT touch major/minor defaults set via `get_axis_default()`; features `LITEST_TOUCHPAD`; grouped `wacom-i5-group`.
- **Dependencies/integration role:** Supports tablet+touch integration and touch-size heuristics.
- **Risks:** Explicit default sizes (`200`) may influence gesture/palm paths if reused broadly.
- **Study notes:** Good fixture for touch-size-dependent behavior.

## `sources/input/libinput/test/litest-device-wacom-intuos5-pad.c`
- **Purpose:** Intuos5 pad with ring control.
- **Important symbols/config:** Ring events on `ABS_WHEEL`; grouped `wacom-i5-group`.
- **Dependencies/integration role:** Tablet pad ring behavior in multi-node Intuos5 family.
- **Risks:** Minimal absinfo and empty touch events constrain coverage to ring/button paths.
- **Study notes:** Works as sibling to Intuos5 pen/finger in group-centric tests.

## `sources/input/libinput/test/litest-device-wacom-intuos5-pen.c`
- **Purpose:** Intuos5 pen/tool node with broad tool and button capabilities.
- **Important symbols/config:** Supports pen/rubber/brush/pencil/airbrush/mouse/lens tools, serial, tilt, distance, wheel; `LITEST_TOOL_MOUSE` enabled.
- **Dependencies/integration role:** High-complexity stylus/tool-switch testing in grouped Intuos5 setup.
- **Risks:** Very broad event set can mask which specific capability triggered failures.
- **Study notes:** Use targeted assertions when debugging this fixture to avoid noisy causality.

## `sources/input/libinput/test/litest-device-wacom-isdv4-4200-pen.c`
- **Purpose:** ISDv4 pen where tilt axes exist in absinfo but device does not emit tilt events.
- **Important symbols/config:** `get_axis_default()` aborts if tilt defaults requested; pressure default `4000`.
- **Dependencies/integration role:** Ensures libinput does not assume advertised axes are actively reported.
- **Risks:** Intentional `abort()` makes misuse obvious but can cause hard failures if generic code path changes.
- **Study notes:** Strong guard fixture for “declared capability vs emitted events” mismatch.

## `sources/input/libinput/test/litest-device-wacom-isdv4-524c-pen.c`
- **Purpose:** ISDv4 variant with custom tool-state behavior and private state tracking.
- **Important symbols/config:** `create()` allocates `struct priv`; custom prox/tip hooks manage `BTN_TOOL_PEN` release conditionally; pressure default `4000`.
- **Dependencies/integration role:** Exercises nontrivial tool-transition edge cases in tablet state machine.
- **Risks:** Stateful `d->private` logic increases fixture complexity; lifecycle bugs possible if create/teardown assumptions drift.
- **Study notes:** Key file for understanding litest custom handler override mechanism.

## `sources/input/libinput/test/litest-device-wacom-isdv4-e6-finger.c`
- **Purpose:** Simple ISDv4 finger touchscreen node.
- **Important symbols/config:** Emits `BTN_TOUCH=1` on down/move, 2-slot MT max, direct input; `LITEST_TOUCH`.
- **Dependencies/integration role:** Companion to E6 pen for dual-interface device testing.
- **Risks:** Minimal MT metadata; not suited for shape/orientation tests.
- **Study notes:** Good baseline direct touch node with explicit BTN_TOUCH signaling.

## `sources/input/libinput/test/litest-device-wacom-isdv4-e6-pen.c`
- **Purpose:** ISDv4 E6 pen node with hover and pressure.
- **Important symbols/config:** Prox in/out + motion with pressure defaults; no tilt/distance axes.
- **Dependencies/integration role:** Basic pen behavior validation for ISDv4 family.
- **Risks:** Sparse capability set; feature-dependent tests may pass trivially.
- **Study notes:** Pair with E6 finger node for combined-device behaviors.

## `sources/input/libinput/test/litest-device-wacom-mobilestudio-pro-pad.c`
- **Purpose:** MobileStudio Pro 16 pad with ring and accelerometer property.
- **Important symbols/config:** Abs axes include X/Y/Z plus `ABS_WHEEL`; input prop includes `INPUT_PROP_ACCELEROMETER`; features `LITEST_TABLET_PAD | LITEST_RING`.
- **Dependencies/integration role:** Tests pad handling where tablet node also advertises accelerometer-class property.
- **Risks:** Accelerometer property may affect classification logic unexpectedly.
- **Study notes:** Useful edge fixture for mixed-function tablet-pad descriptors.

## `sources/input/libinput/test/litest-device-waltop-tablet.c`
- **Purpose:** Complex Waltop tablet fixture with massive keyboard/mouse key matrix plus stylus/tilt/wheel.
- **Important symbols/config:** Extensive `events[]` including many keyboard keys, mouse buttons, `REL_HWHEEL/REL_WHEEL`, `MSC_SERIAL`; quirk file sets `AttrSizeHint=200x200`.
- **Dependencies/integration role:** Stress-tests classification and handling of multi-capability “kitchen sink” tablet devices.
- **Risks:** Very broad capability declaration can trigger multiple subsystems; hard to isolate regressions.
- **Study notes:** Valuable for robustness testing against noisy real-world HID descriptors.

## `sources/input/libinput/test/litest-device-wheel-only.c`
- **Purpose:** Minimal wheel-only device model.
- **Important symbols/config:** Only `EV_REL/REL_WHEEL`; `LITEST_WHEEL`; udev sets `ID_INPUT_KEY=1`.
- **Dependencies/integration role:** Tests fallback/edge handling for devices lacking pointer axes/buttons.
- **Risks:** Unrealistic descriptor; behavior may be highly policy-driven.
- **Study notes:** Good for validating classification guards and non-crash behavior.

## `sources/input/libinput/test/litest-device-xen-virtual-pointer.c`
- **Purpose:** Xen virtual pointer fixture (absolute coordinates + mouse buttons/wheel).
- **Important symbols/config:** Custom `touch_down/move/up` emit `ABS_X/ABS_Y`; features `LITEST_ABSOLUTE | LITEST_BUTTON | LITEST_WHEEL`.
- **Dependencies/integration role:** Exercises virtualization absolute-pointer path and integration tagging (`ID_INTEGRATION=internal`).
- **Risks:** Single-slot assumption; no multitouch semantics.
- **Study notes:** Compare against VMware virtual mouse for hypervisor-specific input shapes.

## `sources/input/libinput/test/litest-device-yubikey.c`
- **Purpose:** Keyboard-like security token fixture (Yubikey II).
- **Important symbols/config:** Large keyboard key map + LED capabilities (`EV_LED`); feature `LITEST_KEYS`.
- **Dependencies/integration role:** Ensures non-pointer keyboard/security-token devices are handled/classified safely.
- **Risks:** Broad keymap can overlap generic keyboard fixtures; LED handling path may differ by backend.
- **Study notes:** Useful when testing “ignore for pointer/touch” but still valid input device behavior.

## `sources/input/libinput/test/litest-int.h`
- **Purpose:** Internal litest framework contract defining test-device registration structures and interface callbacks.
- **Important symbols/config:** `LITEST_AUTO_ASSIGN`, `LITEST_BTN_TOOL_AUTO`; core structs `litest_test_device`, `litest_device_interface`, `litest_context`, `test`, `suite`; runner entrypoints and helpers.
- **Dependencies/integration role:** Central glue between static device fixture definitions and runtime event synthesis/runner orchestration.
- **Risks:** Interface is broad and callback-heavy; subtle ABI/semantic changes can break many fixtures silently.
- **Study notes:** Must-read header for understanding how `TEST_DEVICE` fixtures are interpreted.

## `sources/input/libinput/test/litest-main.c`
- **Purpose:** Main executable for litest: argument parsing, suite/device registration, privilege checks, and runner invocation.
- **Important symbols/config:** Linker-section discovery (`__start/__stop_*_section`) for test devices and collections; auto job selection via `MESON_TESTTHREADS`, debugger/valgrind awareness; root + uinput checks.
- **Dependencies/integration role:** Bridges test declarations to `litest_runner`; handles list mode and normal execution mode.
- **Risks:** Requires root/uinput unless deviceless mode; section-based registration can fail silently if linker config breaks.
- **Study notes:** Key to understanding startup flow and why “no tests” or permission skips occur.

## `sources/input/libinput/test/litest-runner.c`
- **Purpose:** Custom test runner implementation with parallel forking, timeout control, log capture, and YAML-like reporting.
- **Important symbols/config:** `litest_runner`, `litest_runner_test`; forked execution with per-test pipes, epoll/pidfd/timerfd monitoring, SIGINT termination handling, valgrind log collection, nofork `setjmp/longjmp` abort path.
- **Dependencies/integration role:** Executes all test descriptions produced by litest suite setup; central for reliability and diagnostics.
- **Risks:** Complex process/fd lifecycle; race/busy-wait (`epoll_wait` loop with FIXME) and signal-path edge cases are primary maintenance risk.
- **Study notes:** Most critical runtime component after fixtures; review carefully for flake, timeout, and log-loss bugs.

## `sources/input/libinput/test/litest-runner.h`
- **Purpose:** Public API/ABI for the custom runner and parameterized test metadata.
- **Important symbols/config:** `enum litest_runner_result` (75..80), `LITEST_RUNNER_DEFAULT_TIMEOUT`, parameter accessor helpers (`litest_test_param_get_*`), `litest_runner_test_description`.
- **Dependencies/integration role:** Contract consumed by test registration and runner implementation.
- **Risks:** Exit-code mapping is nonstandard; external tooling must respect litest-specific result codes.
- **Study notes:** Header clarifies how params/range/signal-expectation are passed to each test invocation.

## `sources/input/libinput/test/litest-selftest.c`
- **Purpose:** Self-tests for assertion macros, alloc guards, and parameter permutation utilities.
- **Important symbols/config:** Uses `check` framework directly (`START_TEST`/`END_TEST`); many tests intentionally assert/abort; skips under valgrind (`77`).
- **Dependencies/integration role:** Validates litest assertion/reporting primitives independent of device fixtures.
- **Risks:** Maintains legacy dual-runner style (“messy until switched” comment); divergence from custom runner behavior is possible.
- **Study notes:** Useful when modifying assertion macros or parameter system; confirms expected fail-fast semantics.

