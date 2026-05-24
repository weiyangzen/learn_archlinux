# Research: sources/gaming/wine/dlls/mswsock/mswsock.spec

Source group: `group-019195-159361b94286`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mswsock/Makefile.in`
- **Purpose**: Build definition for Wine’s `mswsock.dll` shim module.
- **Important symbols/config**:
  - `MODULE = mswsock.dll`
  - `IMPORTLIB = mswsock`
  - `IMPORTS = ws2_32` (hard dependency on Winsock core DLL)
  - `VER_PRODUCTVERSION = 4,0,0,0`
  - Single source unit: `mswsock.c`
- **Dependencies**: Links against `ws2_32`; no other module-level imports declared.
- **Integration role**: Declares this DLL as a thin compatibility layer, likely exporting legacy/extension Winsock APIs while delegating core behavior to `ws2_32`.
- **Risks**:
  - Minimal source list means all behavior concentrated in one C file; missing features become module-wide gaps.
- **Study notes**:
  - Verify whether version/resource metadata (`4,0,0,0`) is relied on by installers/app checks.
  - Correlate with `.spec` exports to confirm ABI surface vs implemented code.

### `sources/gaming/wine/dlls/mswsock/mswsock.c`
- **Purpose**: Implements selected `mswsock` APIs mostly by retrieving and calling Winsock extension function pointers from `ws2_32`.
- **Important symbols/configuration**:
  - Global cached pointers: `acceptex_fn`, `acceptexsockaddrs_fn`, `transmitfile_fn`.
  - Global state flag: `initialised`.
  - `get_fn()` uses `WSAIoctl(..., SIO_GET_EXTENSION_FUNCTION_POINTER, ...)` with GUIDs:
    - `WSAID_ACCEPTEX`
    - `WSAID_GETACCEPTEXSOCKADDRS`
    - `WSAID_TRANSMITFILE`
  - Implemented exports:
    - `AcceptEx` (lazy init + delegate)
    - `GetAcceptExSockaddrs` (delegate if pointer exists)
    - `TransmitFile` (lazy init + delegate)
    - `WSARecvEx` (stub-like: `FIXME`, returns `SOCKET_ERROR`)
- **Dependencies**:
  - Headers: `winsock2.h`, `mswsock.h`, Wine debug infra.
  - Runtime dependency on `ws2_32` extension function support.
- **Integration role**:
  - Acts as adapter layer exposing `mswsock` entry points while reusing lower-level implementation in `ws2_32`.
- **Risks**:
  - **Thread safety**: `initialised` and function pointers are unsynchronized globals.
  - **Initialization coupling**: `GetAcceptExSockaddrs` does not trigger initialization; if called before `AcceptEx/TransmitFile`, it silently does nothing.
  - **Error propagation**: missing pointer returns `FALSE` without explicitly setting `WSAGetLastError` context.
  - **Behavioral gap**: `WSARecvEx` effectively unimplemented; apps using it may fail.
  - **Assumption risk**: comment notes assumption that extension function pointer is socket-invariant.
- **Study notes**:
  - Check Wine tests for call-order expectations around `GetAcceptExSockaddrs`.
  - Confirm native Windows behavior for `WSARecvEx` error codes and whether last-error must be set explicitly.
  - Evaluate whether per-socket/per-provider function-pointer caching is needed.

### `sources/gaming/wine/dlls/mswsock/mswsock.spec`
- **Purpose**: Defines exported `mswsock` DLL ABI: implemented functions, forwards, and stubs.
- **Important symbols/configuration**:
  - Implemented stdcall exports: `AcceptEx`, `GetAcceptExSockaddrs`, `TransmitFile`, `WSARecvEx`.
  - Forwarded exports:
    - `EnumProtocolsA -> ws2_32.WSAEnumProtocolsA`
    - `EnumProtocolsW -> ws2_32.WSAEnumProtocolsW`
  - Large set of `@ stub` exports (name/address/service APIs, RPC-ish utilities, `WSPStartup`, etc.).
- **Dependencies**:
  - Explicit inter-DLL forwarding to `ws2_32`.
- **Integration role**:
  - Preserves expected Windows export surface for loader/app compatibility, even where implementation is missing.
- **Risks**:
  - Stubbed entries can cause runtime feature failures despite successful dynamic linking.
  - ABI appears broad, but effective functionality is narrow; compatibility may depend heavily on app code paths.
- **Study notes**:
  - Prioritize which stubs are hit by real game/network workloads for implementation triage.
  - Cross-check this spec against native `mswsock.dll` export set/version for gaps.

