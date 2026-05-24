# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qwinregistrykey/tst_qwinregistrykey.cpp

Source group: `group-015305-38cd9e746eb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qwinregistrykey/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qwinregistrykey` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qwinregistrykey`.
- **Dependencies:** Depends on local build output naming matching the test target name.
- **Integration role:** Keeps working tree clean when building/running this Qt auto-test locally.
- **Risks:** If build system emits differently named artifacts, they may still appear as untracked files.
- **Study notes:** Confirms this directory is intended to produce a standalone binary with that exact name.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qwinregistrykey/CMakeLists.txt`
- **Purpose:** Defines build configuration for the `tst_qwinregistrykey` auto-test.
- **Important symbols/config:**
  - Conditional standalone setup when not in full Qt build (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`).
  - `qt_internal_add_test(tst_qwinregistrykey ...)`.
  - Source: `tst_qwinregistrykey.cpp`.
  - Link: `Qt::CorePrivate` (testing private API).
- **Dependencies:** CMake >= 3.16 for standalone mode; `Qt6BuildInternals` with `STANDALONE_TEST`; Qt internal test macros.
- **Integration role:** Hooks the test into Qt’s internal test infrastructure and ensures private registry classes are linkable.
- **Risks:** Use of `Qt::CorePrivate` ties test to internal API/ABI and can break with private refactors.
- **Study notes:** This is explicitly an internal test, not public API validation.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qwinregistrykey/tst_qwinregistrykey.cpp`
- **Purpose:** Windows-only functional test for `QWinRegistryKey` and `QWinRegistryNotifier`, validating registry read/type conversion, name resolution, deep key path handling, and change notifications.
- **Important symbols/config:**
  - Test registry path: `TEST_KEY = SOFTWARE\tst_qwinregistrykey` under `HKEY_CURRENT_USER`.
  - Test data pairs: string, null string, stringlist, null stringlist, DWORD, QWORD, binary, missing value, default value (`L""`).
  - Helper `write(HKEY, const wchar_t*, const QVariant&)` maps QVariant types to registry types (`REG_SZ`, `REG_MULTI_SZ`, `REG_DWORD`, `REG_QWORD`, `REG_BINARY`) and writes via `RegSetValueExW`.
  - Slots: `initTestCase`, `cleanupTestCase`, `qwinregistrykey`, `name`, `valueChanged`.
  - Uses `QTEST_MAIN`, `QTRY_VERIFY`, and `QSKIP`.
- **Dependencies:**
  - Qt test/runtime: `QTest`, `QObject`, `QScopeGuard`, `QString`, `QStringList`, `QVariant`, `QByteArray`.
  - Private Qt header: `<private/qwinregistry_p.h>` (`QWinRegistryKey`, `QWinRegistryNotifier`).
  - Windows API: `RegCreateKeyExW`, `RegOpenKeyExW`, `RegSetValueExW`, `RegDeleteTree`, `RegDeleteKeyW`, `RegCloseKey`.
- **Integration role:**
  - Verifies Qt Core private Windows-registry abstraction behavior against real registry IO.
  - Exercises templated `value<T>()`, optional semantics, `stringValue()`, `name()` path reporting, and notifier signal wiring.
  - Serves as regression coverage for encoding/type edge cases and long registry key names.
- **Risks:**
  - Platform-specific and environment-sensitive (Windows registry permissions/behavior required).
  - Uses live HKCU writes/deletes; failures in setup/cleanup can leave residue.
  - Type-conversion assumptions in helper `write()` may diverge from production write paths.
  - Timing-sensitive notifier test (`QTRY_VERIFY` loop) may be flaky under heavy load.
  - Deep path test (`kKeyDepth = 500`) stresses path handling; could expose performance/limits differences across environments.
- **Study notes:**
  - `m_available` gates all tests if setup cannot complete, reducing false negatives on constrained systems.
  - Empty-name value test (`L""`) checks default value retrieval semantics explicitly.
  - `name()` test accepts case variations via `.toLower()` and asserts suffix only, avoiding SID-dependent full path brittleness.
  - Notifier test rewrites one value repeatedly and expects one observable signal per mutation cycle.

