# Research: sources/gaming/wine/include/d3dx11core.idl

Source group: `group-019924-cdfcb1f85243`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/d3dx10core.h`
- Purpose: Declares D3DX10 core COM interfaces and factory APIs for font, sprite, async work pump, and D3D10 device helpers.
- Important symbols/configuration: `ID3DX10DataLoader`, `ID3DX10DataProcessor`, `ID3DX10ThreadPump`, `ID3DX10Sprite`, `ID3DX10Font`; structs `D3DX10_SPRITE`, `D3DX10_FONT_DESC[A/W]`; sprite flags (`D3DX10_SPRITE_*`); GUIDs for key interfaces.
- Dependencies: `d3dx10.h`, D3D10/DXGI types, Win32 text/GDI types (`TEXTMETRIC*`, `HDC`, `RECT`, `POINT`), COM ABI macros.
- Integration role: Public ABI contract consumed by Wine D3DX10 implementation and apps; thread pump ties loader/processor pipelines to async texture/shader/resource creation paths.
- Risks: ABI-sensitive declarations; typo-like method name `GetAdjacenctBuffer` appears later in mesh header style; C/C++ dual macro wrappers can hide signature mismatches; lifetime rules for returned objects are implicit.
- Study notes: Compare against native SDK signatures for exact vtable slot/order parity; track where `D3DX10CreateThreadPump` is used with `*hresult` out-params.

### `sources/gaming/wine/include/d3dx10math.h`
- Purpose: Defines lightweight D3DX math/color/vector/matrix types for D3DX10 plus a small API subset.
- Important symbols/configuration: `D3DVECTOR`, `D3DMATRIX`, `D3DXFLOAT16`, `D3DXCOLOR`, `D3DXVECTOR[2-4]`, `D3DXMATRIX`, `D3DX_CPU_OPTIMIZATION`; color ops and `D3DXCpuOptimizations()`.
- Dependencies: `d3dx10.h`, `<math.h>`, C++ operator overload support, shared include guard name `__D3DX9MATH_H__`.
- Integration role: Type compatibility layer across D3DX generations; used by sprite/font/mesh APIs expecting `D3DXMATRIX`/`D3DXVECTOR`.
- Risks: Shared guard with D3DX9 math intentionally prevents double inclusion but can mask version-specific declarations in mixed includes.
- Study notes: Validate whether functions are inline vs exported elsewhere; check conversion behavior for `D3DXFLOAT16` and CPU optimization flag effect in Wine runtime.

### `sources/gaming/wine/include/d3dx10mesh.h`
- Purpose: Declares D3DX10 mesh abstraction (`ID3DX10Mesh`) and raw mesh buffer wrapper (`ID3DX10MeshBuffer`).
- Important symbols/configuration: discard flags (`D3DX10_MESH_DISCARD_FLAGS`), `D3DX10_ATTRIBUTE_RANGE`, methods for vertex/index/attribute buffers, adjacency generation, optimize/intersect/draw/device commit.
- Dependencies: `d3dx10.h`, D3D10 input layout (`D3D10_INPUT_ELEMENT_DESC`), `ID3D10Blob`, `ID3D10Buffer`.
- Integration role: Mid-level mesh processing API between offline data and runtime D3D10 buffers.
- Risks: `CloneMesh` declaration appears to miss `PURE`; method name `GetAdjacenctBuffer` is misspelled (ABI must still match expected name in this header); many mutable operations require strict call ordering (`Set*Data` -> `CommitToDevice`).
- Study notes: Cross-check implementation for method order and spelling consistency to avoid COM vtable drift.

### `sources/gaming/wine/include/d3dx10tex.h`
- Purpose: Declares D3DX10 texture/image loading, querying, filtering, and texture-to-texture copy APIs.
- Important symbols/configuration: `D3DX10_FILTER_FLAG`, `D3DX10_IMAGE_FILE_FORMAT`, `D3DX10_IMAGE_INFO`, `D3DX10_IMAGE_LOAD_INFO`, `D3DX10_TEXTURE_LOAD_INFO`; A/W entrypoints and `WINELIB_NAME_AW` aliases.
- Dependencies: `d3dx10.h`, D3D10 resources (`ID3D10Resource`), DXGI format enums, optional `ID3DX10ThreadPump`.
- Integration role: Canonical resource ingress for file/resource/memory texture creation used by higher-level render paths.
- Risks: Use of sentinel defaults (`D3DX10_DEFAULT`, `DXGI_FORMAT_FROM_FILE`) requires consistent interpretation; async mode splits immediate `HRESULT` and deferred `*hresult` behavior.
- Study notes: Verify exact filter bit semantics and SRGB flag handling in implementation paths.

### `sources/gaming/wine/include/d3dx11.h`
- Purpose: Top-level D3DX11 umbrella header with defaults, included submodules, and D3DX11 error codes.
- Important symbols/configuration: `D3DX11_DEFAULT`, `D3DX11_FROM_FILE`, `DXGI_FORMAT_FROM_FILE`, `_D3DX11_ERR` mapped through `MAKE_DDHRESULT`.
- Dependencies: `d3d11.h`, `d3dx11core.h`, `d3dx11async.h`, `d3dx11tex.h`.
- Integration role: Single include entrypoint that standardizes constants/errors across D3DX11 subsystems.
- Risks: `DXGI_FORMAT_FROM_FILE` macro shared with other versions can conflict in mixed-version include order.
- Study notes: Error values intentionally mirror legacy D3DX families; useful for compatibility tests.

### `sources/gaming/wine/include/d3dx11async.h`
- Purpose: Declares D3DX11 async loader constructors and shader compile helpers with optional thread pump.
- Important symbols/configuration: `D3DX11CreateAsync*Loader`, `D3DX11CompileFromMemory/File[A/W]`.
- Dependencies: `d3dx11.h`, `ID3DX11DataLoader`, `ID3DX11ThreadPump`, D3D compiler-related types (`D3D10_SHADER_MACRO`, `ID3D10Include`, `ID3D10Blob`).
- Integration role: Bridges IO/resource ingestion and shader compilation into asynchronous work queues.
- Risks: Compile APIs expose both direct return and `HRESULT *hresult`; callers can mishandle deferred completion semantics.
- Study notes: Compare with D3DX10 async patterns for shared implementation opportunities.

### `sources/gaming/wine/include/d3dx11core.idl`
- Purpose: IDL source for D3DX11 async COM interfaces, especially thread pump contract.
- Important symbols/configuration: `ID3DX11DataLoader`, `ID3DX11DataProcessor`, `ID3DX11ThreadPump` (UUID `c93fecfa-...`).
- Dependencies: `oaidl.idl`, `ocidl.idl`, `dxgi.idl`, `d3dcommon.idl`; MIDL attributes (`local`, `pointer_default(unique)`).
- Integration role: Authoritative ABI definition likely used to generate C headers/stubs and keep COM layout stable.
- Risks: `GetQueueStatus` params marked `[in]` though semantically output counters; potential annotation mismatch vs practical implementation.
- Study notes: Compare generated headers with manual declarations to ensure vtable/signature parity.

### `sources/gaming/wine/include/d3dx11tex.h`
- Purpose: D3DX11 texture and image utility declarations (load/filter/query/save).
- Important symbols/configuration: D3DX11 filter/file-format enums; `D3DX11_IMAGE_INFO`, `D3DX11_IMAGE_LOAD_INFO`, `D3DX11_TEXTURE_LOAD_INFO`; APIs for create/get info/load/save.
- Dependencies: `d3dx11.h`, D3D11 device/context/resource/view types, `ID3DX11ThreadPump`.
- Integration role: Primary D3DX11 texture pipeline entrypoints for file/resource/memory and export operations.
- Risks: C++ ctor defaults use sentinel constants; same dual-status async pattern (`HRESULT` + `*hresult`) can be misused.
- Study notes: Note extra save APIs vs d3dx10 (`SaveTextureToFile/Memory`) for feature delta mapping.

### `sources/gaming/wine/include/d3dx9.h`
- Purpose: Master D3DX9 include that aggregates math/core/mesh/shader/effect/shape/anim/tex APIs and shared constants.
- Important symbols/configuration: `D3DX_DEFAULT*`, `D3DX_FROM_FILE`, `_D3DXERR` codes.
- Dependencies: `d3d9.h` and all D3DX9 component headers.
- Integration role: Compatibility façade matching legacy SDK include behavior for Direct3D9-era apps.
- Risks: Broad aggregation increases macro/type collision risk; include order matters heavily in mixed D3DX versions.
- Study notes: Serves as index for subsystem coverage; useful starting point for symbol-to-header mapping.

### `sources/gaming/wine/include/d3dx9anim.h`
- Purpose: Declares D3DX9 animation hierarchy, animation set/controller COM interfaces, and mesh hierarchy load/save APIs.
- Important symbols/configuration: frame/mesh container structs (`D3DXFRAME`, `D3DXMESHCONTAINER`), key structs, event/track enums, interfaces `ID3DXAnimationSet`, `ID3DXKeyframedAnimationSet`, `ID3DXCompressedAnimationSet`, `ID3DXAnimationController`.
- Dependencies: D3DX9 mesh/math/file interfaces, COM interfaces, X-file ecosystem.
- Integration role: Runtime skeletal animation system and import/export pipeline for `.x` hierarchy assets.
- Risks: Complex ownership (hierarchy allocator callbacks); many time/event APIs susceptible to unit misuse (`ticks/sec`, `DOUBLE` time).
- Study notes: Focus on allocator callbacks and controller event sequencing to understand lifecycle and memory responsibilities.

### `sources/gaming/wine/include/d3dx9core.h`
- Purpose: Core D3DX9 utility COM interfaces (buffer/font/line/render-to-*) and creation helpers.
- Important symbols/configuration: `D3DX_VERSION`, `D3DX_SDK_VERSION`, sprite flags, GUIDs, interfaces `ID3DXBuffer`, `ID3DXFont`, `ID3DXLine`, `ID3DXRenderToEnvMap`, `ID3DXRenderToSurface`, `ID3DXSprite`.
- Dependencies: `d3dx9.h`, D3D9 device/resources, Win32 text/GDI.
- Integration role: Central runtime helpers used by UI/text/debug-draw and offscreen rendering workflows.
- Risks: Duplicate macro definition bug for `ID3DXRenderToEnvMap_OnLostDevice` (reset macro missing in both C/C++ blocks); ABI is sensitive to method order.
- Study notes: Device-loss/reset methods are critical for D3D9 stability; map all callers that must forward these events.

### `sources/gaming/wine/include/d3dx9effect.h`
- Purpose: Declares D3DX9 effect framework interfaces and creation/compilation APIs.
- Important symbols/configuration: flags (`D3DXFX_*`), descriptors (`D3DXEFFECT_DESC`, etc.), interfaces `ID3DXBaseEffect`, `ID3DXEffect`, `ID3DXEffectCompiler`, `ID3DXEffectPool`, `ID3DXEffectStateManager`; version-dependent `IID_ID3DXEffect`.
- Dependencies: `d3dx9.h`, shader types (`D3DXHANDLE`, parameter class/type), D3D9 shader/texture/device interfaces.
- Integration role: High-level material/shader orchestration with parameter reflection and state management.
- Risks: SDK-version-conditional GUIDs/method availability (`DeleteParameterBlock`, `SetRawValue`) complicate binary compatibility.
- Study notes: Track `D3DX_SDK_VERSION` branches when debugging interface mismatches or app-specific expectations.

### `sources/gaming/wine/include/d3dx9math.h`
- Purpose: Primary D3DX9 math API/type header with extensive exported math functions and matrix stack interface.
- Important symbols/configuration: constants (`D3DX_PI`, SH order bounds), types (`D3DXVECTOR*`, `D3DXMATRIX`, `D3DXQUATERNION`, `D3DXPLANE`, `D3DXCOLOR`, `D3DXFLOAT16`), many `D3DXMatrix*`, `D3DXVec*`, quaternion/plane/SH functions, `ID3DXMatrixStack`.
- Dependencies: `d3dx9.h`, `<math.h>`, D3D9 viewport/texture types.
- Integration role: Foundation for geometry transforms, lighting math, projections, and spherical harmonics utilities across D3DX9 modules.
- Risks: Huge API surface with pointer-based outputs; null/stride misuse can silently corrupt outputs.
- Study notes: `#include "d3dx9math.inl"` means inline behavior is part of ABI expectations for C++ callers.

