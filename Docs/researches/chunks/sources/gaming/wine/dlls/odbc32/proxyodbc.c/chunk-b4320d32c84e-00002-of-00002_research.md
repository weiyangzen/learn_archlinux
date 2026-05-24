## `sources/gaming/wine/dlls/odbc32/proxyodbc.c` (chunk `b4320d32c84e-00002-of-00002`)

### Purpose
This chunk implements many Unicode (`*W`) ODBC32 exports as proxy wrappers that dispatch to either:
1. a Unix ODBC backend via `ODBC_CALL(...)`, or  
2. a loaded Windows ODBC driver via `win32_funcs` function pointers.

It also includes environment-level registry enumeration (`SQLDataSourcesW`, `SQLDriversW`) and `DllMain` attach/detach setup for Wine Unix bridge and WoW64 detection.

### Important symbols and configuration
- Dispatch pattern:
  - `lock_object(handle, type)` / `unlock_object(...)` guards handle access.
  - `obj->unix_handle` vs `obj->win32_handle` decides backend.
  - Per-API helpers like `*_unix_w` and `*_win32_w`.
- Driver preparation path:
  - `SQLDriverConnectW` / `SQLBrowseConnectW` parse attributes (`parse_connect_string`, `get_attribute`), resolve DLL (`get_driver_filename_from_*`), then `prepare_connection(...)`.
- Descriptor/statement handle translation:
  - `SQLGetStmtAttrW` rewrites descriptor results to internal `struct descriptor *`.
  - `SQLSetStmtAttrW` maps descriptor object back to backend handle.
- Local state handling:
  - `SQLSetConnectAttrW` stores timeout attrs locally if no driver handle exists yet.
  - `SQLSetStmtAttrW` on Unix updates row-array bookkeeping via `resize_result_lengths(...)`.
- Registry iteration state in `struct environment`:
  - `sources_key`, `sources_idx`, `sources_system` for DSN enumeration.
  - `drivers_key`, `drivers_idx` for driver enumeration.

### Dependencies
- Wine internals/macros: `TRACE`, `WARN`, `FIXME`, `ERR`, `SUCCESS`, `WINE_UNIX_CALL`, `__wine_init_unix_call`.
- Windows APIs: registry (`RegEnumValueW`, `RegCloseKey`), WoW64 process/TEB/PEB checks (`IsWow64Process`, `NtCurrentTeb`), string conversion (`MultiByteToWideChar`).
- ODBC APIs through backend pointers and Unix thunk structs (`SQL*W_params`).

### Integration role
This file is a compatibility bridge layer between app-facing `odbc32.dll` calls and whichever backend is available (Unix manager/driver or native Windows-style driver). It centralizes:
- backend selection,
- Unicode forwarding,
- limited ANSI fallback conversion,
- object-handle translation for descriptors/statements,
- environment-wide discovery via registry.

### Risks and correctness concerns
- Many ANSI fallbacks are explicitly unimplemented (`FIXME "Unicode to ANSI conversion not handled"`) and return `SQL_ERROR`, so behavior depends heavily on driver exposing `*W` entry points.
- Possible parameter-length bugs in this chunk:
  - `SQLForeignKeysW` Unix call passes `NameLength2` for `PkTableName` and `NameLength3` for `FkCatalogName` (looks mismatched).
  - `SQLPrimaryKeysW` passes `NameLength2` for `TableName` in both Unix and Win32 paths (likely should be `NameLength3`).
- Descriptor handle casting/truncation warnings indicate 32/64-bit interop fragility.
- `SQLDriversW` attributes output is stubbed (`FIXME`), always returning empty double-NUL attribute list.

### Study notes
- The code style is repetitive by design: each exported API has a narrow wrapper + backend-specific helpers.
- For auditing, prioritize:
  - argument forwarding correctness (length/index mixups),
  - Unicode/ANSI fallback behavior,
  - lifetime/lock correctness around descriptor remapping,
  - registry iteration reset semantics after non-success returns.
