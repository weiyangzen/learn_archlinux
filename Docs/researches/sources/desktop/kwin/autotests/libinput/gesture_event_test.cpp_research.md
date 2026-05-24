# Research: sources/desktop/kwin/autotests/libinput/gesture_event_test.cpp

Source group: `group-010911-91211723decd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/autotests/libinput/CMakeLists.txt`
- Purpose: Defines the libinput autotest build graph for KWin, including a shared static test support library plus per-domain test executables.
- Important symbols/configuration: `LibInputTestObjects` (static library of real backend sources + `mock_libinput.cpp`), `-DKWIN_BUILD_TESTING`, `include_directories(${Libinput_INCLUDE_DIRS})`, and five test targets (`testLibinputDevice`, `testLibinputKeyEvent`, `testLibinputPointerEvent`, `testLibinputTouchEvent`, `testLibinputGestureEvent`).
- Dependencies: Qt (`Test`, `Widgets`, `DBus`, `Gui`), `KF6::ConfigCore`, and KWin sources under `src/backends/libinput` and `src/core`.
- Integration role: Central wiring point that ensures tests exercise real KWin libinput wrapper code against a mocked libinput C API surface.
- Risks: Uses global `include_directories`/`add_definitions` (broad scope); could cause accidental coupling if more targets are added nearby.
- Study notes: `target_include_directories(LibInputTestObjects PUBLIC ${CMAKE_SOURCE_DIR}/src)` is what allows tests to include backend headers directly.

## FILE: `sources/desktop/kwin/autotests/libinput/device_test.cpp`
- Purpose: Large behavioral contract suite for `KWin::LibInput::Device` covering capability detection, runtime setters/getters, D-Bus property export, and config load/store roundtrips.
- Important symbols/configuration: `TestLibinputDevice` with many `*_data` tables; helper `dbusProperty<T>()` querying `org.kde.KWin.InputDevice`; heavy use of `QSignalSpy`; config path via `KSharedConfig::openConfig(..., KConfig::SimpleConfig)` and `KConfigGroup`.
- Dependencies: `backends/libinput/device.h`, `mock_libinput.h`, Qt DBus/Test, `KSharedConfig`, Linux input key/button constants.
- Integration role: Validates that KWin’s device abstraction remains consistent across three interfaces: direct C++ API, QObject properties, and D-Bus-facing properties; also validates persistence behavior for input settings.
- Risks: Very broad file, easy to miss regressions when changing `Device`; several tests assert hardcoded `true` in “enabled by default” checks (`testTapEnabledByDefault`, `testTapAndDragEnabledByDefault`) despite parameterized input, which may hide behavior changes or encode legacy assumptions.
- Study notes: Treat this as the canonical matrix for supported options (tap, drag, DWT, natural scroll, send-events modes, scroll methods, pointer accel profiles, calibration/orientation math).

## FILE: `sources/desktop/kwin/autotests/libinput/gesture_event_test.cpp`
- Purpose: Verifies `Event::create()` dispatch and gesture event wrappers (`GestureEvent`, `SwipeGestureEvent`, `PinchGestureEvent`) for begin/update/end semantics.
- Important symbols/configuration: `testType`, `testStart`, `testSwipeUpdate`, `testPinchUpdate`, `testEnd`; checks `fingerCount`, `cancelled`, `delta`, `scale`, `angleDelta`, time.
- Dependencies: `mock_libinput.h`, `backends/libinput/events.h`, `backends/libinput/device.h`, Qt Test, `std::chrono` literals.
- Integration role: Guards gesture translation from libinput event structs into KWin typed event objects.
- Risks: Focused on happy-path typed conversions; does not deeply test invalid/malformed combinations beyond type routing.
- Study notes: Begin/end events intentionally expect zero delta, pinch begin scale `1.0`, pinch end angle delta `0.0`.

