# Research: sources/desktop/plasma-workspace/shell/autotests/screenpooltest.cpp

Source group: `group-013136-44dda5d1713d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/shell/autotests/CMakeLists.txt`

- **Purpose**
  - Defines plasmashell unit-test build wiring, especially for `screenpooltest` and `shelltest`.
  - Centralizes repetitive setup in `PLASMASHELL_UNIT_TESTS(...)`.

- **Important symbols/config**
  - `PLASMASHELL_UNIT_TESTS` macro:
    - Declares logging category (`kde.plasmashell`).
    - Generates `config-plasma.h` with `USE_SCRIPTING=0`.
    - Adds DBus adaptor/interface sources from `org.kde.PlasmaShell.xml` and `org.kde.krunner.App.xml`.
    - Adds kcfg-generated code from `colorssettings.kcfgc`.
  - Conditional links:
    - `HAVE_X11` adds XCB and `Qt::GuiPrivate`.
    - `QT_QTOPENGL_FOUND` adds `Qt::OpenGL`.
    - Version gate adds `KF6::KIOGui`.
  - `kde_target_enable_exceptions(shelltest PRIVATE)` + `QTEST_THROW_ON_FAIL` only for `shelltest`.

- **Dependencies**
  - Heavy Qt/KF6/Plasma/Wayland linkage (`Qt::Test`, `Qt::DBus`, `Plasma::PlasmaQuick`, `PW::KWorkspace`, `LayerShellQt::Interface`, `SharedClientTest`, etc.).
  - Depends on generated sources (DBus + kcfg + logging category files).

- **Integration role**
  - This is the entry point that turns test source lists into runnable CTest targets and marks them as tests.

- **Risks**
  - Broad link surface increases fragility across feature flags and distro build variants.
  - `include_directories(...)` is global-style and can hide include hygiene issues.
  - Notable mismatch to verify: this file compiles `../desktopview.cpp`, not `autotests/desktopview.cpp`.

- **Study notes**
  - Useful map for understanding which production shell files are exercised in tests (many `../*.cpp` are pulled directly into test binaries).

---

## FILE: `sources/desktop/plasma-workspace/shell/autotests/desktopview.cpp`

- **Purpose**
  - Minimal `DesktopView` implementation around `QWindow` with explicit “screen to follow” tracking.

- **Important symbols/config**
  - `DesktopView::DesktopView(Plasma::Corona*, QScreen*)`:
    - Initializes window with target screen and geometry if provided.
  - `setScreenToFollow(QScreen*)`:
    - Stores persistent logical target screen and calls `setScreen(...)`.
  - `m_screenToFollow` is a `QPointer<QScreen>` (auto-null on deletion).

- **Dependencies**
  - Qt windowing (`QWindow`, `QScreen`) and Plasma type in signature (`Plasma::Corona*` unused in body).

- **Integration role**
  - Represents display binding behavior expected by shell tests (screen reassignment/recycling semantics).

- **Risks**
  - Constructor parameter `Plasma::Corona* c` is unused.
  - File may be unused by current test CMake wiring (needs confirmation with build graph).

- **Study notes**
  - Behavior is intentionally thin; semantics mostly come from callers/tests, not this class.

---

## FILE: `sources/desktop/plasma-workspace/shell/autotests/desktopview.h`

- **Purpose**
  - Declares `DesktopView` test-facing API for tracking a logical screen independent from transient `QWindow::screen()` changes.

- **Important symbols/config**
  - `setScreenToFollow` / `screenToFollow`.
  - `QPointer<QScreen> m_screenToFollow` safeguards against dangling screen pointers.
  - Comment documents distinction from `QWindow::screen()`.

- **Dependencies**
  - `QWindow`, `QPointer`, forward-declared `QScreen`, and `Plasma/Corona`.

- **Integration role**
  - Defines the contract used in screen-remap/recycling assertions (especially in `shelltest.cpp`).

- **Risks**
  - If not actually built/linked in this test target, stale declarations could diverge silently from production `DesktopView`.

