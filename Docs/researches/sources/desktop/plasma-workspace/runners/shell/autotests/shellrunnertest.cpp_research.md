# Research: sources/desktop/plasma-workspace/runners/shell/autotests/shellrunnertest.cpp

Source group: `group-013131-db64b77c86e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/runners/shell/autotests/CMakeLists.txt`

### Purpose
Defines and wires the shell runner autotest target into the Plasma/KRunner test build.

### Important Symbols / Configuration
- `ecm_add_test(shellrunnertest.cpp ...)`
  - Registers `shellrunnertest.cpp` as a test executable named `shellrunnertest`.
  - Links against:
    - `Qt::Test` (Qt test framework),
    - `Qt::Gui` (Qt GUI module dependency needed by runtime/test env),
    - `KF6::Runner` (KRunner test/runtime APIs).
- `krunner_configure_test(shellrunnertest krunner_shell)`
  - KRunner-specific test setup, likely enabling/loading the `krunner_shell` runner plugin for this test process.

### Dependencies
- KDE ECM test macros.
- KRunner test infrastructure/macros.
- Qt test stack + KF6 Runner libs.

### Integration Role
This file is the build-system glue that ensures the test binary is compiled with the right libraries and executed with the shell runner plugin context.

### Risks
- If `krunner_shell` plugin ID changes, test discovery/config may silently fail or produce no matches.
- Hidden runtime dependency on plugin installation/layout can make CI/env-sensitive failures.

### Study Notes
- To understand runner loading behavior, trace `krunner_configure_test(...)` macro implementation in KRunner/ECM CMake modules.
- This file itself is minimal; most behavior is delegated to macros.

---

## FILE: `sources/desktop/plasma-workspace/runners/shell/autotests/shellrunnertest.cpp`

### Purpose
Validates shell runner query parsing/matching behavior across executable resolution, arguments, environment-variable prefixes, tilde expansion, and quoting/space handling.

### Important Symbols / Configuration
- `class ShellRunnerTest : public KRunner::AbstractRunnerTest`
  - Uses shared KRunner test harness (`initProperties()`, `launchQuery()`, `manager->matches()`).
- `initTestCase()`
  - Calls `initProperties()` to initialize runner test environment.
- `testShellrunnerQueries_data()`
  - Data-driven matrix of query cases using `QTest::newRow`.
  - Columns:
    - `matchCount`
    - `query`
    - `expectedCommand`
    - `expectedENVs`
- `testShellrunnerQueries()`
  - Executes each row (`launchQuery(query)`), asserts match count.
  - For single match: inspects `match.data().toList()`:
    - index 0 expected command string,
    - index 1 expected env var list.
- `createExecutableFile(const QString &fileName)`
  - Creates writable app-data file and sets `QFile::ExeOwner` permission for test scenarios (including filenames with spaces).

### Dependencies
- Qt test/data APIs: `QTest`, `QFETCH`, `QCOMPARE`, `QVERIFY`.
- Filesystem/path APIs: `QStandardPaths`, `QDir`, `QFileInfo`, `QFile`.
- KRunner test harness: `KRunner/AbstractRunnerTest`.
- Shell path/argument utilities: `KShell::tildeCollapse`, `quoteArg`, `joinArgs`.
- Requires runtime availability of `true` executable via `QStandardPaths::findExecutable`.

### Integration Role
Acts as behavioral contract for the shell runner plugin: query text must normalize into expected command+env representation before execution/match display. Helps prevent regressions in command parsing logic used by KRunner UI.

### Risks
- **Platform variability:** relies on `true` existing in PATH; mitigated by `findExecutable` but still environment-dependent.
- **Permission semantics:** `QFile::ExeOwner` may behave differently on non-POSIX or restricted filesystems.
- **Implicit match payload schema:** test assumes `data().toList()[0]=command`, `[1]=envs`; schema changes break tests.
- **Typo in row label:** `"Should bot show result..."` is only cosmetic but can reduce clarity in failure output.

### Study Notes
- The most critical coverage is around quoting + spaces + tilde: these are common shell parsing regression points.
- Test validates only first match payload when `matchCount == 1`; ambiguous multi-match ordering is intentionally not asserted.
- Unused includes (`QSignalSpy`, `QTemporaryFile`, `KPluginMetaData`, `<clocale>`) may indicate leftover test evolution and can be reviewed for cleanup.

