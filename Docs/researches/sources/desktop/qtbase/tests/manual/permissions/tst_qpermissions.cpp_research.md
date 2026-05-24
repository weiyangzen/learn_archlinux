# Research: sources/desktop/qtbase/tests/manual/permissions/tst_qpermissions.cpp

Source group: `group-017220-8e905dc8944b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/permissions/.gitignore`
- **Purpose**: Ignores local build artifact `tst_qpermissions` for this manual test directory.
- **Important symbols/config**: Single ignore entry `tst_qpermissions`.
- **Dependencies**: Depends on local build naming; no runtime/code dependency.
- **Integration role**: Keeps repo clean during manual test builds by excluding the produced test binary.
- **Risks**: If binary name changes (or additional platform-specific outputs appear), ignore coverage may become incomplete.
- **Study notes**: Minimal hygiene file; useful signal that this directory is expected to produce a standalone executable during local/manual runs.

### `sources/desktop/qtbase/tests/manual/permissions/CMakeLists.txt`
- **Purpose**: Defines manual permission test targets across platforms, with extra Apple/Android packaging behavior.
- **Important symbols/configuration**:
  - `qt_internal_add_test(tst_manual_qpermissions ...)` main target from `tst_qpermissions.cpp`.
  - Links `Qt::CorePrivate` (and `Qt::Gui` for one Apple variant).
  - Android: `QT_ANDROID_PACKAGE_SOURCE_DIR` points to `android/`.
  - Apple: creates two app bundles:
    - `tst_qpermissions_app` (no usage descriptions).
    - `tst_qpermissions_app_with_usage_descriptions` (`HAVE_USAGE_DESCRIPTION=1`, custom `Info.plist`).
  - Apple plugin loop over `QT_ALL_PLUGINS_FOUND_BY_FIND_PACKAGE_permissions` imports permission plugins into both app targets.
  - Non-Xcode Apple builds: post-build ad-hoc `codesign -f -s - ...`.
- **Dependencies**:
  - Qt internal build macros and `Qt6BuildInternals` for standalone mode.
  - Platform toolchain behavior (`ANDROID`, `APPLE`, generator type).
  - Apple codesign tool availability.
- **Integration role**: Build-system glue enabling the same test logic to exercise different permission packaging/runtime conditions (notably macOS bundle metadata differences).
- **Risks**:
  - Reliance on internal/private Qt build APIs (`qt_internal_add_test`, `Qt::CorePrivate`) can be brittle across Qt internals.
  - Codesign step may fail in constrained environments.
  - Plugin discovery list quality directly affects Apple permission backend coverage.
- **Study notes**: Key file for understanding test matrix; especially compare behavior between “with usage descriptions” vs “without” Apple bundles.

### `sources/desktop/qtbase/tests/manual/permissions/Info.plist`
- **Purpose**: Template Info.plist for macOS bundle variant that includes required privacy usage descriptions.
- **Important symbols/configuration**:
  - Standard bundle keys use CMake-substituted variables (`CFBundleIdentifier`, executable/version keys, deployment target).
  - Explicit permission strings for Bluetooth, Calendars, Camera, Contacts, Health (share/update), Location (multiple modes), Microphone.
- **Dependencies**:
  - Consumed via `MACOSX_BUNDLE_INFO_PLIST` in CMake target.
  - CMake must provide expected `MACOSX_BUNDLE_*` and `CMAKE_OSX_DEPLOYMENT_TARGET` substitutions.
- **Integration role**: Supplies app metadata needed for macOS permission prompts/validation when testing “properly described” bundle behavior.
- **Risks**:
  - Missing keys for any tested permission type could invalidate permission request behavior on macOS.
  - Static test strings may drift from evolving Apple privacy key requirements.
- **Study notes**: This file is central to the controlled A/B test setup on Apple platforms.

### `sources/desktop/qtbase/tests/manual/permissions/tst_qpermissions.cpp`
- **Purpose**: Manual QtTest exercising `checkPermission` and `requestPermission` for multiple permission classes, including main-thread vs non-main-thread behavior.
- **Important symbols/configuration**:
  - Test class: `tst_QPermissions` with slots:
    - `initTestCase_data`
    - `checkPermission`, `checkPermissionInNonMainThread`
    - `requestPermission`, `requestPermissionInNonMainThread`
  - Data table uses `QPermission` wrapping:
    - `QCameraPermission`, `QMicrophonePermission`, `QBluetoothPermission`, `QContactsPermission`, `QCalendarPermission` (+ `WriteOnly` mode), `QLocationPermission`.
  - Custom `Thread` (`QThread`) with `QMutex` + `QWaitCondition` to synchronize completion.
  - Non-main-thread request test expects warning:  
    `"Permissions can only be requested from the GUI (main) thread"`.
  - In `requestPermission`, callback asserts it runs on test object thread and exits app event loop.
  - macOS internal build hook: `qt_mac_ensureResponsible` constructor call.
- **Dependencies**:
  - Qt Test framework (`QTest`), Qt Core permissions API, threading primitives, timer/event loop.
  - `Qt::CorePrivate` linkage implied by build config.
- **Integration role**: Behavioral probe validating API calls across permission types and thread-context constraints; intended as manual/platform-sensitive verification rather than deterministic CI-only automation.
- **Risks**:
  - Manual/interactive permission prompts can make runs environment-dependent.
  - Timing/thread synchronization (`wait(1000)`) can be flaky on slow systems.
  - `Q_ASSERT` in callback enforces debug assertion semantics; behavior differs by build type.
- **Study notes**:
  - Distinguishes allowed non-main-thread `checkPermission` from prohibited non-main-thread `requestPermission`.
  - Uses event-loop-driven permission request path (`QTimer::singleShot` + `qApp->exec`) to emulate real async permission flow.

