# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qguiapplication/tst_qguiapplication.cpp

Source group: `group-016196-3f344397e3a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguiapplication/BLACKLIST`
- **Purpose:** Declares platform-specific expected failures/skips for this test suite.
- **Configuration:**  
  - `[quitOnLastWindowClosedWithEventLoopLocker]` is blacklisted on `b2qt`.  
  - `[changeFocusWindow]` is blacklisted on `wayland`.
- **Integration role:** Test infrastructure reads this to avoid treating known platform-behavior mismatches as regressions.
- **Risks:** Blacklists can hide real regressions if not revisited; especially relevant when platform behavior changes.
- **Study notes:** Map each blacklist entry back to the matching test slot in `tst_qguiapplication.cpp` when triaging CI failures.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguiapplication/CMakeLists.txt`
- **Purpose:** Build script for `tst_qguiapplication` and helper binaries/plugins.
- **Important symbols/configuration:**  
  - `target_version` is `1.2.3.4` on Windows, `1.2.3` elsewhere.  
  - Main test target: `qt_internal_add_test(tst_qguiapplication ...)` with shared `qcoreapplication` test sources and `QT_QGUIAPPLICATIONTEST=1`.  
  - Test data includes icon resources via `TESTDATA` + `BUILTIN_TESTDATA`.  
  - Platform properties: Android version name; Apple bundle plist.
  - Additional targets: `tst_static_qguiapplication`, `apphelper_gui` (renamed output `apphelper`), optional module plugin `apphelper_gui_plugin` under `QT_FEATURE_library`.
- **Dependencies:** `Qt::CorePrivate`, `Qt::GuiPrivate` for main test; `Qt::Gui` for helper/plugin/static test.
- **Integration role:** Reuses corelib test helpers and wires plugin/helper build order (`add_dependencies`) so runtime scenarios are available during tests.
- **Risks:**  
  - Cross-platform behavior depends on target metadata/version handling.  
  - The line `PROPERTY PROPERTY MACOSX_BUNDLE TRUE` looks suspicious and may be a typo-like redundancy worth checking.
- **Study notes:** If tests fail around plugin/helper execution, inspect dependency graph and whether `QT_FEATURE_library` was enabled in that build.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguiapplication/Info.plist`
- **Purpose:** Minimal macOS bundle metadata for the test app.
- **Important configuration:** `CFBundleVersion` is hardcoded to `1.2.3`.
- **Integration role:** Applied via CMake on Apple builds to control bundle info used by app metadata-related tests.
- **Risks:** Version here can diverge from Windows target version (`1.2.3.4`) and from any future CMake version changes.
- **Study notes:** Keep this aligned with test expectations around application versioning on macOS.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguiapplication/testplugin.json`
- **Purpose:** Plugin metadata for the in-test generic plugin factory.
- **Important configuration:** `"Keys": ["testplugin"]` is the lookup key used by `-plugin testplugin`.
- **Integration role:** Consumed by `Q_PLUGIN_METADATA(... FILE "testplugin.json")` in the test plugin class.
- **Risks:** Key mismatch breaks plugin creation path and invalidates `genericPluginsAndWindowSystemEvents` expectations.
- **Study notes:** When debugging plugin-loading tests, verify this key, static plugin registration path, and CLI args.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguiapplication/tst_qguiapplication.cpp`
- **Purpose:** Comprehensive auto-test suite for `QGuiApplication` behavior: lifecycle, window/focus/modality semantics, static API safety, plugin event handling, style hints, and GL share context behavior.
- **Important symbols/configuration:**  
  - Test class: `tst_QGuiApplication : tst_QCoreApplication` with many `private slots`.  
  - Helper classes: `DummyWindow`, `ShowCloseShowWindow`, `FocusChangeWindow`, `BlockableWindow`, `QuitSpy`, `TestPlugin`, `TestPluginFactory`, `TestEventReceiver`.  
  - Platform guards and skips: `Q_OS_QNX` OpenGL/exposure handling, Wayland skip for `topLevelAt`, capability checks (`WindowActivation`, `WindowMasks`), eglfs env setup in `initTestCase`.  
  - Uses `QTEST_APPLESS_MAIN(tst_QGuiApplication)`.
- **Dependencies:**  
  - Qt test and GUI stack: `QTest`, `QSignalSpy`, `QGuiApplication`, `QWindow`, `QScreen`, `QStyleHints`, etc.  
  - Private/QPA APIs: `qguiapplication_p.h`, `qplatformintegration.h`, `qwindowsysteminterface.h`, `qopenglcontext_p.h`.  
  - Reused core test base: `"tst_qcoreapplication.h"`.
- **Integration role:**  
  - Validates public API contracts plus some private/platform integration semantics.  
  - Exercises runtime interactions with event loop, timers, posted events, modal blocking, focus transitions, and static plugin registration.
- **Risks:**  
  - Flakiness from timing (`QTimer::singleShot`), window activation/exposure waits, and compositor/platform differences.  
  - Private API usage ties tests to internal Qt behavior; refactors may break tests without public API regressions.  
  - Blacklisted cases indicate known non-portable behavior (`wayland`, `b2qt`).
- **Study notes:**  
  - High-value areas for behavior understanding: `quitOnLastWindowClosedWithEventLoopLocker`, `modalWindow`, `changeFocusWindow`, `genericPluginsAndWindowSystemEvents`.  
  - When triaging failures, first classify by platform capability/skip conditions vs true logic failures.