## FILE: `sources/desktop/kwin/autotests/libinput/key_event_test.cpp`
- Purpose: Validates keyboard event wrapper creation and key state mapping.
- Important symbols/configuration: `testCreate()` checks `Event::create(nullptr)` and dynamic cast to `KeyEvent`; `testEvent()` validates libinput state -> `KWin::KeyboardKeyState`, key code, and timestamp.
- Dependencies: `mock_libinput.h`, `events.h`, `device.h`, Qt Test, Linux input key codes.
- Integration role: Small but critical correctness check for key press/release translation.
- Risks: Narrow coverage (only two rows), so unusual key-state edge cases are out of scope.
- Study notes: The file asserts base `Event` API consistency first, then specific `KeyEvent` fields.

## FILE: `sources/desktop/kwin/autotests/libinput/mock_libinput.cpp`
- Purpose: Implements a mock libinput/udev C API backed by in-memory structs so KWin backend/tests run without real devices.
- Important symbols/configuration: Mock implementations for device capability queries, all major config setters/getters (tap, dwt, accel, send-events, click/scroll methods, calibration, rotation), event type accessors/casts, and context lifecycle (`libinput_udev_create_context`, `libinput_unref`, etc.).
- Dependencies: `mock_libinput.h`, Qt core types, `config-kwin.h`, Linux input constants.
- Integration role: Compatibility shim between production KWin libinput code and autotests; enables deterministic state mutation and failure injection via `set*ReturnValue` flags in mock structs.
- Risks: Mock behavior can drift from real libinput semantics (e.g., return codes, edge conditions, unsupported modes), creating false confidence if production code depends on subtleties not modeled here.
- Study notes: Many setters explicitly gate on capability bits and `set...ReturnValue`; these are key knobs used by tests to simulate success/failure paths.

## FILE: `sources/desktop/kwin/autotests/libinput/mock_libinput.h`
- Purpose: Defines the mock data model for libinput devices/events/context used by all libinput autotests.
- Important symbols/configuration: `struct libinput_device` (capabilities, defaults, runtime state, failure toggles, matrices, tablet/switch metadata), event structs (`libinput_event_*`), and minimal `libinput` context state (`refCount`, seat assignment).
- Dependencies: `<libinput.h>`, Qt containers/math types, `<chrono>`, `<array>`.
- Integration role: Shared contract between tests and `mock_libinput.cpp`; tests write fields directly to craft scenarios and expected API outputs.
- Risks: Large mutable struct with many booleans/flags can allow inconsistent combinations; tests must carefully set prerequisites to avoid accidental pass/fail.
- Study notes: The `set*ReturnValue` members are central for negative-path testing; default `sysName` is `"event0"` unless overridden.

## FILE: `sources/desktop/kwin/autotests/libinput/pointer_event_test.cpp`
- Purpose: Verifies pointer event wrapper behavior across motion, absolute motion, buttons, and three scroll event types.
- Important symbols/configuration: `testType`, `testButton`, `testScrollWheel`, `testScrollFinger`, `testScrollContinuous`, `testMotion`, `testAbsoluteMotion`; checks axis flags, scalar scroll values, `v120` wheel units, deltas, transformed absolute positions.
- Dependencies: `mock_libinput.h`, `events.h`, `device.h`, Qt Test, Linux input constants.
- Integration role: Ensures pointer-related libinput events are normalized correctly for KWin input processing.
- Risks: Data rows are limited; no explicit stress around invalid axis combinations or extreme coordinate transforms.
- Study notes: Absolute transform expectation (`6.25/12.5`, `6.9/13.8`) validates mock/device-size based normalization.

## FILE: `sources/desktop/kwin/autotests/libinput/touch_event_test.cpp`
- Purpose: Tests touch event creation/type routing and absolute coordinate handling for down/motion.
- Important symbols/configuration: `testType` covers down/up/motion/cancel/frame with `hasId` expectations; `testAbsoluteMotion` validates raw and transformed position plus time.
- Dependencies: `mock_libinput.h`, `events.h`, `device.h`, Qt Test.
- Integration role: Minimal guardrail for touch event extraction from libinput into KWin `TouchEvent`.
- Risks: Does not test multi-touch interaction patterns beyond a single slot id value; cancel/frame semantics only lightly verified.
- Study notes: ID is only asserted for events that should carry a touch slot (`down`, `up`, `motion`).