### `sources/gaming/wine/include/d3dx9math.inl`
- Purpose: Inline implementations for many D3DX9 constructors/operators and small math helpers.
- Important symbols/configuration: C++ operators for vectors/matrices/quaternions/colors/float16; C static inline helpers for color/vector ops, identity tests, dot/length helpers.
- Dependencies: Included by `d3dx9math.h`; uses `memcpy`, `memcmp`, `sqrtf`, and exported functions for some ops (`D3DXMatrixMultiply`, `D3DXQuaternionMultiply`, float16 converters).
- Integration role: Provides zero-call-overhead utility semantics expected by legacy code and SDK parity.
- Risks: Exact float equality checks (`==`) everywhere; divide-by-zero not guarded in operator `/`; inline behavior can differ by compiler flags/precision.
- Study notes: Useful for understanding observed runtime numerics; compare with native D3DX quirks when reproducing app-specific math bugs.

### `sources/gaming/wine/include/d3dx9mesh.h`
- Purpose: Very large D3DX9 mesh/skin/patch/PRT/UVAtlas API declaration surface.
- Important symbols/configuration: mesh flags (`D3DXMESH_*`, `D3DXMESHOPT_*`), many enums (tangent/IMT/UVAtlas/SH quality), interfaces (`ID3DXBaseMesh`, `ID3DXMesh`, `ID3DXPMesh`, `ID3DXSPMesh`, `ID3DXPatchMesh`, `ID3DXSkinInfo`, `ID3DXPRT*`, `ID3DXTextureGutterHelper`, `ID3DXPRTEngine`), X-file template GUIDs and template strings.
- Dependencies: `d3dx9.h`, D3D9 mesh/index/vertex resources, streams, X-file types, effect types.
- Integration role: Core geometry processing toolkit for import, optimization, simplification, tessellation, skinning, and PRT workflows.
- Risks: Extremely broad API with many optional buffers/remap outputs; typo `VertexCout` in `D3DXBONECOMBINATION` field name can propagate compatibility quirks.
- Study notes: Treat as a specification map; prioritize clusters: base mesh ops, skinning conversions, UV atlas, and PRT simulation pipelines.

