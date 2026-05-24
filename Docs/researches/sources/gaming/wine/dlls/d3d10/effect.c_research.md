# Research: sources/gaming/wine/dlls/d3d10/effect.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3d10/effect.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d10/effect.c/chunk-35b4d9c91f69-00001-of-00002_research.md` |
| 2 | 262144-353642 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d10/effect.c/chunk-35b4d9c91f69-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-35b4d9c91f69-00001-of-00002`

## Chunk Notes: `sources/gaming/wine/dlls/d3d10/effect.c` (bytes 0–262144, partial)

### Purpose
Implements most of Wine’s D3D10 Effects runtime for FX10 blobs: parsing compiled effect metadata/shaders, building in-memory effect objects, exposing COM interfaces (`ID3D10Effect*` family), tracking variable/state dependencies, and applying pass state to an `ID3D10Device`.

### Important Symbols and Configuration
- FX/DXBC tags and parsing entrypoints:
  - `TAG_FX10`, `TAG_FXLC`, `TAG_CLI4`, `TAG_CTAB`
  - `d3d10_effect_parse()` → `parse_fx10()` → `parse_fx10_body()`
- Null-object safety objects for invalid calls:
  - `null_variable`, `null_technique`, `null_pass`, typed null variants, anonymous shader placeholders.
- Type/variable construction:
  - `parse_fx10_type()`, `get_fx10_type()` (RB-tree cached by offset)
  - `parse_fx10_numeric_variable()`, `parse_fx10_object_variable()`, `parse_fx10_buffer()`
- State/property mapping:
  - `property_infos[]` maps effect property IDs to concrete struct offsets/types.
  - default state templates: rasterizer/depth-stencil/blend/sampler.
- Preshader VM:
  - op table `preshader_ops[]`, parse handlers (`parse_fx10_fxlc/cli4/ctab`), evaluator `d3d10_effect_preshader_eval()`.
  - dependency records `d3d10_effect_prop_dependency` + reevaluation in `d3d10_effect_update_dependent_props()`.
- Runtime application:
  - `d3d10_effect_pass_Apply()` binds shaders/states and resolves resource bindings via reflection metadata.

### Dependencies
- Internal Wine/D3D headers: `d3d10_private.h`, Wine debug/macros, `wine_rb_*`.
- VKD3D shader DXBC parser: `vkd3d_shader_parse_dxbc`, `vkd3d_shader_free_dxbc`.
- Native D3D10 APIs:
  - shader reflection and blobs (`D3D10ReflectShader`, `D3DCreateBlob`, `D3DGetInputSignatureBlob`)
  - device object creation/binding (`Create*Shader`, `Create*State`, `VS/PS/GSSet*`, `OMSet*`, etc.).
- C runtime/math: `bsearch`, `calloc/realloc/free`, `sin/cos/log/sqrt/...`.

### Integration Role
- This file is the core bridge between serialized FX10 bytecode and live D3D10 effect behavior in Wine.
- It feeds runtime pass execution by:
  - parsing effect object graph (buffers, variables, techniques, passes),
  - creating GPU objects,
  - maintaining mutable CPU-side variable storage,
  - updating dependent expressions at query/apply time,
  - binding everything during `Apply()`.

### Risks and Gaps
- Heavy pointer punning (`*(float *)&u`, etc.) can be strict-aliasing-sensitive.
- Many partial/stubbed areas (`IsValid`, `ComputeStateBlockMask`, constant/texture buffer setters/getters, some `FIXME` paths).
- Parser/evaluator complexity + many manual bounds checks: malformed blobs could still stress edge paths.
- Dynamic property expression handling depends on preshader correctness; unsupported op flags or unexpected tables fail hard.
- Resource lookup by name for shader bindings is strict; missing/mismatched names abort parse.

### Study Notes
- Best reading path:
  1. `d3d10_effect_parse()` / `parse_fx10()` header fields and counts.
  2. `parse_fx10_body()` allocation + object construction order.
  3. `parse_fx10_property_assignment()` and dependency registration.
  4. preshader parse/eval (`parse_fx10_preshader()`, `d3d10_effect_preshader_eval()`).
  5. `d3d10_effect_pass_Apply()` binding flow.
- This chunk ends mid-implementation of `ID3D10EffectShaderResourceVariable` methods, so that interface’s behavior is only partially visible here.

### Chunk 2: `chunk-35b4d9c91f69-00002-of-00002`

### `sources/gaming/wine/dlls/d3d10/effect.c` (CHUNK `chunk-35b4d9c91f69-00002-of-00002`)

**Purpose**
- Implements the COM vtables and method bodies for multiple `ID3D10Effect*Variable` interfaces in Wine’s D3D10 effect system (resource/view/shader/state/sampler/type/pool paths).
- This chunk is mainly the “interface glue + selective real behavior + many stubs” part of the effect runtime.

**Important symbols / configuration**
- Core wrapper pattern: most typed-variable methods forward to generic `d3d10_effect_variable_*` helpers after casting to `ID3D10EffectVariable`.
- Shader resource variable:
  - `d3d10_effect_shader_resource_variable_SetResource()` and `SetResourceArray()` are implemented.
  - `GetResource()` / `GetResourceArray()` are `E_NOTIMPL`.
  - `SetResourceArray()` has bounds fixups (`offset`, `count`, `element_count`) and per-element update via `set_shader_resource_variable`.
- Render-target/depth-stencil view variables:
  - `Set/Get*` and array variants are all stubs (`E_NOTIMPL`).
- Shader variable path:
  - `d3d10_get_shader_variable()` resolves shader by index relative to the current variable’s position in `effect->shaders`.
  - `GetShaderDesc`, `GetVertexShader`, `GetGeometryShader`, `GetPixelShader` are implemented with basetype validation and `AddRef`.
  - Signature reflection access via `GetInputSignatureElementDesc` / `GetOutputSignatureElementDesc`.
- State variables:
  - Blend/depth-stencil/rasterizer/sampler `Get*State()` and `GetBackingStore()` implemented using `d3d10_get_state_variable`.
  - Depth-stencil backing store refreshes dependent properties via `d3d10_effect_update_dependent_props`.
- Effect type reflection:
  - `d3d10_effect_type_*` methods expose type metadata, members by index/name/semantic.
- Effect pool + creation:
  - `d3d10_effect_pool_vtbl`, `d3d10_effect_pool_effect_vtbl`.
  - Creation entrypoints: `D3D10CreateEffectFromMemory`, `D3D10CreateEffectPoolFromMemory`, internal `d3d10_create_effect`.
  - Flag/pool consistency check in `D3D10CreateEffectFromMemory` and rejection of external pool impls.

**Dependencies**
- D3D10 COM interfaces (`ID3D10*`, `ID3D10Blob`, shader reflection interfaces).
- Internal Wine effect structures (`d3d10_effect`, `d3d10_effect_variable`, state/shader/type containers).
- Wine utilities/macros: `TRACE/WARN/FIXME`, `CONTAINING_RECORD`, RB tree (`wine_rb_*`), HRESULT conventions.

**Integration role**
- Serves as the runtime bridge between compiled effect data and consumer API calls.
- Handles object lifetime (`AddRef/Release`), typed view casting, state/shader retrieval, and metadata reflection used by higher-level effect/technique code.

**Risks / gaps**
- Significant unimplemented surface (`E_NOTIMPL`) for render-target/depth-stencil view variables and shader resource getters.
- Behavior inconsistency risk: some methods validate `IsValid()`, others delegate directly.
- Index-relative shader lookup is subtle; misuse of `shader_index` can produce `E_FAIL`.
- API compatibility risk where apps expect full FX behavior for resource/view get/set and array access.

**Study notes**
- Read this chunk as repetitive vtable scaffolding around a few key helpers (`d3d10_get_shader_variable`, `d3d10_get_state_variable`, generic variable accessors).
- For debugging real behavior, prioritize call chains through:
  - `SetResourceArray` for resource writes,
  - shader reflection getters for signature/bytecode metadata,
  - `GetBackingStore` paths for state desc materialization,
  - effect creation (`d3d10_effect_parse`) for object population.
