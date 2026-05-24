# Research: sources/desktop/plasma-workspace/applets/keyboardindicator/plugin/autotests/keystatetest.cpp

Source group: `group-012445-e3fcf834d3dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/keyboardindicator/plugin/autotests/CMakeLists.txt`

**Purpose**  
Defines autotest targets for keyboard indicator plugin: a Qt unit-style test (`keystatetest.cpp`) and a Linux-only UI automation test (`lockedtest.py`).

**Important symbols/configuration**  
- `ecm_add_test(keystatetest.cpp LINK_LIBRARIES Qt::Test Qt::Qml Qt::Quick)` builds/runs Qt test binary.
- Linux gate: `if(NOT CMAKE_SYSTEM_NAME MATCHES "Linux") return()`.
- Custom CTest entry `lockedtest` runs `selenium-webdriver-at-spi-run lockedtest.py`.
- `execute_process(COMMAND gcc -print-file-name=libasan.so ...)` captures ASan runtime path.
- `set_tests_properties(... ENVIRONMENT "...")` sets:
  - `LD_PRELOAD=${LIBASAN_PATH}`
  - `TEST_WITH_KWIN_WAYLAND=0`
  - `QML_EXEC=.../qml`

**Dependencies**  
- CMake/ECM test macros.
- Qt Test/Qml/Quick targets.
- `gcc` for libasan path.
- External runner `selenium-webdriver-at-spi-run`.

**Integration role**  
Bridges C++/QML unit test and Appium/AT-SPI system-level test into CTest pipeline, with runtime env prep for QML launcher and sanitizer behavior.

**Risks**  
- Hard Linux-only logic can hide portability regressions.
- `LD_PRELOAD` with ASan may fail if `libasan.so` not discoverable from `gcc`.
- Depends on external tooling availability at test time.

**Study notes**  
This file is the orchestration layer; behavior correctness is mostly in C++/QML/Python tests, but CI reliability hinges on this env setup.

---

### `sources/desktop/plasma-workspace/applets/keyboardindicator/plugin/autotests/keystatetest.cpp`

**Purpose**  
Validates `KI.KeyState` behavior for lock/latch state transitions and non-modifier handling in a Qt Quick test harness.

**Important symbols/configuration**  
- Test class `KeyStateTest` with slots:
  - `initTestCase()`
  - `testLock()`
  - `testLatch()`
  - `testUnknownKey()`
- `QQuickView` loads `keystatetest.qml`; obtains exposed `keyState` object from root property.
- Uses `QSignalSpy` on `lockedChanged()`/`latchedChanged()`.
- Uses `QProcess` + `xdotool key Caps_Lock/Num_Lock` to trigger real key state changes.
- Uses `QMetaObject::invokeMethod` on `lock(bool)` and `latch(bool)` API.
- `QTEST_MAIN(KeyStateTest)` entrypoint.

**Dependencies**  
- Qt Test, QML/Quick runtime, signal/slot reflection.
- `xdotool` binary and active GUI session/window focus.

**Integration role**  
Acts as a direct plugin contract test for the QML-facing `KeyState` object: verifies observable properties/signals and imperative methods align with physical key toggles.

**Risks**  
- Flaky if window focus/input routing is unstable.
- No explicit checks for `xdotool` exit codes beyond process finish.
- Global keyboard state side effects (Caps/Num lock) can leak if test aborts mid-run.
- Timing sensitivity around signal arrival.

**Study notes**  
Good coverage of lock/unlock and latch API; `testUnknownKey()` is important for regression prevention (ensures non-modifier key clears lock semantics).

---

### `sources/desktop/plasma-workspace/applets/keyboardindicator/plugin/autotests/keystatetest.qml`

**Purpose**  
Minimal QML fixture to host a `KI.KeyState` instance for C++ test access.

**Important symbols/configuration**  
- Imports `org.kde.plasma.private.keyboardindicator as KI`.
- Root `Item` with `property alias keyState: keyState`.
- `KI.KeyState { id: keyState; key: Qt.Key_CapsLock }`.

**Dependencies**  
- QtQuick runtime.
- Keyboard indicator private QML plugin import.

**Integration role**  
Provides stable object graph so `keystatetest.cpp` can query/set properties and invoke methods on a real QML instance.

**Risks**  
- Private import namespace can change across plugin refactors.
- Very thin fixture; doesn’t model embedding in larger UI trees.

**Study notes**  
Intentional minimalism keeps unit test focused on `KeyState`, not UI composition.

---

### `sources/desktop/plasma-workspace/applets/keyboardindicator/plugin/autotests/lockedtest.py`

**Purpose**  
End-to-end automation test verifying visible label text follows Caps Lock state changes through Appium/AT-SPI.

**Important symbols/configuration**  
- `LockedTest(unittest.TestCase)` with class-level Appium driver lifecycle.
- `setUpClass()`:
  - `app` capability runs `"$QML_EXEC lockedtest.qml"`.
  - connects to Appium server `http://127.0.0.1:4723`.
- `test_caps_lock()`:
  - Asserts initial `unlocked`.
  - Toggles Caps Lock via `xdotool`.
  - Asserts `locked`, toggles back, asserts `unlocked`.
- `tearDownClass()` quits driver.

**Dependencies**  
- Python `appium` client.
- Running Appium server.
- `xdotool`.
- `QML_EXEC` env (provided by CTest properties).

**Integration role**  
System-level black-box validation of rendered accessibility/name surface and runtime lock state propagation.

**Risks**  
- `options.set_capability("timeouts", ...)` is set after driver creation, so it likely has no effect.
- No explicit wait strategy besides implicit lookup behavior; can be flaky under load.
- Requires local Appium service and compatible AT-SPI runner stack.

**Study notes**  
Complements C++ test by checking user-visible output instead of only object property transitions.

---

### `sources/desktop/plasma-workspace/applets/keyboardindicator/plugin/autotests/lockedtest.qml`

**Purpose**  
UI-under-test for Appium flow: displays textual lock status derived from `KI.KeyState`.

**Important symbols/configuration**  
- `QQC.Label` text binding: `capsLockState.locked ? "locked" : "unlocked"`.
- Embedded `KI.KeyState` with `key: Qt.Key_CapsLock`.
- `textFormat: Text.PlainText` to keep predictable literal matching.

**Dependencies**  
- QtQuick, QtQuick.Controls, KDE keyboard indicator plugin.

**Integration role**  
Serves as deterministic probe surface for automation (`AppiumBy.NAME` text lookup).

**Risks**  
- Relies on exact English strings (`locked`/`unlocked`) in tests.
- If label naming/accessibility mapping changes, Appium locator may break.

**Study notes**  
Purpose-built test UI is intentionally simple and stable, making failures easier to attribute to key-state logic rather than broader UI complexity.

