# Research: sources/gaming/wine/dlls/d3dx9_36/preshader.c

Source group: `group-018690-084ad43545f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/d3dx9_36/preshader.c`
- **Purpose**: Implements D3DX9 preshader support end-to-end: parse preshader bytecode/comments, map constants/registers, execute preshader ops, and upload evaluated constants to VS/PS constant registers.
- **Important symbols/config**:
  - Opcode model: `enum pres_ops`, `pres_op_info[]`, scalar flag/opcode bitmasks (`PRES_OPCODE_MASK`, `PRES_SCALAR_FLAG`, etc.).
  - Register/value system: `d3dx_regstore`, `table_info[]`, table mappings (`pres_regset2table`, `shad_regset2table`).
  - Parsing/execution: `parse_preshader()`, `parse_pres_ins()`, `execute_preshader()`, `exec_get_arg()`.
  - Public integration points: `d3dx_create_param_eval()`, `d3dx_evaluate_parameter()`, `d3dx_param_eval_set_shader_constants()`, `d3dx_free_param_eval()`.
- **Dependencies**: `d3dx9_private.h`, D3DX constant-table APIs (`D3DXGetShaderConstantTable`, `ID3DXConstantTable_*`), D3D9 device/state-manager constant setters, C math (`sin/cos/log2/atan2`, etc.).
- **Integration role**: Core backend used by effect/shader parameter evaluation and texture shader evaluation paths; bridges parameter store dirtiness tracking to actual shader constant updates.
- **Risks/limitations**:
  - Several unsupported/partial cases (`FIXME`): some register tables/modes, output relative addressing, multi-register outputs, unsupported parameter types.
  - `div` op intentionally returns `0.0` to match observed native behavior (non-obvious compatibility quirk).
  - OOB register behavior includes wrapping rules (special power-of-2 wrapping for const table), which is compatibility-driven and subtle.
  - Heavy implicit assumptions around CTAB structure and table/component sizing; malformed bytecode paths can fail hard.
- **Study notes**: Read in this order: register/table helpers -> parser (`find_bytecode_comment`, `parse_pres_*`) -> const mapping (`get_constants_desc`, `init_set_constants_param`) -> runtime (`set_constants`, `execute_preshader`) -> API entrypoints.

---

### `sources/gaming/wine/dlls/d3dx9_36/render.c`
- **Purpose**: Implements `ID3DXRenderToSurface` and `ID3DXRenderToEnvMap` helpers for offscreen rendering workflows in D3DX9.
- **Important symbols/config**:
  - Device state snapshot/restore: `device_state_init/capture/restore/release`.
  - Surface path: `D3DXRenderToSurface_BeginScene/EndScene`.
  - Envmap state machine: `enum render_state { INITIAL, CUBE_BEGIN, CUBE_FACE }`, `BeginCube`, `Face`, `End`.
  - Factory functions: `D3DXCreateRenderToSurface()`, `D3DXCreateRenderToEnvMap()`.
- **Dependencies**: D3D9 surface/texture/device APIs, `D3DXLoadSurfaceFromSurface`, `D3DXFilterTexture`, caps query (`NumSimultaneousRTs`).
- **Integration role**: Utility layer for callers needing temporary RT/depth setup and restoration around scene rendering; encapsulates COM object lifetime and render target management.
- **Risks/limitations**:
  - `OnLostDevice` / `OnResetDevice` are stubs.
  - Envmap non-cube modes (`BeginSphere/Hemisphere/Parabolic`) are `E_NOTIMPL`.
  - Error paths are careful but complex; misuse of Begin/Face/End sequencing returns `D3DERR_INVALIDCALL`.
- **Study notes**: Focus on state preservation correctness and resource ownership transitions (`AddRef`/`Release`) across begin/end and failure cleanup blocks.

---

### `sources/gaming/wine/dlls/d3dx9_36/shader.c`
- **Purpose**: Broad shader utility implementation: profile queries, shader size/version/comment helpers, assemble/compile/preprocess wrappers, CTAB constant table parser/COM object, shader semantics extraction, fragment linker/texture shader objects.
- **Important symbols/config**:
  - Bytecode helpers: `D3DXGetShaderSize`, `D3DXFindShaderComment`, `D3DXGetShaderVersion`.
  - Compile/assemble/preprocess fronts: `D3DXAssembleShader*`, `D3DXCompileShader*`, `D3DXPreprocessShader*`.
  - Include-from-file adapter with global sync: `d3dx_include_from_file_*`, `from_file_mutex`, `main_file_data`.
  - Constant table engine: `ID3DXConstantTableImpl`, `parse_ctab_constant_type()`, `D3DXGetShaderConstantTableEx()`, setter pipeline (`set()` + typed wrappers).
  - Semantics extraction: `get_shader_semantics()`, `D3DXGetShaderInputSemantics()`, `D3DXGetShaderOutputSemantics()`.
  - Texture shader path: `D3DXCreateTextureShader()`, `texture_shader_fill_2d/3d()` using preshader evaluator.
