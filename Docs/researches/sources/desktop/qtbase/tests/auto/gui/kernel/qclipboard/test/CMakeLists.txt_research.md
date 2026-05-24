# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qclipboard/test/CMakeLists.txt

Source group: `group-016189-229805ed19ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qclipboard/test/BLACKLIST`

**Purpose**
- Declares platform-specific skips for known failing/unstable `qclipboard` auto-tests.

**Important symbols / configuration**
- Comment marker: `# QTBUG-87429` ties skips to a tracked Qt bug.
- Section entries:
  - `[testSignals]` → skipped on `android`
  - `[setMimeData]` → skipped on `android`

**Dependencies**
- Consumed by Qt test infrastructure that reads blacklist metadata for per-test/per-platform exclusion.

**Integration role**
- Prevents expected Android failures from breaking CI signal while bug `QTBUG-87429` remains unresolved.

**Risks**
- Skip list can hide regressions if left after bug is fixed.
- Scope appears broad (`android` for full test functions), so behavior coverage is reduced on that platform.

**Study notes**
- Verify current status of `QTBUG-87429`; if fixed, remove or narrow blacklist entries.
- Check whether newer Qt uses `BLACKLIST` or migrated skip/expectation mechanism in this tree.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qclipboard/test/CMakeLists.txt`

**Purpose**
- Defines build/test target `tst_qclipboard` for clipboard kernel tests under `qtbase`.

**Important symbols / configuration**
- `qt_internal_add_test(tst_qclipboard ...)`
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/../"` places test output one level up from default.
  - `SOURCES ../tst_qclipboard.cpp` points to test implementation outside this subdir.
  - `LIBRARIES Qt::Gui Qt::GuiPrivate` links public + private GUI APIs.
- `qt_internal_extend_target(tst_qclipboard CONDITION MACOS ...)`
  - Adds `${FWAppKit}` on macOS for clipboard/platform integration.
- Commented helper note:
  - `# TEST_HELPER_INSTALLS = "../copier/copier" "../paster/paster"` indicates historical/optional helper binaries not active here.

**Dependencies**
- CMake + Qt internal test macros (`qt_internal_add_test`, `qt_internal_extend_target`).
- Qt modules: `Gui`, `GuiPrivate`.
- macOS-specific framework variable `${FWAppKit}`.

**Integration role**
- Registers the clipboard test in Qt’s internal test suite with platform-conditional linkage.
- Bridges shared test source (`../tst_qclipboard.cpp`) into this specific test harness directory.

**Risks**
- Reliance on `Qt::GuiPrivate` increases coupling to internal APIs; refactors may break build/tests.
- Custom output directory can confuse tooling expecting default test artifact paths.
- If `${FWAppKit}` is not properly defined in some macOS build contexts, link failures are possible.

**Study notes**
- Review `../tst_qclipboard.cpp` for actual coverage of `testSignals`/`setMimeData` and platform conditionals.
- Confirm whether helper binaries (`copier`, `paster`) are obsolete or should be reinstated for specific scenarios.

