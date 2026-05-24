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
