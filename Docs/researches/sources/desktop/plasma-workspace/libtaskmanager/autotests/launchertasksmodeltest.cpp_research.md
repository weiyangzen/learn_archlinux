# Research: sources/desktop/plasma-workspace/libtaskmanager/autotests/launchertasksmodeltest.cpp

Source group: `group-012665-f4d89e75b9bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/libtaskmanager/autotests/CMakeLists.txt`

- **Purpose**: Defines the `libtaskmanager` autotest build graph, including a helper executable (`samplewidgetwindow`) and test binaries.
- **Important symbols/configuration**:
  - `samplewidgetwindowExecutablePath` is configured into a generated header from `samplewidgetwindow.h.in`.
  - `ecm_add_tests(...)` registers core tests: `tasktoolstest`, `tasksmodeltest`, `launchertasksmodeltest`.
  - Conditional `if (WITH_X11)` adds `xwindowtasksmodeltest` only when X11 support is enabled.
- **Dependencies**:
  - Qt modules: `Qt::Core`, `Qt::Gui`, `Qt::Test`, `Qt::GuiPrivate`.
  - KDE/Plasma libs: `KF6::Service`, `KF6::ConfigCore`, `KF6::IconThemes`, `KF6::WindowSystem`, `Plasma::Activities`.
  - X11 stack: `XCB::XCB`.
- **Integration role**: Wires common helper process + platform-specific tests into CI; ensures generated constant path is shared with tests.
- **Risks**:
  - Use of `Qt::GuiPrivate` and X11-only paths increases fragility across Qt/KWin/X11 changes.
  - Missing `WITH_X11` means major window-behavior coverage is skipped.
- **Study notes**:
  - `samplewidgetwindow` is central test fixture for runtime window lifecycle/state tests.
  - X11 tests are intentionally separated to avoid Wayland/non-X11 failures.

---

## `sources/desktop/plasma-workspace/libtaskmanager/autotests/common.h`

- **Purpose**: Shared test utility layer for window-model behavior validation (open/close, role updates, window actions, desktop-file mapping).
- **Important symbols/configuration**:
  - `TestUtils::initTestCase()` sets `ksycoca_ms_between_checks = 0` to force immediate KSycoca refresh.
  - `cleanupTestCase()` removes generated `.desktop` file and kills lingering `samplewidgetwindow` processes.
  - Core helpers:
    - `createSingleWindow(...)`
    - `testOpenCloseWindow(...)`
    - `testFullscreen(...)`, `testGeometry(...)`, `testStackingOrder(...)`
    - `createDesktopFile(...)`
    - `testModelDataFromDesktopFile(...)`
    - `testRequest(...)` (request* action API coverage)
- **Dependencies**:
  - Qt: `QRasterWindow`, `QSignalSpy`, `QProcess`, `QStandardPaths`, `QTest`.
  - KDE: `KIconLoader`, `KSycoca`, `KWindowSystem`.
  - Internal: `AbstractWindowTasksModel`, generated `samplewidgetwindow.h`.
  - X11 private API: `qtx11extras_p.h` for roundtrip timestamp synchronization in X11 branches.
- **Integration role**: Reused by backend-specific model tests (notably X11) to enforce consistent behavior assertions and reduce duplicated test logic.
- **Risks**:
  - Heavy async/event timing dependence (`wait`, `QTRY_VERIFY`) can be flaky under slow WMs (explicit openbox comments).
  - `killall -9 samplewidgetwindow` is broad and could affect parallel/shared environments.
  - Behavior assumptions differ by platform (many X11-specific roundtrip guards).
- **Study notes**:
  - Strong emphasis on verifying emitted roles in `dataChanged` payloads, not just final state.
  - Desktop-file tests validate icon and `CanLaunchNewInstance` semantics across `SingleMainWindow` / `X-GNOME-SingleWindow` combinations.

---

## `sources/desktop/plasma-workspace/libtaskmanager/autotests/launchertasksmodeltest.cpp`

- **Purpose**: Unit tests for `LauncherTasksModel` list semantics, URL normalization/validation, and regression for bug 472378.
- **Important symbols/configuration**:
  - `initTestCase()` disables Activities autostart and sets `XDG_DATA_DIRS` to fixture data.
  - Key test slots:
    - `shouldRoundTripLauncherUrlList`
    - `shouldIgnoreInvalidUrls`
    - `shouldAcceptSpaces`
    - `shouldRejectDuplicates`
    - `shouldAddRemoveLauncher`
    - `shouldReturnValidLauncherPositions`
    - `shouldNotCrashRemovingLauncherBug472378`
  - `shouldReturnValidData()` currently placeholder (`FIXME`).
- **Dependencies**:
  - `LauncherTasksModel`, `tasktools.h` (`launcherUrlsMatch`), Qt test framework.
