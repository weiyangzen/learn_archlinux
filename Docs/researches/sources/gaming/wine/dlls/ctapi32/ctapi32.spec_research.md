# Research: sources/gaming/wine/dlls/ctapi32/ctapi32.spec

Source group: `group-018591-68f00d1b09a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/ctapi32/Makefile.in`
- **Purpose:** Build definition for Wine’s `ctapi32` wrapper DLL and its Unix-side companion.
- **Important config/symbols:**
- `MODULE = ctapi32.dll` exports Windows-facing DLL.
- `UNIXLIB = ctapi32.so` builds Unix helper loaded via Wine unixlib bridge.
- `IMPORTS = advapi32` needed for registry APIs used by the wrapper.
- `SOURCES = ctapi32.c unixlib.c` splits Win32 entrypoints vs Unix `dlopen` backend.
- **Dependencies:** Wine build system conventions for dual Win32/Unix modules.
- **Integration role:** Connects both halves into one functional Wine component.
- **Risks:** Misalignment between exported funcs/spec and source can compile but fail at runtime.
- **Study notes:** Verify generated import/export tables match `ctapi32.spec` and unix function enum order.

### FILE: `sources/gaming/wine/dlls/ctapi32/ctapi32.c`
- **Purpose:** Win32-side `ctapi32.dll` shim that routes CT-API calls to Unix implementation via `WINE_UNIX_CALL`.
- **Important symbols/configuration:**
- `FALLBACK_LIBCTAPI = "libctapi.so"` default backend library.
- Registry override: `HKCU\Software\Wine\ctapi32`, value `library` (`REG_SZ`), converted with `WideCharToMultiByte(CP_UNIXCP, ...)`.
- `CTAPI_CALL(func, params)` macro maps to `unix_<func>` call IDs.
- Exports implemented: `CT_init`, `CT_data`, `CT_close`.
- `DllMain` initializes unix bridge (`__wine_init_unix_call`), loads backend on attach, calls `detach` on process detach.
- **Dependencies:** `advapi32` registry APIs, Wine unixlib bridge, Wine debug/message facilities.
- **Integration role:** User-visible DLL entrypoints; startup configuration and backend binding happen here.
- **Risks:**
- Return-path subtlety: `if (!CTAPI_CALL(attach, soname)) return TRUE;` relies on `STATUS_SUCCESS == 0`.
- If registry value encoding/path is wrong, backend load silently falls back or fails.
- Global load-on-process-attach behavior means failures disable entire DLL early.
- **Study notes:** Confirm expected CT-API return semantics vs NTSTATUS transport path; review how failures propagate to callers.

### FILE: `sources/gaming/wine/dlls/ctapi32/ctapi32.spec`
- **Purpose:** Declares exported stdcall ABI for `ctapi32.dll`.
- **Important symbols/configuration:**
- `CT_close(long)`
- `CT_data(long ptr ptr long ptr ptr ptr)`
- `CT_init(long long)`
- **Dependencies:** Must match function names/signatures implemented in `ctapi32.c`.
- **Integration role:** Defines binary interface visible to Windows applications using CT-API.
- **Risks:** ABI drift (parameter width/type mismatch) can cause stack/call corruption for consumers.
- **Study notes:** Cross-check with historical/native ctapi32 signatures if compatibility issues appear.

### FILE: `sources/gaming/wine/dlls/ctapi32/unixlib.c`
- **Purpose:** Unix-side loader/invoker for native CT-API shared library (`dlopen` + `dlsym`).
- **Important symbols/configuration:**
- Function pointers: `pCT_init`, `pCT_data`, `pCT_close`.
- `attach`: `dlopen(libname, RTLD_NOW)` then resolves three required symbols.
- `detach`: `dlclose(ctapi_handle)`.
- Call wrappers: `ct_init`, `ct_data`, `ct_close` unpack struct args and invoke function pointers.
- Dispatch tables: `__wine_unix_call_funcs[]` and (on `_WIN64`) `__wine_unix_call_wow64_funcs[]`.
- `wow64_ct_data` converts 32-bit pointer fields (`PTR32`) via `ULongToPtr`.
- `C_ASSERT(... == unix_funcs_count)` enforces table/enum contract.
- **Dependencies:** libc `dlopen/dlsym/dlclose`, Wine NTSTATUS values, shared definitions in `unixlib.h`.
- **Integration role:** Execution backend for all CT-API calls from Win32 wrapper.
- **Risks:**
- No explicit null-guard in `detach` before `dlclose`.
- `ctapi_handle` and function pointers are global, so concurrency/re-attach edge cases depend on Wine loader lifecycle assumptions.
- Missing symbol in vendor lib yields `STATUS_ENTRYPOINT_NOT_FOUND`.
- **Study notes:** Validate lifecycle guarantees (single attach/detach) from Wine unixlib runtime; check thread-safety expectations of underlying CT-API lib.

### FILE: `sources/gaming/wine/dlls/ctapi32/unixlib.h`
- **Purpose:** Shared ABI contract between Win32 wrapper and Unix backend.
- **Important symbols/configuration:**
- CT-API types: `IU8`, `IU16`, `IS8`, `IS16`.
- Param structs: `ct_init_params`, `ct_data_params`, `ct_close_params`.
- Function ID enum `ctapi_funcs`:
- `unix_attach`, `unix_detach`, `unix_ct_init`, `unix_ct_data`, `unix_ct_close`, `unix_funcs_count`.
- **Dependencies:** Wine headers (`windef.h`, `winbase.h`, `winternl.h`, `wine/unixlib.h`).
- **Integration role:** Defines argument marshalling layout and function index ordering used by both `ctapi32.c` and `unixlib.c`.
- **Risks:** Any struct or enum change requires synchronized updates on both sides; order mismatch breaks dispatch.
- **Study notes:** Treat this as the canonical wire contract; verify WOW64 thunking still matches struct layout/alignment assumptions.

