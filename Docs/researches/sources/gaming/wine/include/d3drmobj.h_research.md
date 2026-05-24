# Research: sources/gaming/wine/include/d3drmobj.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/include/d3drmobj.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/include/d3drmobj.h/chunk-6a389e79c981-00001-of-00002_research.md` |
| 2 | 262144-326703 | `Docs/researches/chunks/sources/gaming/wine/include/d3drmobj.h/chunk-6a389e79c981-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6a389e79c981-00001-of-00002`

## `sources/gaming/wine/include/d3drmobj.h` (chunk `6a389e79c981-00001-of-00002`)

### Purpose
Defines the Direct3D Retained Mode (D3DRM) COM surface for Wine: CLSIDs/IIDs, forward declarations, callback/data structs, and large interface contracts (`IDirect3DRMObject*`, device/viewport/frame/mesh/texture/light/material families).  
This chunk is API-definition heavy and not implementation logic.

### Important symbols and configuration
- GUID blocks:
  - `CLSID_CDirect3DRM*` class IDs.
  - `IID_IDirect3DRM*` interface IDs across v1/v2/v3 generations.
- Core callback typedefs:
  - Lifetime/update/move/texture-load/downsample/validation callbacks (e.g. `D3DRMOBJECTCALLBACK`, `D3DRMUPDATECALLBACK`, `D3DRMDOWNSAMPLECALLBACK`).
- Picking structs:
  - `D3DRMPICKDESC`, `D3DRMPICKDESC2`.
- COM interface declarations + C/C++ call helpers:
  - `DECLARE_INTERFACE_` blocks and dual macro wrappers for `CINTERFACE` vs C++ method syntax.
- Interface versioning pattern:
  - v1/v2/v3 interfaces coexist (notably `Device`, `Viewport`, `Frame`, `MeshBuilder`, `Texture`, `Shadow`, `Face`), preserving legacy signatures while adding newer APIs.

### Dependencies
- Headers: `objbase.h`, `d3drmdef.h`, `d3d.h`.
- External COM/DirectX types heavily referenced:
  - `IUnknown`, `IDirect3D*`, `IDirectDraw*`, `IDirectDrawSurface`, `IDirect3DViewport`, `DDPIXELFORMAT`, `RECT`, `D3D*` enums/types.
- Build-time behavior gates:
  - `__cplusplus`, `CINTERFACE`, `WINE_NO_UNICODE_MACROS`.

### Integration role
- Central ABI contract for D3DRM consumers and Wine’s D3DRM implementation.
- Other source files must match these exact vtable method orders and signatures.
- Supports compatibility layers for old DirectX retained-mode apps by exposing multiple interface generations and conversion paths (`InitFromD3D`, `InitFromD3D2`, `InitFromSurface`, etc.).

### Risks and pitfalls
- High fragility: any signature/order mismatch breaks COM binary compatibility.
- Manual macro wrappers are error-prone; this chunk already shows suspicious helper macro inconsistencies/typos (e.g., malformed argument forwarding and `p)-->AddMesh`-style token issues in some `MeshBuilder*` helper macros). These should be verified against canonical upstream/header continuation.
- Very large duplicated surface area across interface versions increases maintenance drift risk.
- Chunk ends mid-definition (`IDirect3DRMMaterial` macro section), so full interface/macro completeness is not visible here.

### Study notes
- Read this header as three layers:
  1. Identity layer (GUIDs),
  2. Type layer (typedefs/callbacks/structs),
  3. ABI layer (interface vtables + helper macros).
- For implementation tracing, start from a concrete object family (`Device3`, `Frame3`, `MeshBuilder3`, `Texture3`) and follow only that lineage first; cross-version breadth is large.
- When debugging C-call style usage, inspect generated helper macros carefully; wrapper bugs can masquerade as runtime COM failures.

### Chunk 2: `chunk-6a389e79c981-00002-of-00002`

