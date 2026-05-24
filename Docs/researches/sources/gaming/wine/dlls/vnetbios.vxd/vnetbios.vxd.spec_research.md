# Research: sources/gaming/wine/dlls/vnetbios.vxd/vnetbios.vxd.spec

Source group: `group-019601-26b647fb4b59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/vnetbios.vxd/Makefile.in`

**Purpose**
- Declares the Wine VxD-style module build unit for `vnetbios.vxd`.
- Defines a minimal single-source build (`vnetbios.c`) with one import dependency.

**Important symbols / configuration**
- `MODULE = vnetbios.vxd`: names the produced module.
- `IMPORTS = netapi32`: links against/imports NetAPI/NetBIOS-facing Win32 API surface.
- `SOURCES = vnetbios.c`: only implementation file; no additional helpers/stubs listed.

**Dependencies**
- Build-time/runtime dependency on `netapi32` (needed by `Netbios()` usage in C file).

**Integration role**
- Registers this component into Wine’s DLL/VxD build system as the compatibility layer for legacy `VNETBIOS.VXD` entrypoints.

**Risks**
- Very thin module definition suggests limited functionality; behavior breadth depends almost entirely on `vnetbios.c`.
- Any missing import beyond `netapi32` would surface as link/runtime issues, but none are declared here.

**Study notes**
- Good starting point for scope: confirms this module is intentionally narrow and likely just a dispatch shim.


### `sources/gaming/wine/dlls/vnetbios.vxd/vnetbios.c`

**Purpose**
- Implements `VNETBIOS_DeviceIoControl`, the exported control-entry handler for the VxD.
- Bridges one known IOCTL-like code (`256`) to Win32 `Netbios()` API.

**Important symbols / configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(vxd)`: debug logging channel classification.
- `BOOL WINAPI VNETBIOS_DeviceIoControl(...)`: core/only implementation entrypoint.
- `switch(code)` dispatch:
  - `case 256`: calls `Netbios(lpvInBuffer);` then returns `TRUE`.
  - `default`: emits `FIXME(...): stub` and returns `FALSE`.

**Dependencies**
- Headers: `windef.h`, `winbase.h`, `nb30.h`, `wine/debug.h`.
- Functional dependency: `Netbios()` (from NetBIOS API surface, aligning with `netapi32` import).

**Integration role**
- Acts as a compatibility shim translating legacy VxD control requests into modern API call(s).
- Supports only one control code path; all others explicitly unimplemented.

**Risks**
- `lpvInBuffer` is passed directly to `Netbios()` without local validation/casting checks; relies on caller correctness and downstream API behavior.
- Return path for code `256` ignores `Netbios()` result status and does not set `lpcbBytesReturned`; may diverge from expected DeviceIoControl semantics.
- Async/overlapped parameters are unused; no overlapped behavior support.
- Default path is stubbed, so functional coverage is intentionally incomplete.

**Study notes**
- This is a minimal adapter, not a full VNETBIOS emulation.
- If extending support, likely work areas are: additional control codes, output byte accounting, error propagation, and buffer contract validation.


### `sources/gaming/wine/dlls/vnetbios.vxd/vnetbios.vxd.spec`

**Purpose**
- Declares module export mapping for Wine’s spec-based loader.

**Important symbols / configuration**
- `@ stdcall DeviceIoControl(long ptr long ptr long ptr ptr) VNETBIOS_DeviceIoControl`
  - Exposes ordinal-based `DeviceIoControl` entry with stdcall ABI.
  - Maps exported name/signature to C implementation symbol.

**Dependencies**
- Coupled directly to `VNETBIOS_DeviceIoControl` symbol in `vnetbios.c`.
- ABI/signature must remain synchronized with function prototype.

**Integration role**
- Enables external callers expecting `VNETBIOS.VXD` `DeviceIoControl` export to resolve into this implementation.

**Risks**
- Signature drift between `.spec` and C prototype could cause call/stack corruption on 32-bit stdcall boundaries.
- Only one export indicates limited API surface; consumers requiring more VxD exports will fail.

**Study notes**
- Confirms this module’s public contract is a single entrypoint and that behavior is intentionally constrained to that path.

