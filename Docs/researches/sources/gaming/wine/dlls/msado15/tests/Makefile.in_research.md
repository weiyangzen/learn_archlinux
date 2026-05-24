# Research: sources/gaming/wine/dlls/msado15/tests/Makefile.in

Source group: `group-019050-d0c5cbd7702b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msado15/tests/Makefile.in`

- **Purpose**: Declares the Wine test module for `msado15` (ADO) tests.
- **Important configuration**
  - `TESTDLL = msado15.dll`: binds tests to the ADO DLL test target.
  - `IMPORTS = oleaut32 ole32 odbccp32`: required COM/OLE automation + ODBC installer dependency for DB setup/teardown in tests.
  - `SOURCES = msado15.c`: single test source unit.
- **Integration role**: Hooks this test binary into Wine’s test build system for `dlls/msado15`.
- **Risk notes**: Minimal file, but import list is critical; missing `odbccp32` would break ODBC DSN setup routines used by tests.

## FILE: `sources/gaming/wine/dlls/msado15/tests/msado15.c`

- **Purpose**: End-to-end conformance-style tests for Wine’s ADO (`msado15`) behavior across `_Recordset`, `_Connection`, `_Stream`, `_Command`, connection points, and ADO construction interfaces.
- **Core structure**
  - **Expectation framework**: `DEFINE_EXPECT` / `SET_EXPECT` / `CHECK_*` macros track required COM call paths and verify invocation ordering.
  - **ADO helpers**: `is_bof()` / `is_eof()`, `MAKE_ADO_HRESULT()`.
  - **Fake provider stack**: in-memory `test_rowset` implementing many OLE DB interfaces (`IRowsetExactScroll`, `IRowsetInfo`, `IColumnsInfo`, `IRowsetUpdate`, `IAccessor`, `IRowsetFind`, `IRowsetView`, `IChapteredRowset`, `IRowsetCurrentIndex`) to validate ADO adapter logic.
  - **DB setup**: `setup_database()` / `cleanup_database()` create/remove ODBC DSN + temporary `.mdb` for connection-open tests.
- **Important symbols/configuration**
  - Test entry: `START_TEST(msado15)`.
  - Construction paths: `ADORecordsetConstruction`, `ADOConnectionConstruction15`, `ADOCommandConstruction`.
  - Provider wrappers/stubs: `dbprops`, `dso`, `open_rowset`.
  - Feature toggles in rowset stub: `exact_scroll`, `locate`, `find_test`, `filter_chapter`, `idx`.
  - Extensive `todo_wine` markers identify known Wine/Windows deltas.
- **Dependencies**
  - COM/OLE DB/ADO headers: `oledb.h`, `olectl.h`, `msado15_backcompat.h`, `msdasql.h`, `msdadc.h`, `msdshape.h`.
  - ODBC installer APIs: `odbcinst.h` (`SQLConfigDataSource`, `SQLInstallerError`, config modes).
  - Wine test harness: `wine/test.h` (`ok`, `todo_wine`, `skip`, contexts).
- **Integration role**
  - Validates Wine’s ADO layer both as standalone COM objects and as adapters around provider/session rowsets.
  - Exercises interface exposure, property propagation, cursor behavior, field metadata/value conversion, seek/find/filter semantics, and lifecycle/refcount behavior.
- **Key risks / fragility**
  - **Environment-sensitive DB tests**: Access ODBC driver availability differs by platform/bitness; test can skip or fail outside expected driver environment.
  - **Behavior coupling**: many assertions depend on exact call sequences; small internal refactors may break tests without user-visible regression.
  - **Known gaps**: heavy `todo_wine` usage means partial implementation parity is expected.
  - **Potential assertion bug**: in `view_filter_SetFilter`, checks use assignment (`=`) instead of comparison (`==`) for `V_VT(v)` and `V_I4(v)`, which can mask failures.
- **Study notes**
  - Read by scenario: `test_Connection*`, `test_Recordset`, `test_ADORecordsetConstruction`, `test_ADOConnectionConstruction`, `test_Stream`, `test_Command`.
  - For debugging regressions, first inspect expectation macro failures; they pinpoint missing/extra provider interface calls.
  - Distinguish two recordset paths: normal vs `exact_scroll` mode; many expected calls branch on that flag.

