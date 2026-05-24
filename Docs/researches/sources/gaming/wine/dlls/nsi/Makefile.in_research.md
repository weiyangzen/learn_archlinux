# Research: sources/gaming/wine/dlls/nsi/Makefile.in

Source group: `group-019233-476c0b4131e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/nsi/Makefile.in`
- **Purpose**: Declares Wine build metadata for `nsi.dll` and its import library `nsi`.
- **Important symbols/configuration**:
  - `MODULE = nsi.dll`
  - `IMPORTLIB = nsi`
  - `SOURCES = nsi.c` (single translation unit)
- **Dependencies**: Wine build system conventions (`Makefile.in` variables consumed by Wine’s make infrastructure).
- **Integration role**: Minimal build wiring; all runtime behavior is concentrated in `nsi.c`.
- **Risks**: Single-source module means any ABI or logic issue in `nsi.c` affects the whole DLL.
- **Study notes**: Start here only to confirm module boundaries; functional analysis belongs to `nsi.c` and export mapping in `nsi.spec`.

### `sources/gaming/wine/dlls/nsi/nsi.c`
- **Purpose**: Implements a subset of Windows NSI (Network Store Interface) APIs by forwarding requests to Wine’s NSI proxy device (`\\.\Nsi`) via `DeviceIoControl`.
- **Important symbols/configuration**:
  - Global cached handles: `nsi_device` (sync), `nsi_device_async` (overlapped).
  - `DllMain`: disables thread callbacks; closes cached device handles on detach.
  - `get_nsi_device(async)`: lazy-open + atomic cache (`InterlockedCompareExchangePointer`).
  - Table APIs: `NsiAllocateAndGetTable`, `NsiEnumerateObjectsAllParameters`, `...Ex`, `NsiFreeTable`.
  - Point query APIs: `NsiGetAllParameters`, `...Ex`, `NsiGetParameter`, `...Ex`.
  - Notification APIs: `NsiRequestChangeNotification`, `...Ex`, `NsiCancelChangeNotification`.
  - Wire structs/IOCTL path: `nsiproxy_*` request structures + `IOCTL_NSIPROXY_WINE_*` controls.
- **Dependencies**:
  - Winsock/network headers (`winsock2.h`, `ws2ipdef.h`, `iphlpapi.h`, `netioapi.h`, `netiodef.h`, etc.).
  - Wine internal NSI declarations (`wine/nsi.h`) and debug channel (`wine/debug.h`).
  - Kernel object APIs (`CreateFileW`, `DeviceIoControl`, overlapped I/O, `CancelIoEx`).
- **Integration role**:
  - User-mode compatibility layer exposing Windows NSI entry points.
  - Marshals API args into nsiproxy request buffers; unmarshals returned packed payloads into caller buffers.
  - Bridges networking-management consumers to Wine’s backend NSI implementation.
- **Risks**:
  - `NsiRequestChangeNotificationEx`: `in_size` uses `sizeof(struct nsiproxy_get_parameter)` while allocating `struct nsiproxy_request_notification`; suspicious size coupling.
  - Local `OVERLAPPED overlapped` is not fully zero-initialized before use (only `hEvent` set), which can be fragile for async I/O semantics.
  - In `NsiEnumerateObjectsAllParametersEx`, on `ERROR_MORE_DATA`, copy lengths use updated `params->count` but pointer stepping uses original `in.count`; this mismatch is subtle and worth validating for bounds safety.
  - Numerous `unknown`/`unk` fields passed through with limited semantic validation, so behavior may diverge from native on edge cases.
- **Study notes**:
  - Trace end-to-end by following `IOCTL_NSIPROXY_WINE_*` handlers in Wine server/driver side.
  - Verify native parity for `ERROR_MORE_DATA` and count semantics.
  - Focus tests on async notification lifecycle (request, pending handle return, cancel path).

### `sources/gaming/wine/dlls/nsi/nsi.spec`
- **Purpose**: Defines exported `nsi.dll` ABI surface and calling conventions.
- **Important symbols/configuration**:
  - `@ stdcall` exports mapped to implemented functions in `nsi.c` (enumerate/get/query/free/notification APIs).
  - Many entries are `@ stub` (persistent-data, security, setters, register/deregister notifications, etc.).
- **Dependencies**: Wine spec tooling for generating export tables and thunking.
- **Integration role**:
  - Controls which NSI APIs are available to Windows applications under Wine.
  - Documents current implementation coverage vs unimplemented stubs.
- **Risks**:
  - Stubbed exports can cause runtime feature gaps for apps relying on write/security/persistent NSI operations.
  - ABI is present even when behavior is not, so failures may appear late at runtime.
- **Study notes**:
  - Cross-check each `stdcall` entry against `nsi.c` for behavior completeness.
  - Prioritize stub implementation by observed app call patterns or crash traces.