- **Study notes**
  - Key concept for this test area: “followed screen” is treated as authoritative identity during output churn.

---

## FILE: `sources/desktop/plasma-workspace/shell/autotests/screenpooltest.cpp`

- **Purpose**
  - End-to-end behavioral test suite for `ScreenPool` under mocked Wayland output changes.

- **Important symbols/config**
  - Fixture: `ScreenPoolTest : QObject, DefaultCompositor`.
  - Setup/teardown:
    - `QStandardPaths::setTestModeEnabled(true)`.
    - Clears `ScreenConnectors` config group.
  - Core signals/assertions:
    - `screenOrderChanged`, `screenAdded`, `screenRemoved`.
    - Mapping checks via `idForScreen(...)` and `screenForId(...)`.
  - Scenario coverage:
    - insertion/removal, redundant outputs, primary reordering, fake screen transitions, reorder/remove race (`BUG 494616`).

- **Dependencies**
  - `../screenpool.h`.
  - Mock compositor stack (`mockcompositor.h`, `xdgoutputv1.h`).
  - Qt test primitives (`QSignalSpy`, `QTRY_COMPARE`, `QCOMPOSITOR_TEST_MAIN`).

- **Integration role**
  - Validates the shell’s foundational screen identity/order logic that higher-level `ShellCorona` logic depends on.

- **Risks**
  - Stateful progression across tests (some tests assume prior mutations) can reduce isolation.
  - Time-based waits (`wait(250)`) may be flaky under load/CI timing variance.
  - Pointer lifetime hazards are acknowledged in comments; test correctness depends on strict ordering of async events.

- **Study notes**
  - High-value file for understanding redundancy rules and fake-screen behavior when no real outputs exist.
  - The race test documents a concrete historical failure mode and expected invariant restoration.

---

## FILE: `sources/desktop/plasma-workspace/shell/autotests/shelltest.cpp`

- **Purpose**
  - Integration-level tests for `ShellCorona` behavior across screen topology changes, view/containment remapping, and panel sizing/layout modes.

- **Important symbols/config**
  - Fixture: `ShellTest : QObject, DefaultCompositor`.
  - Helpers:
    - `insertScreen(...)`, `setScreenOrder(...)`, `resetScreen()`, `addTestPanel(...)`, `copyDirectory(...)`.
  - Setup:
    - Test-mode paths, test panel plugin copy into `.../plasma/plasmoids/...`.
    - Disables KActivities autostart via app property.
    - Initializes `ShellCorona` with shell `org.kde.plasma.nano`.
  - Major coverage:
    - Screen add/remove/redundancy/reorder.
    - DesktopView recycling across removed/reordered outputs.
    - Containment reassignment (`setScreenForContainment`).
    - Panel length modes (`FillAvailable`, `Custom`, `FitContent`), floating toggle, horizontal/vertical sizing.
  - Cleanup:
    - Aggressive compositor/output reset and containment cleanup; teardown also regression-checks crash path (“Implicitly tests 515234”).

- **Dependencies**
  - Production shell internals: `../desktopview.h`, `../panelview.h`, `../screenpool.h`, `../shellcorona.h`.
  - Plasma Activities controller, Qt test stack, mock compositor.

- **Integration role**
  - Validates interaction between screen model (`ScreenPool`) and UI objects (`DesktopView`, `PanelView`, containments) inside `ShellCorona`.

- **Risks**
  - Tests access internal members (`m_desktopViewForScreen`, `m_panelViews`, `m_waitingPanels`, `m_screenPool`), coupling strongly to implementation details.
  - Some tests call other test methods directly; order dependence can hide isolation bugs.
  - Uses async waits and mutable global-like state (outputs/config dirs), so cleanup rigor is critical.

- **Study notes**
  - Best entry point for understanding real shell remap semantics: what is recycled, what is destroyed, and how containments/panels migrate.
  - Comments around pre/post-`screenOrderChanged` behavior capture subtle lifecycle timing assumptions.

