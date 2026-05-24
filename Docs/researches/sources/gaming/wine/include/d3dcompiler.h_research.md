# Research: sources/gaming/wine/include/d3dcompiler.h

Source group: `group-019923-d8dcae201d7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/d3d9types.h`
- **Purpose:** Primary Direct3D 9/9Ex type-and-constant contract (render states, formats, shader token encoding, resource descriptors, capability-facing enums/structs).
- **Important symbols/config:** `D3DUSAGE_*`, `D3DFVF_*`, `D3DDECL*`, `D3DSIO_*` opcode enum, shader token masks (`D3DSP_*`, `D3DSI_*`), `D3DFORMAT`, `D3DPRESENT_PARAMETERS`, `D3DVERTEXELEMENT9`, many `D3D*9` structs.
- **Dependencies:** Windows base types (`DWORD`, `GUID`, `HWND`, `LARGE_INTEGER`), Wine ABI macro `__MSABI_LONG`, conditional `D3D_DISABLE_9EX`, i386 packing pragmas.
- **Integration role:** Shared ABI surface for Wine’s d3d9 runtime, shader parsing/reflection, and app-facing headers.
- **Risks:** Duplicate macro definitions (`D3DCLIPPLANE*`, `D3DDP_MAXTEXCOORD`) and overlap with older headers can cause subtle include-order or redefinition issues.
- **Study notes:** Treat this as the canonical numeric mapping layer; verify binary token fields carefully when debugging shader decoding.

## `sources/gaming/wine/include/d3dcaps.h`
- **Purpose:** Legacy Direct3D capability descriptors (pre-D3D8 era focus, plus DX7-era `D3DDEVICEDESC7`).
- **Important symbols/config:** `D3DPRIMCAPS`, `D3DDEVICEDESC`, `D3DDEVICEDESC7`, `D3DDEVCAPS_*`, `D3DTEXOPCAPS_*`, enum callback typedefs.
- **Dependencies:** `<ddraw.h>` for DirectDraw/Direct3D shared primitives and types.
- **Integration role:** Used during old-device enumeration/matching and capability reporting paths.
- **Risks:** Capability bitfields are historically fragmented; mixing with newer D3D9+ capability models can mislead feature checks.
- **Study notes:** Map each bitset to its generation (DX5/6/7) before using in compatibility analysis.

## `sources/gaming/wine/include/d3dcommon.idl`
- **Purpose:** IDL source for shared modern D3D interfaces/enums (D3D10/11/12 common layer).
- **Important symbols/config:** `ID3D10Blob` / `ID3DBlob`, `ID3DInclude`, `ID3DDestructionNotifier`, `D3D_FEATURE_LEVEL`, shader reflection enums (`D3D_SHADER_VARIABLE_*`, `D3D_NAME`, `D3D_SRV_DIMENSION`, etc.).
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, COM IDL codegen pipeline; `cpp_quote` constants and GUID export.
- **Integration role:** Generates ABI-consistent headers/stubs for compiler, reflection, and runtime interop.
- **Risks:** Enum aliasing across D3D10/11/12 requires strict numeric parity; IDL drift breaks binary compatibility.
- **Study notes:** When tracing reflection behavior, start from these enums before inspecting implementation.

## `sources/gaming/wine/include/d3dcompiler.h`
- **Purpose:** Public API contract for shader compile/preprocess/disassemble/reflect/blob operations.
- **Important symbols/config:** `D3DCOMPILE_*` flags, `D3D_BLOB_PART`, `D3DCOMPILER_STRIP_FLAGS`, `D3DCompile*`, `D3DDisassemble`, `D3DReflect`, `D3DCreateBlob`.
- **Dependencies:** `d3d11shader.h`, `d3d12shader.h`, types from `d3dcommon`; DLL name macros (`d3dcompiler_47.dll`).
- **Integration role:** Front door for HLSL toolchain usage by apps and higher-level Wine components.
- **Risks:** Flag combinations (optimization/debug/root-signature flags) are easy to misuse and can change emitted bytecode/metadata.
- **Study notes:** Keep compile flags and blob-part extraction paths paired in tests to catch regression in metadata handling.

