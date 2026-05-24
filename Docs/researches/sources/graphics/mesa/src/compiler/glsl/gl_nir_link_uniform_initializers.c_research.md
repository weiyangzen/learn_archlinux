# Research: sources/graphics/mesa/src/compiler/glsl/gl_nir_link_uniform_initializers.c

Source group: `group-020840-568f792f4a85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/glsl/gl_nir_link_interface_blocks.c`

- **Purpose:** NIR-side GLSL interface-block linker/validator. It sizes unsized arrays (including interface members), reconciles unnamed interface blocks, and validates interface compatibility both intra-stage and inter-stage.
- **Important symbols/config:**
  - `gl_nir_linker_size_arrays`: main pass to size array variables and interface members; tracks unnamed interface blocks via hash table and patches interface types afterward.
  - `intrastage_match`, `interstage_match`, `interstage_member_mismatch`: core compatibility checks, with GLSL/ES-version-sensitive qualifier matching rules.
  - `gl_nir_validate_intrastage_interface_blocks`, `gl_nir_validate_interstage_inout_blocks`, `gl_nir_validate_interstage_uniform_blocks`: public validation entry points.
  - Explicit-location handling in `ifc_lookup`/`ifc_store`: uses location key string for varyings with explicit location.
- **Dependencies:** `gl_nir_linker.h`, `linker_util.h`, `nir.h`, GLSL type utilities (`glsl_*`), Mesa hash tables/ralloc, shader stage enums.
- **Integration role:** Runs during link to ensure interface block shapes/types/names/array levels are consistent across shaders and stages; emits `linker_error` on violations.
- **Risks:** Pointer-identity checks on `glsl_type*` are intentional but fragile if canonicalization assumptions break; explicit-location string keys could collide only if invalid data; correctness is highly spec-version dependent (ES/GLSL rules differ).
- **Study notes:** Focus on array sizing flow (`fixup_type` → `resize_interface_members` → `change_interface_type`) and stage-specific array-level exceptions (GS/TCS/TES/mesh paths).

## `sources/graphics/mesa/src/compiler/glsl/gl_nir_link_uniform_blocks.c`

- **Purpose:** Builds per-stage UBO/SSBO block metadata from NIR, expands/filters active packed blocks, computes member offsets/sizes, and cross-validates merged program-level block definitions.
- **Important symbols/config:**
  - `block_type` enum (`BLOCK_UBO`, `BLOCK_SSBO`) drives dual-path logic.
  - `link_cross_validate_uniform_block` + `nir_interstage_cross_validate_uniform_blocks`: merge stage blocks into program blocks; GLSL matches by block name, SPIR-V by binding.
  - `process_arrays` / `resize_block_array`: track accessed AOA indices for packed blocks and resize types for correct indirect-index offset math.
  - `allocate_uniform_blocks`, `fill_block`, `fill_block_array`, `iterate_type_fill_variables`: allocation and flattening of block members into `gl_uniform_buffer_variable[]`.
  - `gl_nir_link_uniform_blocks`: stage loop, limit checks (`MaxUniformBlocks`, `MaxShaderStorageBlocks`), then interstage validation.
- **Dependencies:** NIR deref traversal, GLSL std140/std430/explicit layout helpers, linker error path, stage `Program->sh.*Blocks` arrays, SPIR-V mode flag `prog->data->spirv`.
- **Integration role:** Produces canonical block lists and member reflection data consumed later by uniform linking and API queries; also rewires per-stage block pointers to shared program-level block objects.
- **Risks:** Packed-block activity detection depends on deref scanning coverage; SPIR-V and GLSL paths diverge significantly (binding/name semantics); offset/stride assumptions must stay aligned with parser/type metadata.
- **Study notes:** Read in order: gather active blocks, count/allocate, fill variables, stage copy, then program-level cross-validation.

## `sources/graphics/mesa/src/compiler/glsl/gl_nir_link_uniform_initializers.c`

- **Purpose:** Applies uniform constant initializers and explicit sampler/image bindings into runtime uniform storage and per-stage sampler/image unit tables.
- **Important symbols/config:**
  - `copy_constant_to_storage`: scalar/vector/matrix recursive copier from `nir_constant` to `gl_constant_value` slots (including bool true encoding and 64-bit packing).
  - `set_uniform_initializer`: recursive walker for structs/arrays, writing `UniformStorage` and propagating sampler unit defaults.
  - `set_opaque_binding`: handles explicit binding for sampler/image uniforms (including bindless tables vs classic unit arrays).
  - `gl_nir_set_uniform_initializers`: per-stage scan over NIR uniforms; skips block members for explicit-binding path; snapshots defaults (`UniformDataDefaults`).
- **Dependencies:** `gl_nir_linker.h`, NIR uniform iteration, `gl_program`/`gl_shader_program` storage layout, constants (`UniformBooleanTrue`), bindless arrays.
- **Integration role:** Finalizes initial uniform values and binding-derived defaults after uniform/block link structures exist.
- **Risks:** Bounds checks prevent overflow but can silently stop updates when indices exceed limits; sampler/image handling differs for bindless vs bound paths; relies on previously correct `location` mapping.
- **Study notes:** Key distinction: constant initializer path vs explicit binding path, and block uniforms being excluded from explicit-binding handling here.

## `sources/graphics/mesa/src/compiler/glsl/gl_nir_link_uniforms.c`

- **Purpose:** Main NIR-based uniform linker for non-block and block-backed uniforms: discovers usage, optionally shrinks GLSL uniform arrays, builds `UniformStorage`, assigns stage-specific sampler/image/subroutine indices, and creates uniform remap tables.
- **Important symbols/config:**
  - Array-use tracking: `add_var_use_deref`, `add_var_use_shader`, `mark_array_elements_referenced`, `update_array_sizes`.
  - Storage construction: `nir_link_uniform` (recursive flattening, offsets/strides, block association, per-uniform metadata).
  - Reuse/merge across stages: `find_and_update_previous_uniform_storage` and `find_and_update_named_uniform_storage`.
  - Type-tree index allocator (`type_tree_entry`, `get_next_index`) for stable opaque index allocation through nested arrays/structs.
  - Finalization: `setup_uniform_remap_tables` + `gl_nir_set_uniform_initializers`.
- **Dependencies:** NIR instruction traversal, Mesa bitsets/hash/range-remap, GLSL layout utilities (std140/std430/explicit), linked shader stage limits from `gl_constants`.
- **Integration role:** Central bridge from NIR variables to OpenGL program-uniform reflection/runtime structures (`UniformStorage`, remap tables, parameter lists, stage sampler/image masks/counts).
- **Risks:** Complex GLSL vs SPIR-V bifurcation; correctness depends on name/binding/location conventions per path; multi-pass state updates can regress with subtle ordering changes; heavy recursion/type flattening is error-prone for nested aggregates.
- **Study notes:** Track the pipeline phases: usage collection → optional resize → storage allocation/counting → per-stage linking/indexing → remap/default initialization.