### `sources/gaming/wine/include/d3dx9shader.h`
- Purpose: Declares D3DX9 shader assembly/compile/preprocess/reflection APIs plus constant-table and fragment linker COM interfaces.
- Important symbols/configuration: compile flags (`D3DXSHADER_*`), reflection enums (`D3DXREGISTER_SET`, `D3DXPARAMETER_*`), `ID3DXConstantTable`, `ID3DXTextureShader`, `ID3DXInclude`, `ID3DXFragmentLinker`, raw constant-table structs.
- Dependencies: `d3dx9.h`, D3D9 shader/device interfaces, include callback mechanism, buffer interfaces.
- Integration role: Main shader toolchain interface for legacy HLSL workflows and runtime parameter binding.
- Risks: Preprocessor/include callbacks can introduce path/security/encoding edge cases; SDK-version-dependent `IID_ID3DXConstantTable` affects COM identity.
- Study notes: Distinguish assembler vs compiler vs preprocess entrypoints; reflection helpers are key for effects and manual constant binding.

### `sources/gaming/wine/include/d3dx9shape.h`
- Purpose: Declares procedural mesh generation helpers for standard primitives and text extrusion.
- Important symbols/configuration: `D3DXCreateBox/Cylinder/Polygon/Sphere/Teapot/Text[A/W]/Torus`.
- Dependencies: `d3dx9.h`, `IDirect3DDevice9`, `ID3DXMesh`, `ID3DXBuffer`, GDI text metrics for `CreateText`.
- Integration role: Convenience geometry source feeding into D3DX mesh/effect/render pipelines.
- Risks: Text mesh generation depends on `HDC`/glyph metrics behavior; topology quality and adjacency expectations must align with downstream mesh ops.
- Study notes: Good entry APIs for smoke-testing mesh creation, adjacency buffers, and downstream normal/tangent generation paths.

