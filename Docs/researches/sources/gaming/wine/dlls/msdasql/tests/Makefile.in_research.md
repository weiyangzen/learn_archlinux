# Research: sources/gaming/wine/dlls/msdasql/tests/Makefile.in

Source group: `group-019067-b0ea00470828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msdasql/tests/Makefile.in`

**Purpose**
- Defines the Wine test module for `msdasql` provider tests.
- Builds a single test source (`provider.c`) into the `msdasql.dll` test target.

**Important symbols/configuration**
- `TESTDLL = msdasql.dll`: binds tests to the MSDASQL DLL test suite.
- `IMPORTS = uuid oleaut32 ole32 odbccp32`: links COM/OLE + ODBC installer/config dependencies.
- `SOURCES = provider.c`: all behavior lives in one test file.

**Dependencies**
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
- ODBC installer library (`odbccp32`) required for DSN creation/removal in tests.

**Integration role**
- Entry point for compiling/running this test unit in Wine’s DLL test harness.

**Risks**
- Missing import libs or platform ODBC pieces will fail build or runtime setup.

**Study notes**
- Very thin wrapper; most meaningful analysis is in `provider.c`.


## FILE: `sources/gaming/wine/dlls/msdasql/tests/provider.c`

**Purpose**
- End-to-end conformance tests for Wine’s MSDASQL OLE DB provider and enumerator.
- Verifies COM identity, supported interfaces, property surfaces, SQL command behavior, rowset metadata, and source enumeration behavior.

**Important symbols/configuration**
- GUID definitions for property sets/dialect: `DBPROPSET_DATASOURCEINFO`, `DBPROPSET_DBINITALL`, `DBPROPSET_DBINIT`, `DBPROPSET_ROWSET`, `DBGUID_DEFAULT`.
- Global test setup state:
- `db_created`: whether DSN/database setup succeeded.
- `mdbpath`: temp MDB path for cleanup.
- `intptr_vartype`: architecture-aware expected VARIANT type (`VT_I8` vs `VT_I4`).
- Memory cleanup helpers:
- `free_dbpropset`, `free_dbpropinfoset` (clear variants + `CoTaskMemFree`).

**Dependencies**
- COM/OLE DB headers and interfaces: `msdasc.h`, `oledb.h`, `msdasql.h`, `oledberr.h`.
- ODBC installer/config APIs: `odbcinst.h`, `SQLConfigDataSource`, `SQLInstallerError`.
- Wine test framework: `wine/test.h` (`ok`, `todo_wine`, `skip`, `trace`).

**Integration role**
- Runs under `START_TEST(provider)`:
1. `CoInitialize`
2. optional DSN/MDB setup (`setup_database`)
3. test phases:
   - provider creation (`test_msdasql`)
   - DB init property info/values (`test_Properties`)
   - datasource/session/command/rowset path (`test_sessions`, plus command/rowset subtests)
   - source enumerator contract (`test_enumeration`)
4. cleanup DSN/file (`cleanup_database`)
5. `CoUninitialize`

**Key behavioral checks**
- COM identity and `IPersist::GetClassID` returns `CLSID_MSDASQL`.
- `IDBProperties` returns expected DBINIT property IDs/order/types/defaults.
- Unsupported property request returns `DB_E_ERRORSOCCURRED` with `DBPROPSTATUS_NOTSUPPORTED`.
- Command object supports expected interfaces and rejects unsupported ones (`E_NOINTERFACE`).
- `ICommandText` command text lifecycle and dialect behavior (`DB_S_DIALECTIGNORED` path).
- SQL execution checks DDL/DML/select, affected-row conventions, and rowset column metadata.
- Session surface includes transactional/query interfaces with some `todo_wine` expectations.
- Enumerator rowset schema validation (`SOURCES_*` columns) + accessor creation path.

**Risks**
- Environment-sensitive:
- depends on usable ODBC DSN/driver (`Microsoft Access Driver (*.mdb)`), often absent on 64-bit systems.
- `winetest_interactive` path assumes preexisting `wine_test` DSN.
- Platform/driver variance handled in places (e.g., string/float DB types), but still brittle.
- Some checks assume property ordering in returned arrays.
- `todo_wine` markers indicate known Wine/Windows behavior gaps; test outcomes may differ by runtime.

**Study notes**
- Good map of MSDASQL contract expectations: interfaces, property sets, defaults, and HRESULT semantics.
- For debugging failures, prioritize setup path (`setup_database`) and driver availability first.
- Use this file as a reference for expected OLE DB provider/rowset capability matrices in Wine.