### `sources/gaming/wine/include/d3drmobj.h` (chunk `6a389e79c981-00002-of-00002`)

**Purpose**
- Declares a large set of Direct3DRM COM interfaces and convenience call macros for the later half of the header.
- Focuses on material/animation/visual helper interfaces and typed array containers used by the D3DRM object model.

**Important symbols and configuration**
- COM interface declarations via `DECLARE_INTERFACE_` for:
  - `IDirect3DRMMaterial2`
  - `IDirect3DRMAnimation`, `IDirect3DRMAnimation2`
  - `IDirect3DRMAnimationSet`, `IDirect3DRMAnimationSet2`
  - `IDirect3DRMUserVisual`
  - `IDirect3DRMInterpolator`
  - `IDirect3DRMClippedVisual`
  - Generic/typed arrays: `IDirect3DRMArray` + `Object/Device/Frame/Viewport/Visual/Animation/Picked/Light/Face/Picked2` arrays.
- Dual macro dispatch style controlled by `#if !defined(__cplusplus) || defined(CINTERFACE)`:
  - C-style `lpVtbl` calls.
  - C++ direct virtual method calls.
- Versioned API pattern (`*` vs `*2`) extends capabilities:
  - Example: `Animation2` adds `GetFrame`, key-ID operations, and bulk key access.
  - `AnimationSet2` upgrades callback/frame types and exposes `GetAnimations`.

**Dependencies (as seen in chunk)**
- Relies on many externally defined D3DRM/D3D symbols and forward types:
  - Scalars/structs/enums: `D3DVALUE`, `D3DVECTOR`, `D3DRMQUATERNION`, `D3DRMANIMATIONKEY`, `D3DRMPICKDESC`, `D3DRMPICKDESC2`, `D3DRMANIMATIONOPTIONS`, `D3DRMLOADOPTIONS`, `D3DRMINTERPOLATIONOPTIONS`.
  - Interfaces: `IDirect3DRMObject`, `IDirect3DRMVisual`, `IDirect3DRMFrame`, `IDirect3DRMFrame3`, `IDirect3DRMDevice`, `IDirect3DRMViewport`, `IDirect3DRMLight`, `IDirect3DRMFace`.
  - Callback typedefs: texture/object/user-visual callbacks.
- Standard COM types/macros (`HRESULT`, `REFIID`, `DWORD`, `IUnknown`, `STDMETHOD`, `PURE`).

**Integration role**
- Acts as ABI contract surface between Wine’s D3DRM implementations and callers expecting Windows-compatible COM interfaces.
- Provides call-site compatibility for both C and C++ consumers without changing client code style.
- Typed arrays and `GetElement`/`GetPick` methods support traversal of scene graph outputs (frames, visuals, picks, animations).

**Risks / quirks in this chunk**
- Macro naming inconsistency: `IDirect3DRMviewportArray_GetElement` (lowercase `v`) appears in the C++ branch, likely a typo and potential source of compile/use confusion.
- Heavy macro indirection can hide signature mismatches and complicate debugging.
- Interface version splits (`Animation` vs `Animation2`, `AnimationSet` vs `AnimationSet2`) increase risk of incorrect type pairing (`Frame` vs `Frame3`, callback variants).
- As header-only declarations, behavioral guarantees (ownership, refcount transfer, error handling) are not explicit here.

**Study notes**
- Map inheritance first: most interfaces derive from `IDirect3DRMObject`; arrays derive from `IDirect3DRMArray`.
- Track “v2” deltas explicitly when reviewing implementations/tests; they are additive and type-shifted.
- For interop debugging, verify both macro paths (CINTERFACE on/off) and confirm method name parity.
- Cross-check this chunk against implementation files for:
  - refcount semantics on out-params (`GetElement`, `GetFrame`, `GetAnimations`);
  - keyframe APIs (`AddKey/ModifyKey/GetKeys`) and time/index interpolation behavior.
