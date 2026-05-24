# Research: sources/desktop/qtbase/tests/auto/corelib/platform/android_appless/tst_android_appless.cpp

Source group: `group-015320-b7198ffa8290`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/android_appless/CMakeLists.txt`

**Purpose**
- Defines and registers the `tst_android_appless` Qt autotest target for the Android-appless platform test case.

**Important symbols/configuration**
- Conditional standalone bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets up a local CMake project and pulls `Qt6BuildInternals` with `STANDALONE_TEST`.
- `qt_internal_add_test(tst_android_appless ...)` declares the test target.
- Test source: `tst_android_appless.cpp`.
- Linked module: `Qt::Gui` (needed for `QGuiApplication`, `QWindow`).

**Dependencies**
- CMake >= 3.16 (in standalone mode).
- Qt internal build macros (`qt_internal_add_test`) and Qt Build Internals package for standalone execution.
- Runtime dependency on Qt GUI stack.

**Integration role**
- Hooks this test into QtBase’s auto-test infrastructure; supports both in-tree Qt builds and standalone test builds.

**Risks**
- Uses internal Qt test/build macros; external consumers cannot reuse this directly without Qt internals.
- If GUI/platform plugins are missing in test environment, runtime failures are likely.

**Study notes**
- This file is purely build wiring; behavior and assertions are entirely in `tst_android_appless.cpp`.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/platform/android_appless/tst_android_appless.cpp`

**Purpose**
- Verifies that an “appless” Qt test can repeatedly create and run `QGuiApplication` instances across data-driven test rows, specifically exercising GUI app lifecycle on Android-related platform path.

**Important symbols/configuration**
- Test class: `tst_AndroidAppless : QObject`.
- Slots:
  - `app_data()` defines table-driven input (`displayName` with two rows).
  - `app()` performs the runtime scenario for each row.
- Macro `CREATE_DUMMY_ARGC_ARGV()` creates minimal CLI args for `QGuiApplication` construction.
- `QGuiApplication app(argc, argv);` then `setApplicationDisplayName(displayName)`.
- `QWindow window; window.show();` creates visible GUI surface.
- `QTimer::singleShot(1000, &app, QGuiApplication::quit);` ensures event loop exits after 1s.
- `QTEST_APPLESS_MAIN(tst_AndroidAppless)` supplies a main suitable for appless Qt tests.
- Includes generated MOC file for Qt meta-object support.

**Dependencies**
- Qt Test (`QTest`), Qt Core (`QTimer`), Qt GUI (`QGuiApplication`, `QWindow`).
- Event loop and a functional GUI backend/plugin at runtime.

**Integration role**
- Acts as an automated lifecycle/regression test in QtBase corelib/platform suite.
- Data-driven rerun (`one`, `two`) is key: each row creates a fresh `QGuiApplication`, testing repeatability in one test binary execution.

**Risks**
- Time-based exit (`1000ms`) can be flaky on slow/loaded CI systems.
- `window.show()` is called twice (redundant; likely harmless).
- No explicit assertions; failures are mostly crash/hang based, so diagnostics may be limited when behavior regresses subtly.

**Study notes**
- The core invariant appears implicit: constructing/executing/shutting down GUI app twice should not crash or deadlock.
- `Qt::StringLiterals` namespace is present but not actively used in this file.