- **Integration role**: Guards launcher pin/unpin behavior correctness and signal emission contract (`launcherListChanged`) used by task manager UI.
- **Risks**:
  - Data-return behavior coverage is incomplete due to unimplemented `shouldReturnValidData`.
  - Environment-driven behavior via `XDG_DATA_DIRS` can still be sensitive if fixtures drift.
- **Study notes**:
  - Bug 472378 test explicitly uses `QUrl::detach()` to catch use-after-free patterns around URL storage/references.

---

## `sources/desktop/plasma-workspace/libtaskmanager/autotests/tasksmodeltest.cpp`

- **Purpose**: Regression-focused tests for `TasksModel` ordering/move behavior and invalid preferred launcher filtering.
- **Important symbols/configuration**:
  - `initTestCase()` sets `QGuiApplication::setQuitOnLastWindowClosed(false)`.
  - `test_moveLauncherBug472524`: verifies manual move with settings:
    - `setSeparateLaunchers(true)`
    - `setGroupMode(GroupApplications)`
    - `setLaunchInPlace(true)`
    - `setSortMode(SortManual)`
  - `test_moveBug444816`: mixed launcher + live windows reorder behavior when `setSeparateLaunchers(false)`.
  - `test_filterOutInvalidPreferredLaunchers`: ensures unresolved `preferred://...` entries are dropped.
- **Dependencies**:
  - `TasksModel`, `AbstractTasksModel` enums, `QQmlApplicationEngine` with fixture `ManyWindows.qml`.
- **Integration role**: Protects user-visible task manager ordering semantics under specific option combinations tied to known bug reports.
- **Risks**:
  - Timing-sensitive row insertion waits (`rowInsertedSpy.wait(1000)`) may flake on slow CI.
  - Assertions rely on exact window titles from QML fixture.
- **Study notes**:
  - Tests model realistic user settings combinations rather than isolated API calls, useful for behavioral debugging.

---

## `sources/desktop/plasma-workspace/libtaskmanager/autotests/tasktoolstest.cpp`

- **Purpose**: Validates `tasktools` helpers for app discovery, default app lookup, launcher URL matching, and metadata-to-launcher resolution.
- **Important symbols/configuration**:
  - `initTestCase()` builds isolated test environment:
    - enables `QStandardPaths` test mode,
    - sets up `applications.menu`,
    - rewrites `XDG_DATA_DIRS`,
    - copies fixture `.desktop` files into test `applications`/`kservices6`,
    - refreshes KSycoca cache and sanity-checks expected services.
  - Data-driven tests: `shouldFindApp_data`, `testWindowUrlFromMetadata_data`.
  - URL matching mode coverage includes `Strict` vs `IgnoreQueryItems`.
- **Dependencies**:
  - KDE config/service stack (`KConfigGroup`, `KSharedConfig`, `KSycoca`, `KService`), `tasktools.h`.
- **Integration role**: Verifies foundational mapping utilities used by task/launcher models to derive IDs, names, URLs from desktop metadata.
- **Risks**:
  - Several `FIXME/TODO` gaps: icon validation and broader default app type coverage.
  - Strong dependence on fixture desktop files and KSycoca behavior.
- **Study notes**:
  - Includes important real-world metadata mapping cases (Flatpak/Brave webapp/KCM desktop files).

---

## `sources/desktop/plasma-workspace/libtaskmanager/autotests/xwindowtasksmodeltest.cpp`

- **Purpose**: X11-specific behavioral and MIME-parsing tests for `XWindowTasksModel`, including state/action role correctness and request APIs.
- **Important symbols/configuration**:
  - Skips non-X11 runtime (`QSKIP` when not `KWindowSystem::isPlatformX11()`).
  - Prepares serialized WId payloads for MIME parser tests:
    - single WId,
    - multiple WIds,
    - negative count,
    - insufficient data.
  - Reuses `TestUtils` for broad lifecycle/state/request checks.
  - `test_windowState()` manipulates `_NET_WM_ALLOWED_ACTIONS` atoms via XCB and verifies corresponding model roles flip.
- **Dependencies**:
  - X11 internals: `qtx11extras_p.h`, `xcb`, `NETWM` via `KWindowInfo`.
  - KDE/Plasma: `KWindowSystem`, `KIconLoader`, `PlasmaActivities::Consumer`.
  - Internal: `XWindowTasksModel`, shared `common.h`.
- **Integration role**: Acts as deep backend validation for X11 task representation/action routing, complementing backend-agnostic tests.
- **Risks**:
  - Highly WM/timing dependent; comments acknowledge cache-driven extra signals and CI environment variability.
  - Uses private Qt X11 APIs and low-level property mutation, which are brittle across stack updates.
  - Not executed on non-X11 paths, so backend parity depends on other suites.
- **Study notes**:
  - Good reference for role-to-NET action mapping (`IsMovable`, `IsResizable`, `IsClosable`, etc.).
  - Explicitly validates MIME decoding robustness against malformed drag/drop payloads.

