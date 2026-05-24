# Research: sources/desktop/qtbase/tests/manual/qscreen_xrandr/tst_qscreen_xrandr.cpp

Source group: `group-017253-698a7998b3c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/qscreen_xrandr/CMakeLists.txt`
- **Purpose**: Defines a Qt manual test target `tst_qscreen_xrandr` in CMake-based builds.
- **Important symbols/configuration**:
  - `qt_internal_add_test(tst_qscreen_xrandr ...)`
  - Source: `tst_qscreen_xrandr.cpp`
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`
- **Dependencies**:
  - Qt internal CMake API (`qt_internal_add_test`)
  - Private Qt modules indicate test relies on non-public platform integration behavior.
- **Integration role**:
  - Build-system entry for running this manual X11/XRandR behavior validation in QtBase test suite.
- **Risks**:
  - Private-module linkage can break across Qt internal refactors.
  - Manual test classification implies CI coverage may be limited or environment-dependent.
- **Study notes**:
  - Compare with `.pro` file for qmake parity; both should stay aligned on sources/modules.

### FILE: `sources/desktop/qtbase/tests/manual/qscreen_xrandr/qscreen_xrandr.pro`
- **Purpose**: qmake project definition for the same manual test.
- **Important symbols/configuration**:
  - `CONFIG += testcase`
  - `TARGET = tst_qscreen_xrandr`
  - `QT += core-private gui-private testlib`
  - `SOURCES += tst_qscreen_xrandr.cpp`
- **Dependencies**:
  - qmake toolchain
  - Qt private modules and Qt TestLib
- **Integration role**:
  - Legacy/alternate build path for environments still using qmake.
- **Risks**:
  - Dual build definitions (`CMakeLists.txt` + `.pro`) can drift over time.
- **Study notes**:
  - Private-module usage matches CMake intent; keep module lists equivalent when evolving tests.

### FILE: `sources/desktop/qtbase/tests/manual/qscreen_xrandr/tst_qscreen_xrandr.cpp`
- **Purpose**: Manual functional test of Qt `QScreen` behavior under runtime `xrandr` changes on X11.
- **Important symbols/configuration**:
  - Test class: `tst_QScreen_Xrandr` with slots:
    - `xrandr_15_merge_and_unmerge()`
    - `xrandr_15_scale()`
    - `xrandr_15_off_and_on()`
    - `xrandr_15_primary()`
    - `xrandr_15_rotate()`
  - Helper: `xrandr_process(const QStringList &args)` runs `xrandr` via `QProcess`.
  - Uses `QSignalSpy` + `QTRY_COMPARE` to observe async screen/geometry events.
  - Entry point: `QTEST_MAIN(tst_QScreen_Xrandr)`.
- **Dependencies**:
  - Runtime: X11 session with `xrandr` binary available.
  - Hardware/topology assumptions: some tests require >=2 screens.
  - Qt APIs: `QGuiApplication`, `QScreen`, `QProcess`, `QSignalSpy`, `QtTest`.
- **Integration role**:
  - Validates Qt platform plugin reaction to RandR monitor operations (set/del monitor, scale, power off/on, primary selection, rotation), including signal emission and screen list updates.
- **Risks**:
  - **Environment fragility**: skips or fails outside real multi-display X11 setups (Wayland/headless/CI VMs).
  - **Timing sensitivity**: fixed waits (`qWait(500)`) and event-count assertions can be flaky on slow systems.
  - **State mutation**: changes actual display configuration; disruptive for interactive sessions.
  - **Assertion sharp edges**: exact signal counts (e.g., removed count `2` on merge) may vary by driver/compositor behavior.
  - **Process handling**: verifies `waitForFinished()` only; does not check exit code/std err for command-level diagnostics.
- **Study notes**:
  - Good reference for how Qt expects screen topology updates to propagate through `QGuiApplication`.
  - `qpa/qwindowsysteminterface.h` is included but not directly used here; likely historical/internal context.
  - The `xrandr_15_*` naming suggests focus on RandR 1.5 monitor APIs (`--setmonitor/--delmonitor`).

