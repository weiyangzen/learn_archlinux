# Research: sources/gaming/wine/dlls/odbc32/tests/Makefile.in

Source group: `group-019276-2c4fc8d9cff0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/odbc32/tests/Makefile.in`
- Purpose: Defines the Wine test module build for `odbc32` tests and includes a helper test driver DLL.
- Important symbols/configuration: `TESTDLL = odbc32.dll`, `IMPORTS = advapi32 odbc32 odbccp32`, `SOURCES = driver.c driver.spec odbc32.c`.
- Dependencies: Links against ODBC manager/installer (`odbc32`, `odbccp32`) and security/token APIs (`advapi32`).
- Integration role: Wires both the test harness (`odbc32.c`) and embedded mock ODBC driver (`driver.c` + `driver.spec`) into one test artifact.
- Risks: If import libs or resource embedding assumptions change, runtime driver setup/loading in tests can fail.
- Study notes: This file is the build-time contract; it explains why runtime tests can call installer APIs and elevation/token APIs.

## FILE: `sources/gaming/wine/dlls/odbc32/tests/driver.c`
- Purpose: Implements a minimal ODBC driver DLL that forwards all exported ODBC entry points to a function-table provided by tests.
- Important symbols/configuration: Global `static struct driver_funcs *driver_funcs`; initializer `init_funcs(struct driver_funcs *funcs)`; many `SQL*` exports are thin trampolines.
- Dependencies: `windows.h`, `sql.h`, and local `driver.h` function-table ABI.
- Integration role: Lets `odbc32.c` inject deterministic driver behavior at runtime while exercising Wine’s ODBC manager path as if using a real driver.
- Risks: No null-check on `driver_funcs`; any call before `init_funcs` would crash. ABI/signature drift between `driver.h`, `driver.spec`, and this file would break calls.
- Study notes: This file intentionally has almost no logic; behavior lives in test-side callbacks in `odbc32.c`.

## FILE: `sources/gaming/wine/dlls/odbc32/tests/driver.h`
- Purpose: Declares `struct driver_funcs`, the callback vtable used by `driver.c` forwarding stubs.
- Important symbols/configuration: Function pointers for handle lifecycle, env/conn/stmt attrs, diagnostics, execution/fetch, binding, descriptors, and column metadata.
- Dependencies: ODBC types/macros from included `sql.h` in translation units.
- Integration role: Shared ABI contract between mock driver DLL (`driver.c`) and test harness (`odbc32.c`).
- Risks: Order and signatures must stay exactly aligned with initializer in `odbc32.c`; mismatches can silently dispatch wrong functions.
- Study notes: Coverage is broad enough to emulate core ODBC2/ODBC3 manager-to-driver interactions without implementing a full backend.

## FILE: `sources/gaming/wine/dlls/odbc32/tests/driver.spec`
- Purpose: Wine `.spec` export map for the mock driver DLL.
- Important symbols/configuration: Exports `init_funcs` plus stdcall ODBC entry points (`SQLAllocHandle`, `SQLConnect`, `SQLExecDirect`, etc.).
- Dependencies: Wine build/export system expects these prototypes to match compiled functions.
- Integration role: Makes `driver.dll` look like a real ODBC driver from the ODBC manager’s perspective.
- Risks: Prototype mismatches or formatting errors in spec signatures can cause call-stack corruption or missing exports at load time.
- Study notes: Acts as the runtime ABI surface; useful when tracing manager->driver call flow in failing tests.

## FILE: `sources/gaming/wine/dlls/odbc32/tests/odbc32.c`
- Purpose: Main Wine conformance/regression tests for ODBC manager behavior, using an installable in-process mock driver.
- Important symbols/configuration: Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_*`), in-memory table state `stmt_data`, callback implementations (`driver_SQL*`), and `driver_funcs` vtable initializer.
- Dependencies: Win32 (`winbase`, `winreg`, process/token APIs), ODBC headers (`odbcinst.h`, `sql.h`, `sqlext.h`), Wine test framework (`wine/test.h`), installer APIs (`SQLInstallDriver`, `SQLWriteDSNToIni`, removal APIs).
- Integration role: 
  - Extracts embedded `driver.dll` resource to temp path (`load_resource`), loads it, injects callbacks via `init_funcs`.
  - Registers temporary driver + DSN (`winetest` / `winetest_dsn`) for real manager path testing.
  - Runs targeted tests for connect flows, browse/driver connect normalization, statement execution/fetch/binding, descriptor handling, env/connect attrs, metadata enumeration, and diagnostics.
  - Cleans up DSN/driver/file afterwards.
- Risks:
  - Requires elevated token for install/uninstall; test attempts self-relaunch with linked admin token and skips when limited.
  - Heavy use of hardcoded SQL strings and lengths; brittle to parser/normalization differences.
  - `todo_wine` markers indicate known behavior gaps; future changes may flip expected pass/fail semantics.
  - Global mutable `stmt_data` and expect flags make tests stateful and order-dependent.
- Study notes:
  - Excellent map of expected ODBC manager mediation vs direct driver calls (especially where manager should intercept attrs/diagnostics).
  - `SQLDescribeCol` checks include date/time type alias normalization (`SQL_TYPE_*` to legacy types), useful for compatibility tracking.
  - Admin elevation path (`restart_as_admin_elevated`) is central for reproducible local runs; failures here can masquerade as ODBC issues.

