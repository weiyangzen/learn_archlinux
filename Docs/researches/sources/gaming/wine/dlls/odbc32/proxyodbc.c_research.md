# Research: sources/gaming/wine/dlls/odbc32/proxyodbc.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/odbc32/proxyodbc.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/odbc32/proxyodbc.c/chunk-b4320d32c84e-00001-of-00002_research.md` |
| 2 | 262144-325764 | `Docs/researches/chunks/sources/gaming/wine/dlls/odbc32/proxyodbc.c/chunk-b4320d32c84e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b4320d32c84e-00001-of-00002`

## CHUNK Notes — `sources/gaming/wine/dlls/odbc32/proxyodbc.c` (bytes `0-262144`, chunk `00001/00002`)

### Purpose
Implements Wine’s `odbc32` proxy layer that exposes Win32 ODBC APIs while dispatching calls to either:
- Unix ODBC backend via `WINE_UNIX_CALL` (`unixlib.h` parameter structs), or
- Native Windows ODBC drivers loaded at runtime from DLLs (`LoadLibraryExW` + `GetProcAddress` table).

It also emulates ODBC handle/object lifecycle, DSN/driver lookup from registry, ANSI/Wide API variants, and compatibility shims (ODBC2/3 + WOW64 behavior).

### Important symbols and configuration
- `ODBC_CALL(func, params)`: central macro for Unix backend invocation.
- `struct win32_funcs`: large dynamic function table for ODBC entrypoints.
- `load_function_table`, `load_driver`, `append_driver`, `win32_drivers`, `loader_cs`: cached driver loading and thread-safe reuse.
- Core object model:
  - `init_object`, `destroy_object`, `lock_object`, `unlock_object`, `cleanup_object`
  - Typed handles (`ENV/DBC/STMT/DESC`) with parent/child lists and per-object critical sections.
- Driver selection/setup:
  - `get_driver_filename_from_source`, `get_driver_filename_from_name`
  - `prepare_connection`, `create_env`, `create_con`.
- Type/version mapping:
  - `map_type` maps date/time/timestamp types across ODBC2/ODBC3 expectations.
  - `SQL_OJ_CAPABILITIES_OLD` fallback handling.
- WOW64 compatibility state:
  - `is_wow64`, `is_old_wow64`
  - binding/length marshalling via `alloc_binding`, `update_result_lengths`, `resize_result_lengths`.
- Connection string parsing:
  - `attribute`, `attribute_list`, `parse_connect_string`, `build_connect_string`, `get_attribute`.

### Dependencies
- Windows/Wine runtime APIs: `LoadLibraryExW`, `GetProcAddress`, registry APIs (`Reg*`), NLS conversion (`MultiByteToWideChar`, `WideCharToMultiByte`), critical sections.
- ODBC headers: `sql.h`, `sqlext.h`, `sqltypes.h`.
- Wine internals: debug channels/macros, list helpers, Unix call bridge structs/functions from `unixlib.h`.
- External behavior dependency: installed ODBC drivers and registry keys under `Software\ODBC\...`.

### Integration role
This file is the compatibility core between app-facing `odbc32.dll` exports and backend-specific driver execution. Nearly every exported ODBC function in this chunk follows a common pattern:
1. Validate/lock proxy handle object.
2. Route to Unix or Win32 backend.
3. Convert encodings/types when needed.
4. Unlock and return translated status.

It preserves ODBC semantics while hiding backend differences from Windows applications running under Wine.

### Risks and edge cases
- Many partial/stubbed paths: `SQLBindParam` stub, multiple `FIXME` branches for unsupported Unicode↔ANSI conversions and unhandled attributes/options.
- Driver capability variability: many fallbacks depend on optional function pointers; missing entries can degrade behavior to `SQL_ERROR`.
- Potential handle-size/ABI issues in descriptor handle rewriting (`ERR` notes about truncation).
- Registry-dependent driver resolution can fail silently to app-level `SQL_ERROR` if DSN/driver metadata is missing/malformed.
- WOW64 length-buffer remapping is complex and fragile; incorrect row-array resizing/rebind may break batched operations.
- Thread safety is mixed: global driver cache has lock, but correctness still depends on disciplined object lock ordering.

### Study notes
- Read this file as a dispatch framework, not as isolated ODBC calls; patterns repeat across `A` and `W` variants.
- Focus on these high-value flows first:
  1. `SQLConnect`/`SQLDriverConnect` path (`parse_connect_string` → driver filename lookup → `prepare_connection`).
  2. Handle lifecycle (`SQLAlloc*`, `SQLFree*`, `cleanup_object`, parent/child constraints).
  3. Encoding/type adaptation (`map_type`, `strnAtoW`, `strnWtoA`, `get_info_*`, `col_attribute_*`).
  4. WOW64 bind-length synchronization (`update_result_lengths`, `resize_result_lengths`).
- Chunk ends mid-function (`SQLGetDiagFieldW` env iteration), so diagnostics/remaining exports continue in chunk `00002/00002`.

### Chunk 2: `chunk-b4320d32c84e-00002-of-00002`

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
