# Research: sources/gaming/wine/dlls/httpapi/httpapi_main.c

Source group: `group-018883-e137fdd398d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/httpapi/Makefile.in`
- **Purpose**: Build definition for Wine’s `httpapi.dll` shim.
- **Important configuration/symbols**:
  - `MODULE = httpapi.dll`
  - `IMPORTLIB = httpapi` (exports import library for linkers)
  - `IMPORTS = advapi32` (service-control APIs used by implementation)
  - Single compilation unit: `httpapi_main.c`
- **Dependencies**: `advapi32` is required (not optional) because `HttpInitialize()` starts the HTTP service via SCM calls.
- **Integration role**: Minimal build wiring; all runtime behavior is centralized in one source file.
- **Risks**: Single-source design increases coupling; missing per-feature source split makes partial implementation harder to isolate/test.
- **Study notes**: Pair this file with `httpapi.spec` to map build output to exported ABI coverage.

### `sources/gaming/wine/dlls/httpapi/httpapi.spec`
- **Purpose**: Defines exported `httpapi` ABI surface and calling conventions.
- **Important symbols/configuration**:
  - Mix of `@ stdcall ...` and `@ stub ...` entries.
  - Implemented-looking exports include core queue/session/url APIs (`HttpInitialize`, `HttpCreateRequestQueue`, `HttpReceiveHttpRequest`, `HttpSendHttpResponse`, etc.).
  - Many advanced APIs are explicitly stubbed (`HttpAddFragmentToCache`, `HttpControlService`, `HttpShutdownRequestQueue`, etc.).
- **Dependencies**: Export layer depends on function bodies in `httpapi_main.c`; stubs resolve to Wine’s standard stub behavior.
- **Integration role**: Contract boundary for Windows compatibility; controls what apps can dynamically link and call.
- **Risks**:
  - Broad ABI advertised, but partial semantics (stubs + no-op behavior) can cause app logic to “succeed” while features are absent.
  - Compatibility pitfalls if apps rely on unimplemented service/query/property flows.
- **Study notes**: Cross-check each `stdcall` here against real behavior/return codes in `httpapi_main.c`; stubs are not the only incomplete paths (some non-stub functions also degrade behavior).

### `sources/gaming/wine/dlls/httpapi/httpapi_main.c`
- **Purpose**: Partial implementation of Windows HTTP Server API on Wine, mostly as a bridge to `\Device\Http\ReqQueue` IOCTLs plus local session/group bookkeeping.
- **Important symbols/configuration**:
  - Initialization: `HttpInitialize()` starts SCM service `http` via `OpenSCManagerW/OpenServiceW/StartServiceW`.
  - Queue handles: `HttpCreateHttpHandle()` and `HttpCreateRequestQueue()` open `\\Device\\Http\\ReqQueue` via `NtCreateFile`.
  - IOCTL path helpers: `add_url()`, `remove_url()`, `HttpReceiveHttpRequest()`, `HttpReceiveRequestEntityBody()`, `HttpSendHttpResponse()`, `HttpSendResponseEntityBody()`.
  - In-memory object model:
    - `struct server_session`, global `server_sessions` list.
    - `struct url_group`, global `url_groups` list.
    - IDs are raw pointer-casts (`ULONG_PTR`) rather than kernel/object handles.
  - Response formatting: manual HTTP header/body assembly, auto Date header generation (`format_date`).
- **Dependencies**:
  - Wine/NT internals: `winternl.h`, `NtCreateFile`, `RtlNtStatusToDosError`.
  - Windows APIs: `DeviceIoControl`, overlapped I/O, service-control functions.
  - Wine headers/macros: `wine/http.h`, list/debug utilities.
- **Integration role**:
  - Serves as compatibility layer so Windows HTTPAPI consumers can run against Wine’s HTTP device backend.
  - Couples user-mode HTTPAPI calls to Wine server/device IOCTL contract.
- **Risks**:
  - **Null-deref bugs**: `HttpSetUrlGroupProperty`, `HttpAddUrlToUrlGroup`, `HttpRemoveUrlFromUrlGroup` dereference `group` without validating `get_url_group(id)` result.
  - **Memory leak**: `HttpCloseUrlGroup()` frees group but not `group->url`.
  - **Semantic gaps masked as success**: several APIs return success/no-op (`HttpTerminate`, `HttpSetServiceConfiguration`, etc.), which may mislead callers.
  - **Encoding risk**: URL wide->`CP_ACP` conversion may lose non-ASCII fidelity.
  - **Protocol construction fragility**: manual `sprintf`/length accounting in response builder; potential integer/size edge cases on large bodies/headers.
  - **Concurrency/thread-safety**: global lists have no locking.
  - **Feature limitations**: only one URL per group; only `HttpDataChunkFromMemory` supported.
- **Study notes**:
  - Verify IOCTL structure/layout compatibility in `wine/http.h`.
  - Compare return-code behavior to native Windows for non-happy paths (invalid IDs, async semantics, property validation).
  - Inspect tests (if any) under Wine’s HTTPAPI test directories to see intended compatibility envelope.