## `sources/gaming/wine/include/d3dhal.h`
- **Purpose:** Direct3D HAL driver interface definitions (mainly DX7-era kernel/user callback contract style).
- **Important symbols/config:** `D3DHAL_CALLBACKS*`, context/render/texture callback typedefs, `D3DHAL_DRAWPRIMITIVES2DATA`, `D3DHAL_DP2OPERATION` and DP2 command payload structs.
- **Dependencies:** `<d3d.h>` and underlying DirectDraw internal types (`LPDDRAWI_*`).
- **Integration role:** Bridges runtime command streams to driver/HAL implementations in legacy paths.
- **Risks:** Struct layout/union interpretation is ABI-critical; wrong packing or wrong command parsing corrupts command streams.
- **Study notes:** DP2 command decoding order and `dw*Offset/Length` fields are key when investigating legacy rendering failures.

## `sources/gaming/wine/include/d3dkmdt.h`
- **Purpose:** WDDM capability/type definitions for display/kernel-mode thunk metadata.
- **Important symbols/config:** video signal standards, preemption enums/caps, WDDM capability structs (`_1_2` through `_3_1`) with bitfields.
- **Dependencies:** Windows integer types; no heavy include tree here.
- **Integration role:** Capability exchange layer for modern display/graphics stack emulation.
- **Risks:** Bitfield packing and version-specific semantics are easy to mis-handle across compilers/platforms.
- **Study notes:** Track capabilities by WDDM version boundary; don’t assume newer fields exist on older paths.

## `sources/gaming/wine/include/d3drm.h`
- **Purpose:** COM interface declarations for Direct3D Retained Mode (`IDirect3DRM`, `IDirect3DRM2`, `IDirect3DRM3`).
- **Important symbols/config:** CLSID/IIDs, `Direct3DRMCreate`, large vtable method sets for scene/object/device/resource operations, error codes `D3DRMERR_*`.
- **Dependencies:** `ddraw.h`, `d3drmobj.h`, COM macros (`DECLARE_INTERFACE_`, `STDMETHOD`).
- **Integration role:** Exposes legacy retained-mode API surface for old applications.
- **Risks:** Multiple interface versions with similar methods but different signatures increase dispatch/QueryInterface error risk.
- **Study notes:** Verify versioned interface expectations per app (RM1 vs RM2 vs RM3) before debugging behavior.

## `sources/gaming/wine/include/d3drmdef.h`
- **Purpose:** Fundamental data types, flags, math helpers, and utility APIs for Direct3DRM.
- **Important symbols/config:** `D3DRMIMAGE`, `D3DRMVERTEX`, render quality flags, load/save options, animation keys, quaternion/vector helper prototypes.
- **Dependencies:** `<d3dtypes.h>`, standard `stddef.h`.
- **Integration role:** Shared semantic vocabulary used by `d3drm.h` interfaces and implementations.
- **Risks:** Many bitmask-style options and legacy naming aliases can be miscombined; some constants encode compositional arithmetic assumptions.
- **Study notes:** Keep a quick map of option groups (load, meshbuilder, fog, interpolation) to avoid cross-domain flag confusion.

## `sources/gaming/wine/include/d3drmwin.h`
- **Purpose:** Windows-message-aware Direct3DRM device interface (`IDirect3DRMWinDevice`).
- **Important symbols/config:** IID, methods `HandlePaint()` and `HandleActivate()`, inherited `IDirect3DRMObject` management methods.
- **Dependencies:** `d3drm.h`, `ddraw.h`, `d3d.h`.
- **Integration role:** Connects retained-mode rendering device lifecycle to Win32 paint/activation events.
- **Risks:** C++ convenience macro typo inconsistency (`IDirect3DRMwinDevice_Release`) can surprise consumers relying on macros.
- **Study notes:** For UI/render glitches in legacy RM apps, inspect message handling paths around these two methods first.

