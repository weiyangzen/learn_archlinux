# Research: sources/gaming/wine/dlls/odbc32/odbc32.spec

Source group: `group-019275-a0e55524e4db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/odbc32/Makefile.in`

- **Purpose**: Build definition for Wine’s `odbc32` module, producing both the PE-side DLL (`odbc32.dll`) and Unix-side companion (`odbc32.so`).
- **Important symbols/configuration**:
  - `MODULE = odbc32.dll`, `UNIXLIB = odbc32.so`, `IMPORTLIB = odbc32`
  - `IMPORTS = advapi32` indicates Win32 dependency for security/registry/token-related APIs used by the DLL side.
  - `SOURCES = proxyodbc.c unixlib.c` splits Windows-facing proxy logic and Unix driver-manager bridge.
  - Version metadata (`VER_FILEDESCRIPTION_STR`, `VER_PRODUCTVERSION`) ties into Windows version resources.
- **Dependencies**: Wine build system conventions (`Makefile.in` fields), `advapi32`, and the two source translation units.
- **Integration role**: Entry point for how this component is wired into Wine’s dual-ABI architecture (Win32 export DLL + Unix helper library).
- **Risks**:
  - Any mismatch between listed sources and actual exported unixlib ABI can break runtime dispatch.
  - Version/resource drift can confuse app compatibility checks.
- **Study notes**: Use this file as the authoritative map for module composition before tracing behavior in `proxyodbc.c`/`unixlib.c`.

---

## `sources/gaming/wine/dlls/odbc32/odbc32.spec`

- **Purpose**: Defines exported `odbc32.dll` entrypoints, calling conventions, ordinals, and stub status.
- **Important symbols/configuration**:
  - Large export surface covering ODBC 2.x/3.x APIs (`SQLAllocHandle`, `SQLConnect`, `SQLGetDiagRec`, etc.).
  - Separate ANSI/Unicode forms (`...A`, `...W`) with selective aliasing (e.g., `SQLDriverConnectA -> SQLDriverConnect`, `SQLGetDiagRecA -> SQLGetDiagRec`).
  - Many exports are explicit `stub`, documenting intentionally unimplemented behavior.
  - Includes non-ODBC helper/internal names (e.g., perf/trace/internal connect functions) as stubs.
- **Dependencies**: Must stay aligned with implementation in `proxyodbc.c` + unixlib dispatch tables and any ABI expectations from native apps.
- **Integration role**: Contract surface seen by Windows applications; this file governs loader-visible compatibility.
- **Risks**:
  - Ordinal/signature drift is high-impact ABI breakage.
  - Stubbed APIs can cause runtime feature gaps even when function lookup succeeds.
  - Alias choices can hide ANSI-specific behavior differences.
- **Study notes**: For bug triage, first check whether failing API is stubbed here vs implemented and forwarded.

---

## `sources/gaming/wine/dlls/odbc32/unixlib.c`

- **Purpose**: Unix-side ODBC bridge: dynamically loads host ODBC driver manager (`libodbc` or env-selected SONAME), resolves function pointers, forwards calls, and mirrors selected ODBC metadata into Wine registry.
- **Important symbols/configuration**:
  - `load_odbc()`:
    - Uses `LIB_ODBC_DRIVER_MANAGER` env var fallback to `SONAME_LIBODBC`.
    - `dlopen` + `dlsym` for a very large API set; any missing symbol aborts load with `STATUS_DLL_NOT_FOUND`.
  - Registry replication path:
    - `replicate_to_registry()`, `replicate_odbcinst_to_registry()`, `replicate_odbc_to_registry()`
    - Writes under Wine NT paths equivalent to `HKLM/HKCU\Software\ODBC\...`.
    - Pulls drivers/DSNs via `SQLDriversW`/`SQLDataSourcesW`, stores `Driver` entries.
  - Wrapper layer:
    - `wrap_SQL*` functions marshal `unixlib.h` param structs to loaded `pSQL*` pointers.
    - `__wine_unix_call_funcs[]` dispatch table indexes must match `enum sql_funcs`.
  - WOW64 handling (`#ifdef _WIN64`):
    - `wow64_SQL*` wrappers convert 32-bit pointer fields (`PTR32`) to host pointers.
    - `__wine_unix_call_wow64_funcs[]` provides 32->64 thunked dispatch.
- **Dependencies**:
  - POSIX dynamic loader (`dlfcn.h`)
  - Wine NT internals (`NtCreateKey`, `NtOpenKey`, `NtQueryValueKey`, token SID APIs)
  - ODBC headers/types (`sql.h`, `sqlext.h`, `sqlucode.h`)
  - `unixlib.h` ABI structs/enums
- **Integration role**:
  - Core runtime backend behind exported `odbc32` APIs.
  - Connects Win32 app calls to native Unix ODBC manager while maintaining Windows-expected registry side effects.
- **Risks**:
  - **All-or-nothing symbol loading**: one missing function disables the whole module.
  - **ABI lockstep risk**: dispatch array order must match `enum sql_funcs`; mismatch causes wrong-call corruption.
  - **WOW64 marshalling fragility**: pointer/size truncation bugs can be subtle and high impact.
  - **Registry replication assumptions**: partial replication (not all settings) may diverge from native Windows behavior.
- **Study notes**:
  - For behavior differences, inspect replication logic first (ODBC installer/query APIs often read registry, not driver manager directly).
  - For crashes, verify `load_odbc` success and function pointer completeness before wrapper-level debugging.
  - For 32-bit app issues on 64-bit Wine, focus on `wow64_SQL*` conversions and struct field widths.

---

## `sources/gaming/wine/dlls/odbc32/unixlib.h`

- **Purpose**: Shared unixlib ABI contract and internal object model for ODBC proxying between PE-side code and Unix backend.
- **Important symbols/configuration**:
  - `enum sql_funcs` defines numeric dispatch IDs; must match order of function tables in `unixlib.c`.
  - `SUCCESS()` helper normalizes ODBC success checks (`SQL_SUCCESS` and `SQL_SUCCESS_WITH_INFO`).
  - Extensive `struct SQL* _params` definitions are the serialized call ABI for unix call boundary.
  - Internal handle/object model:
    - `object`, `environment`, `connection`, `statement`, `descriptor`
    - includes hierarchy, locking (`CRITICAL_SECTION`), and parameter binding metadata.
- **Dependencies**:
  - Wine unixlib interface (`wine/unixlib.h`)
  - Wine list primitives (`wine/list.h`)
  - Win32 types (`windef.h`, `winbase.h`) and ODBC typedef expectations.
- **Integration role**:
  - Canonical type/layout spec shared by caller/callee sides; governs marshaling correctness and dispatch integrity.
- **Risks**:
  - Any struct layout/type-size change without synchronized updates in wrappers (especially WOW64) breaks ABI.
  - Enum reordering/additions without matching table updates causes silent misdispatch.
- **Study notes**:
  - Treat this header as ABI-critical; review with binary-compat mindset.
  - When adding APIs, update all three in lockstep: `enum sql_funcs`, param struct, and dispatch arrays/wrappers.

