# Research: sources/gaming/wine/include/d2d1effectauthor.idl

Source group: `group-019917-bc21bf8b3326`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/cvconst.h`
- **Purpose:** Central constant table for Microsoft CodeView/DIA debug metadata used by Wine debug/parsing code.
- **Important symbols/config:** `SymTagEnum`, `BasicType`, `UdtKind`, `LocationType`, `DataKind`, giant `CV_HREG_e` register map across many CPU families, plus `CV_call_e`, `CV_CFL_LANG`, `CV_CPU_TYPE_e`.
- **Dependencies:** Pure enum/typedef header (no imports shown); consumers must share exact numeric values.
- **Integration role:** Bridges PDB/CodeView records to Wine internal symbol/type/register representations.
- **Risks:** ABI/semantic break if any enum value drifts from Microsoft definitions; mixed aliasing (`CV_AMD64_*` mapped to x86 constants) and Wine-specific extensions (e.g., ARM64 `PC`/`PSTATE`) require careful handling.
- **Study notes:** Treat this as protocol data, not “normal enums”; verify value parity when updating for new architectures/tags.

### `sources/gaming/wine/include/cvttyp.idl`
- **Purpose:** Declares OLE DB `IConvertType` COM interface for type-conversion capability queries.
- **Important symbols/config:** `DBCONVERTFLAGS` plus split flag enums (`DBCONVERTFLAGSENUM`, `DBCONVERTFLAGSENUM20`); `CanConvert` (local) and `RemoteCanConvert` (`call_as`) with `IErrorInfo **`.
- **Dependencies:** `IUnknown`, `DBTYPE`, `IErrorInfo`; MIDL/WIDL RPC attributes.
- **Integration role:** Contract layer for providers/consumers checking conversion support.
- **Risks:** Local/remote signature divergence mistakes can break marshaling behavior.
- **Study notes:** Compare with other OLE DB IDL for pattern consistency (`[local]` + `Remote*` stub pattern).

### `sources/gaming/wine/include/d2d1.idl`
- **Purpose:** Base Direct2D v1 API surface (types, enums, structs, interfaces, factory helpers).
- **Important symbols/config:** Core interfaces (`ID2D1Factory`, `ID2D1RenderTarget`, geometry/brush/image hierarchy), render/state structs, creation APIs (`D2D1CreateFactory`, matrix helpers), many `*_FORCE_DWORD` enums.
- **Dependencies:** Imports `unknwn.idl`, `dcommon.idl`, `d2dbasetypes.h`, `d3d10_1.idl`, `d2derr.h`; references DirectWrite/WIC/DXGI types.
- **Integration role:** Foundational D2D ABI used by higher versioned IDLs and runtime implementations.
- **Risks:** Numeric enum mismatch or struct layout drift breaks binary compatibility; `cpp_quote`/macro interactions (`DrawText` undef) can create include-order sensitivity.
- **Study notes:** Track inheritance chains (`ID2D1Resource` -> render resources) and factory/render-target split; later `d2d1_x.idl` files layer on this.

### `sources/gaming/wine/include/d2d1_1.idl`
- **Purpose:** Direct2D 1.1 extension layer (device/device-context model, effects/properties pipeline).
- **Important symbols/config:** `ID2D1DeviceContext`, `ID2D1Device`, `ID2D1Factory1`, `ID2D1CommandList/Sink`, `ID2D1Effect`, `ID2D1Properties`, bitmap/gradient/color-context v1 structs/options.
- **Dependencies:** Imports `d2d1.idl`, `d2d1effects.idl`; uses DXGI/WIC/DirectWrite and forward-declared `D2D1_PROPERTY_BINDING`.
- **Integration role:** Moves from render-target-centric API to device-context + effect graph model; base for 1.2+ APIs.
- **Risks:** Property system is type-erased (`BYTE*` + enum type tags), so caller/callee type mismatch is a common failure source.
- **Study notes:** Focus on effect registration path (`RegisterEffectFrom*`) and command streaming contracts for replay/printing.

### `sources/gaming/wine/include/d2d1_2.idl`
- **Purpose:** Direct2D 1.2 incremental additions.
- **Important symbols/config:** `D2D1_RENDERING_PRIORITY`, `ID2D1GeometryRealization`, `ID2D1DeviceContext1`, `ID2D1Device1`, `ID2D1Factory2`, `ID2D1CommandSink1`, `D2D1ComputeMaximumScaleFactor()`.
- **Dependencies:** Imports `d2d1_1.idl`, `d2d1effects_1.idl`.
- **Integration role:** Adds geometry realization and minor API extensions without replacing the core model.
- **Risks:** Versioned interface querying (`QueryInterface` to `*1`) must be correct to avoid feature probing bugs.
- **Study notes:** This file is small but pivotal for performance-oriented geometry realization paths.

### `sources/gaming/wine/include/d2d1_3.idl`
- **Purpose:** Direct2D 1.3+ expansion (ink, gradient mesh, sprite batch, SVG/color glyphs, advanced color contexts).
- **Important symbols/config:** Long interface ladder (`ID2D1DeviceContext2..7`, `ID2D1Device2..7`, `ID2D1Factory3..8`, `ID2D1CommandSink2..4`), new resource types (`ID2D1Ink`, `ID2D1GradientMesh`, `ID2D1SpriteBatch`, `ID2D1SvgGlyphStyle`, `ID2D1ColorContext1`), glyph paint support.
- **Dependencies:** Imports `d2d1_2.idl`, `d2d1effects_2.idl`; relies on DirectWrite glyph/image formats and DXGI color space enums.
- **Integration role:** Defines modern D2D capabilities while preserving COM versioned inheritance.
- **Risks:** Many optional pointers/default params increase edge cases; interface-version confusion is easy in runtime probing paths.
- **Study notes:** Map feature introduction by interface generation (`DeviceContext4` for SVG glyph APIs, `7` for paint glyph) to simplify compatibility checks.

### `sources/gaming/wine/include/d2d1effectauthor.idl`
- **Purpose:** Authoring/runtime contracts for custom Direct2D effects and transform graphs.
- **Important symbols/config:** Property callback typedefs (`PD2D1_PROPERTY_SET_FUNCTION` / `GET`), `D2D1_PROPERTY_BINDING`, transform interfaces (`ID2D1Transform*`), shader/resource setup interfaces (`ID2D1DrawInfo`, `ID2D1ComputeInfo`, `ID2D1EffectContext`, `ID2D1EffectImpl`).
- **Dependencies:** Imports `d2d1_1.idl`; consumes D3D feature levels, DXGI formats, WIC color context types.
- **Integration role:** Backend/plugin contract for effect registration and execution graph assembly.
- **Risks:** Graph wiring and rectangle mapping methods are correctness-critical; subtle mistakes cause rendering artifacts or invalid region propagation.
- **Study notes:** Understand lifecycle: register effect -> `Initialize()` with context/graph -> `PrepareForRender()` on change notifications.

### `sources/gaming/wine/include/d2d1effects.idl`
- **Purpose:** Built-in D2D effect CLSIDs plus property enums for effect parameter indexing.
- **Important symbols/config:** Many `DEFINE_GUID(CLSID_D2D1...)` entries and effect-specific enums (`D2D1_BLEND_MODE`, blur/shadow/scale/etc property enums).
- **Dependencies:** No imports shown; consumed by `d2d1_1.idl` and effect users.
- **Integration role:** Canonical identifiers and property IDs used with `CreateEffect()` + property set/get APIs.
- **Risks:** Wrong enum/property ID mapping yields silent misconfiguration (properties set on wrong slot/type).
- **Study notes:** Treat as stable registry metadata; pair each `*_PROP` enum with corresponding CLSID when auditing effect code.

### `sources/gaming/wine/include/d2d1effects_1.idl`
- **Purpose:** First extension set for built-in effects metadata.
- **Important symbols/config:** `CLSID_D2D1YCbCr`, `D2D1_YCBCR_PROP`, chroma subsampling/interpolation enums.
- **Dependencies:** Imports `d2d1effects.idl`.
- **Integration role:** Extends effect catalog without altering base definitions.
- **Risks:** Video color-conversion defaults (`AUTO`) may vary by implementation expectations.
- **Study notes:** Useful anchor for media/video paths using YCbCr inputs.

### `sources/gaming/wine/include/d2d1effects_2.idl`
- **Purpose:** Second extension set for built-in effects metadata.
- **Important symbols/config:** `CLSID_D2D1Grayscale`, `CLSID_D2D1HighlightsShadows`, related property/input-gamma enums.
- **Dependencies:** Imports `d2d1effects_1.idl`.
- **Integration role:** Adds newer effect IDs and parameter indexes for higher D2D versions.
- **Risks:** Property enum values are API contract; any mismatch breaks effect tuning logic.
- **Study notes:** Small file; mainly a compatibility/version-gating reference.

### `sources/gaming/wine/include/d2dbasetypes.h`
- **Purpose:** Minimal base POD types shared by D2D headers.
- **Important symbols/config:** `D3DCOLORVALUE` guard, aliases/structs (`D2D_COLOR_F`, `D2D_SIZE_F`, `D2D_POINT_2U`, `D2D_RECT_U`).
- **Dependencies:** Requires Windows integer types (`UINT32`).
- **Integration role:** Low-level type substrate imported by `d2d1.idl`.
- **Risks:** Packing/layout assumptions must remain standard C ABI.
- **Study notes:** Keep this header lean; changes ripple through many D2D structs.

### `sources/gaming/wine/include/d2derr.h`
- **Purpose:** Direct2D-related HRESULT convenience macros.
- **Important symbols/config:** `D2DERR_FILE_NOT_FOUND`, `D2DERR_INSUFFICIENT_BUFFER`, `D2DERR_UNSUPPORTED_PIXEL_FORMAT`.
- **Dependencies:** Windows error macros/constants (`HRESULT_FROM_WIN32`, `ERROR_*`, `WINCODEC_ERR_*`).
- **Integration role:** Harmonizes common error returns in D2D-facing code.
- **Risks:** Alias-only mapping; if upstream constants change, semantic expectations may shift.
- **Study notes:** Tiny compatibility shim, not a full D2D error catalog.

### `sources/gaming/wine/include/d3d.h`
- **Purpose:** Legacy Direct3D (pre-D3D8 era) COM API declarations for versions 1/2/3/7.
- **Important symbols/config:** Massive GUID set (`IID_IDirect3D*`, device classes), error code macros (`D3DERR_*`), flags, COM interface declarations (`IDirect3D*`, devices, materials, viewports, textures, vertex buffers), C vs C++ invocation macros.
- **Dependencies:** Includes `objbase.h`, `d3dtypes.h`, `d3dcaps.h`; ties strongly to DirectDraw surface interfaces/types.
- **Integration role:** ABI definition used by Wine’s legacy D3D/DirectDraw compatibility layers and old game binaries.
- **Risks:** Extremely ABI-sensitive header: method order, signatures, and macro behavior must remain exact; dual C/C++ macro blocks can hide calling mistakes.
- **Study notes:** Study by interface generation (v1->v7) to track API evolution; callback/macro-heavy style is typical of old COM-era SDK headers.

