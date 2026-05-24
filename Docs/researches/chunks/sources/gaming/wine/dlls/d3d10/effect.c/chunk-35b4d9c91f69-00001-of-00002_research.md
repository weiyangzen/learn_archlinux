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