## `sources/gaming/wine/include/d3dtypes.h`
- **Purpose:** Core legacy Direct3D type system (math primitives, vertices, matrices, render/light/texture state enums, execute-buffer structures).
- **Important symbols/config:** `D3DVECTOR`, `D3DMATRIX`, `D3DTLVERTEX`/`D3DVERTEX`, `D3DRENDERSTATETYPE`, `D3DTEXTURESTAGESTATETYPE`, FVF macros, execute opcodes and command structs.
- **Dependencies:** `windows.h`, `float.h`, `ddraw.h`; optional C++ overloads and `d3dvec.inl`.
- **Integration role:** Base include for many older D3D headers; foundational ABI and numeric constants for DX3–DX7 style APIs.
- **Risks:** Heavy overlap with later headers (`d3d9types.h`) can create ambiguity; C++ overload paths differ from pure C layouts/usages.
- **Study notes:** Separate “legacy execute-buffer pipeline” concepts from “FVF/DrawPrimitive” concepts when reading old code.

## `sources/gaming/wine/include/d3dukmdt.h`
- **Purpose:** User-mode D3D kernel-mode thunk definitions (formats, handles, sync object metadata).
- **Important symbols/config:** `D3DDDIFORMAT` (large enum incl. DXVA and FOURCC), `D3DKMT_HANDLE`, `D3DDDI_SYNCHRONIZATIONOBJECT_*`, signal/wait flags.
- **Dependencies:** Windows scalar types; local `MAKEFOURCC` fallback.
- **Integration role:** Shared contract for user-mode driver/DDI interactions and synchronization object creation/signaling semantics.
- **Risks:** Sync object unions and flags are version-sensitive; wrong type/flag pairing can break fence/mutex semantics.
- **Study notes:** When diagnosing GPU sync deadlocks, validate `Type` + union member + flags tuple first.

## `sources/gaming/wine/include/d3dvec.inl`
- **Purpose:** Inline C++ implementations for `D3DVECTOR` operators and basic vector math.
- **Important symbols/config:** constructors, arithmetic operators, `Magnitude`, `Normalize`, `DotProduct`, `CrossProduct`.
- **Dependencies:** `<math.h>` and `D3DVECTOR` C++ overload mode from `d3dtypes.h`.
- **Integration role:** Header-only math support for C++ consumers of legacy D3D types.
- **Risks:** `Normalize()` divides by magnitude without zero-vector guard; potential NaN/inf propagation.
- **Study notes:** Cross-product comment flags handedness uncertainty; verify coordinate convention per call site.

## `sources/gaming/wine/include/d3dx10.h`
- **Purpose:** Umbrella header for D3DX10 utility stack.
- **Important symbols/config:** sentinel defaults (`D3DX10_DEFAULT`, `D3DX10_FROM_FILE`), aggregate includes (`d3dx10math/core/tex/mesh/async`), D3DX10-specific error codes.
- **Dependencies:** `d3d10.h` plus D3DX10 component headers.
- **Integration role:** Single include point for applications using D3DX10 helper APIs.
- **Risks:** D3DX is legacy/deprecated in modern D3D workflows; compatibility layers must preserve historical HRESULT behavior.
- **Study notes:** Useful as a map of which submodules are expected in a full D3DX10 surface.

## `sources/gaming/wine/include/d3dx10async.h`
- **Purpose:** Async D3DX10 API declarations for shader/effect compilation/loading and resource/data loader helpers.
- **Important symbols/config:** `D3DX10CompileFromMemory`, `D3DX10CreateEffect*` variants, async loader/processor creation APIs with `ID3DX10ThreadPump`.
- **Dependencies:** `d3dx10.h`, D3D10 effect/include/blob interfaces.
- **Integration role:** Declares non-blocking build/load paths used by tools and apps that pipeline compile/loading work.
- **Risks:** APIs return both immediate `HRESULT` and optional async completion `HRESULT*`; callers can mishandle dual-status semantics.
- **Study notes:** Distinguish file/resource/memory entry points and ANSI/Wide variants when tracing call chains.

