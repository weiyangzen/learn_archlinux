# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qapplication/test/CMakeLists.txt

Source group: `group-016757-3e295be5c288`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qapplication/test/BLACKLIST`

### Purpose
Platform-specific expected-failure/skip control for `qapplication` auto-tests, mainly to handle Android packaging quirks and a Wayland-specific case.

### Important symbols / configuration
- Comment notes Android package layout issue (`"test"` vs `"qapplication"` folder) and references `QTBUG-87025`.
- Section entries:
  - `[desktopSettingsAware]` → `android`
  - `[modalDialog]` → `android`
  - `[exitFromEventLoop]` → `wayland`

These map individual test functions to platforms where they are blacklisted.

### Dependencies
- Consumed by Qt test infrastructure (test runner/CI logic that reads blacklist files).
- Depends on test function names staying aligned with actual test symbols in `tst_qapplication.cpp`.

### Integration role
- Acts as a CI stability valve: allows the broader `tst_qapplication` suite to run while suppressing known platform-problematic cases.
- Encodes historical bug context (`QTBUG-87025`) for maintainers.

### Risks
- Stale blacklist entries can hide fixed regressions.
- Renamed/removed test functions can make entries ineffective or misleading.
- Minimal context per entry (only platform name) may make cleanup ownership unclear.

### Study notes
- Verify whether `QTBUG-87025` is still open/relevant before keeping Android suppressions.
- Track whether Wayland `exitFromEventLoop` issue is environment-specific or generally reproducible.
- Cross-check blacklist behavior in Qt’s current testlib docs/policies for expected-failure governance.

---

## FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qapplication/test/CMakeLists.txt`

### Purpose
Build-system definition for the `tst_qapplication` auto-test target and its runtime test data packaging.

### Important symbols / configuration
- `test_data` assembly:
  - `../tmp/README`
  - `../modal`
- Test target:
  - `qt_internal_add_test(tst_qapplication ...)`
  - `SOURCES`: `../tst_qapplication.cpp`
  - `LIBRARIES`:
    - `Qt::CorePrivate`
    - `Qt::Gui`
    - `Qt::GuiPrivate`
    - `Qt::Widgets`
    - `Qt::WidgetsPrivate`
  - `TESTDATA ${test_data}`
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/.."`
- Conditional extension:
  - `qt_internal_extend_target(tst_qapplication CONDITION builtin_testdata DEFINES BUILTIN_TESTDATA)`

### Dependencies
- Qt internal CMake API (`qt_internal_add_test`, `qt_internal_extend_target`).
- Private Qt modules (`CorePrivate`, `GuiPrivate`, `WidgetsPrivate`) indicate internal/test-only coupling.
- Runtime data files under neighboring test directories (`../tmp`, `../modal`).

### Integration role
- Registers the test in Qt’s internal test build graph.
- Ensures required fixtures are available at runtime (either external `TESTDATA` or compile-time behavior via `BUILTIN_TESTDATA` define).
- Output directory adjustment likely aligns artifact/data lookup conventions for this test layout.

### Risks
- Reliance on private Qt libs can break with internal API/layout changes.
- Relative test-data paths are brittle if directory structure changes.
- Conditional `BUILTIN_TESTDATA` path can diverge behavior between build configurations if not tested in both modes.

### Study notes
- Inspect `tst_qapplication.cpp` for `#ifdef BUILTIN_TESTDATA` usage to understand behavioral split.
- Confirm why output is one level up (`/..`) and whether other kernel/widget tests follow same pattern.
- Validate whether both data modes (filesystem vs builtin) are covered in CI matrix.