- **Dependencies**: `d3dcompiler` / `D3DCompile` / `D3DPreprocess` / `D3DDisassemble`, Wine/vkd3d fallback entry (`vkd3d_D3DCompile2VKD3D`), D3D9 constant setters, preshader evaluator APIs from this DLL.
- **Integration role**: Central shader-facing API surface for D3DX9 compatibility; CTAB data model is reused by preshader constant binding/evaluation.
- **Risks/limitations**:
  - Large feature surface with many `FIXME`/`E_NOTIMPL` stubs (notably `ID3DXFragmentLinker`, most `ID3DXTextureShader` constant APIs).
  - CTAB parsing is pointer/offset-heavy and sensitive to malformed data.
  - Include file handling relies on global state + critical section; correctness depends on strict open/close pairing.
- **Study notes**: Separate into subsystems when reading: (1) compile wrappers, (2) include adapter/threading, (3) CTAB object + setters, (4) semantics parser, (5) texture shader + preshader bridge.

---

### `sources/gaming/wine/dlls/d3dx9_36/skin.c`
- **Purpose**: Partial `ID3DXSkinInfo` implementation for bone influence storage, metadata, and CPU skinning (`UpdateSkinnedMesh`).
- **Important symbols/config**:
  - Data model: `struct bone` (name, offset matrix, influence arrays), `d3dx9_skin_info`.
  - Implemented APIs: influence set/get, bone name/matrix set/get, clone, FVF/declaration set/get, mesh update.
  - Factories: `D3DXCreateSkinInfo()`, `D3DXCreateSkinInfoFVF()`.
- **Dependencies**: D3DX matrix/vector math (`D3DXVec3TransformCoord/Normal`), vertex declaration helpers (`D3DXDeclaratorFromFVF`, `D3DXFVFFromDeclarator`, `D3DXGetDeclVertexSize`), declaration type size table.
- **Integration role**: Supports skin data manipulation and CPU deformation path for D3DX9 consumers; useful where full hardware skinning conversion APIs are not needed.
- **Risks/limitations**:
  - Many core skinning APIs are stubs (`SetBoneVertexInfluence`, max influence queries, remap, blended mesh conversion).
  - `UpdateSkinnedMesh` handles only `FLOAT3` position/normal; other element usages/types mostly copied or `E_NOTIMPL`.
  - No explicit validation of influence sums/vertex index bounds in update loop.
- **Study notes**: The implemented value is mostly data container + simple CPU skinning; conversion/optimization pipeline APIs are not present.

---

### `sources/gaming/wine/dlls/d3dx9_36/sprite.c`
- **Purpose**: Implements `ID3DXSprite` batching/drawing for 2D textured quads in D3D9.
- **Important symbols/config**:
  - Core structs: `sprite_vertex`, queued `sprite`, object state `d3dx9_sprite`.
  - Render-state setup: `set_states()` configures fixed-function pipeline, blending, sampler/filtering, ortho projection.
  - Lifecycle: `Begin()` -> `Draw()` queue -> `Flush()` draw grouped by contiguous texture -> `End()`.
  - Device event handlers: `OnLostDevice()`, `OnResetDevice()`.
- **Dependencies**: D3D9 fixed-function state APIs, vertex declaration APIs, `DrawPrimitiveUP`, D3DX matrix operations.
- **Integration role**: Immediate-mode style sprite renderer for legacy D3DX9 clients, preserving/restoring device state via state blocks.
- **Risks/limitations**:
  - Several flags/behaviors not implemented (`BILLBOARD`, object-space/world-view helpers, depth sorting, etc.).
  - Uses CPU memory + `DrawPrimitiveUP` (no VB), so performance/scalability is limited.
  - Batching only coalesces contiguous same-texture sprites; no global sort/reorder.
- **Study notes**: Pay attention to ownership rules under `D3DXSPRITE_DO_NOT_ADDREF_TEXTURE` and stateblock capture/apply semantics.

---

### `sources/gaming/wine/dlls/d3dx9_36/stb_dxt.h`
- **Purpose**: Embedded third-party STB DXT/BC compressor (`stb_dxt`) used for block compression (DXT1/DXT5/BC4/BC5).
- **Important symbols/config**:
  - Public API: `stb_compress_dxt_block`, `stb_compress_bc4_block`, `stb_compress_bc5_block`.
  - Mode flags: `STB_DXT_NORMAL`, `STB_DXT_DITHER` (deprecated/no-op), `STB_DXT_HIGHQUAL`.
  - Compile-time toggles: `STB_DXT_IMPLEMENTATION`, `STB_DXT_STATIC`, optional `STB_DXT_USE_ROUNDING_BIAS`.
  - Wine-specific tweak: alpha compressor special-case when `mx == mn` to better match native behavior.
- **Dependencies**: Standard C (`stdlib.h`, optional `math.h`), no Wine internals required.
- **Integration role**: Standalone compression utility likely consumed by texture/image code paths in the D3DX module.
- **Risks/limitations**:
  - Upstream third-party code: local modifications must be tracked carefully when updating.
  - Quality/performance tradeoffs are mode-dependent; high-quality path is intentionally slower.
  - Precision/rounding behavior can differ by compile-time options.
- **Study notes**: Treat as vendored library; focus audits on Wine-specific deltas (notably alpha block handling) and compile-time configuration used by this repo.

