# Research: sources/gaming/wine/include/d3d8types.h

Source group: `group-019922-61413b26c964`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/d3d8caps.h`
- **Purpose:** Defines Direct3D 8 capability bitmasks and the `D3DCAPS8` hardware capability struct used by device enumeration/query paths.
- **Important symbols/configuration:** Large flag sets (`D3DDEVCAPS_*`, `D3DPRASTERCAPS_*`, `D3DPTEXTURECAPS_*`, `D3DTEXOPCAPS_*`, etc.); presentation interval flags; `D3DCAPS8` field layout; `#pragma pack(push,4)` on `__i386__`.
- **Dependencies:** Uses Win32-style scalar types (`DWORD`, `UINT`, `float`) and `D3DDEVTYPE` (from D3D type headers). Some flags use `__MSABI_LONG`, so ABI macro definitions must be present.
- **Integration role:** Contract header for `GetDeviceCaps`-style reporting in D3D8-compatible implementations. Consumers treat these constants as wire/API values.
- **Risks:** Any bit/value mismatch or struct layout drift breaks app compatibility; mixed use of raw literals vs `__MSABI_LONG` can cause subtle ABI/sign issues across compilers/platforms.
- **Study notes:** Compare one-to-one with native d3d8 headers and validate binary size/offsets of `D3DCAPS8` on 32/64-bit builds.

## `sources/gaming/wine/include/d3d8types.h`
- **Purpose:** Core D3D8 type universe: enums, render/state constants, shader token encoding macros, and runtime structs.
- **Important symbols/configuration:**  
  `D3DFORMAT`, `D3DRENDERSTATETYPE`, `D3DTRANSFORMSTATETYPE`, `D3DTEXTURESTAGESTATETYPE`; FVF macros; shader token macros (`D3DVSD_*`, `D3DSIO_*`, swizzle/modifier masks); structs like `D3DPRESENT_PARAMETERS`, `D3DLIGHT8`, `D3DMATRIX`, descriptors for buffers/surfaces/volumes.
- **Dependencies:** Win32 types (`HWND`, `GUID`, `LARGE_INTEGER`, `BOOL`, etc.); `__MSABI_LONG`; packing pragma on i386.
- **Integration role:** Shared ABI header used by D3D8 API declarations and implementation internals for parameter/return type correctness.
- **Risks:** Shader token/mask constants are extremely brittle; incorrect shifts/masks produce invalid bytecode interpretation. Enum numeric values must remain exact for binary compatibility.
- **Study notes:** Focus on token-building macros and state/format enums first; these are frequent compatibility failure points in legacy game paths.

## `sources/gaming/wine/include/d3d9.h`
- **Purpose:** Main D3D9 COM API header: GUIDs, interfaces, method signatures, helper call macros (C/C++), errors, creation flags, and exported entry points.
- **Important symbols/configuration:**  
  `D3D_SDK_VERSION`, `D3DCREATE_*`, `D3DERR_*`; interfaces `IDirect3D9`, `IDirect3DDevice9`, resource/texture/buffer/swapchain/query interfaces; optional 9Ex interfaces gated by `#if !defined(D3D_DISABLE_9EX)`; exports `Direct3DCreate9()` / `Direct3DCreate9Ex()`.
- **Dependencies:** Includes `objbase.h`, `windows.h`, `d3d9types.h`, `d3d9caps.h`; relies on COM macros (`DECLARE_INTERFACE_IID_`, `STDMETHOD`, `DEFINE_GUID`).
- **Integration role:** Primary external contract for any D3D9 client binary; implementation must match these vtable orders and signatures exactly.
- **Risks:** COM ABI is unforgiving: wrong method order/signature breaks everything. The C macro wrappers duplicate many signatures, so copy/paste inconsistencies are a maintenance hazard. 9Ex conditional compilation can cause feature drift between builds.
- **Study notes:** Validate interface inheritance chains (`Resource9 -> Surface9/Buffer9`, `Device9Ex -> Device9`) and confirm IID/method parity with Microsoft headers.

## `sources/gaming/wine/include/d3d9caps.h`
- **Purpose:** D3D9 capability definitions and `D3DCAPS9` struct, including DX9-era shader/decl/MRT capability extensions and optional 9Ex overlay/content-protection caps.
- **Important symbols/configuration:**  
  Expanded caps families (`D3DDEVCAPS2_*`, `D3DPMISCCAPS_*`, `D3DDTCAPS_*`, `D3DVS20*`, `D3DPS20*`); `D3DVSHADERCAPS2_0`, `D3DPSHADERCAPS2_0`; `D3DCAPS9` extended tail fields; 9Ex-only overlay/content-protection GUIDs and structs.
- **Dependencies:** Depends on D3D type enums (`D3DDEVTYPE`) and Win32/GUID scalar types; heavy `__MSABI_LONG` usage; i386 packing pragma.
- **Integration role:** Capability-reporting schema consumed by runtime feature checks and app fallback logic; also informs shader/path selection.
- **Risks:** Struct field order/size errors in `D3DCAPS9` are high impact; wrong capability bits can trigger unsupported render paths or disable valid ones. Conditional 9Ex caps must align with `D3D_DISABLE_9EX` behavior in `d3d9.h`.
- **Study notes:** Map which flags are pure legacy carryover vs DX9 additions; verify consistency with `IDirect3D9::GetDeviceCaps` expectations.

## `sources/gaming/wine/include/d3d9on12.idl`
- **Purpose:** IDL contract for D3D9-on-D3D12 interop/bridge interfaces and creation API.
- **Important symbols/configuration:**  
  `MAX_D3D9ON12_QUEUES` (2); `D3D9ON12_ARGS` (enable flag, D3D12 device/queues, queue count, node mask); `PFN_Direct3DCreate9On12`; exported `Direct3DCreate9On12`; `IDirect3DDevice9On12` methods: `GetD3D12Device`, `UnwrapUnderlyingResource`, `ReturnUnderlyingResource`.
- **Dependencies:** `cpp_quote("#include <d3d9.h>")` and `import "d3d12.idl"`; references `IDirect3DResource9`, `ID3D12CommandQueue`, `ID3D12Fence`, `IUnknown`.
- **Integration role:** Defines the ABI boundary for apps/components that want D3D9 API surface backed by D3D12 resources/queues.
- **Risks:** Ownership/lifetime synchronization is critical (`Unwrap`/`Return` with fence arrays). Queue-count and node-mask misuse can cause cross-adapter or sync bugs. ABI stability depends on exact IDL-generated signatures.
- **Study notes:** Trace expected resource state/fence flow around `UnwrapUnderlyingResource` and `ReturnUnderlyingResource`; this is the key correctness surface for interop.

