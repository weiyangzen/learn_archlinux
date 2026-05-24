# Research: sources/graphics/mesa/src/gallium/drivers/zink/nir_to_spirv/nir_to_spirv.h

Source group: `group-021174-a292acc93f2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/nir_to_spirv/meson.build`

- **Purpose**
  - Defines the `nir_to_spirv` compilation unit for Zink’s NIR→SPIR-V path.
  - Packages `nir_to_spirv.c` and `spirv_builder.c` into a Meson dependency (`idep_ntv`) for reuse by the driver build.

- **Important symbols/config**
  - `inc_ntv`: local include path (`.`).
  - `files_ntv`: translation sources.
  - `idep_ntv`: exports sources + include roots (`inc_util`, `inc_src`, `inc_gallium`, `inc_gallium_aux`) + deps (`idep_nir_headers`, `idep_mesautil`).

- **Dependencies**
  - Relies on Mesa NIR headers and Mesa utility libs via Meson dependency graph.

- **Integration role**
  - Build-system entry point that makes the NIR-to-SPIR-V translator linkable from Zink driver components.

- **Risks**
  - Source list drift: if new helper files are added but not listed, link/build failures are likely.
  - Tight coupling to global include/dependency variables; upstream Meson refactors can break this target.

- **Study notes**
  - Track this file when investigating compile/link errors around missing symbols from `nir_to_spirv` or `spirv_builder`.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/nir_to_spirv/nir_to_spirv.c`

- **Purpose**
  - Core lowering backend translating Mesa NIR shader IR into SPIR-V words for Zink (and native-vulkan mode toggles).
  - Also contains NIR preparation/optimization passes (`ntv_shader_prepare`, `optimize_nir`) required before emission.

- **Important symbols/config**
  - `struct ntv_context`: central emission state (SPIR-V builder, type caches, var maps, block labels, per-stage builtins, feature flags).
  - `nir_to_spirv(...)`: top-level pipeline:
    - initializes capabilities/extensions/memory model,
    - emits interface variables/resources,
    - emits control flow/instructions,
    - finalizes entrypoint and serialized SPIR-V words.
  - `ntv_shader_prepare(...)`: canonical preprocessing for this backend (system value lowering, explicit I/O for shared/task payload, SSA/cf opts, convert-from-SSA, driver_location normalization).
  - Massive emit surface:
    - ALU: `emit_alu`, typed bitcasts, fast-math decoration handling.
    - Intrinsics: `emit_intrinsic` dispatcher with many helpers (barriers, atomics, image ops, subgroup ops, mesh/task ops, globals/shared/scratch/push constants).
    - Texture path: `emit_tex`, `get_tex_srcs`, image/sampler type creation and query/read ops.
    - CFG: `emit_if`, `emit_loop`, `emit_cf_list`, block/branch helpers.
  - Feature gates through `ctx.sinfo`:
    - SPIR-V version (`spirv_1_4_interfaces`, `have_spirv16`),
    - Vulkan memory model,
    - float controls / float_controls2,
    - workgroup memory explicit layout,
    - native Vulkan mode vs zink-specific buffer struct wrapping.

- **Dependencies**
  - Mesa compiler/runtime internals: NIR instruction model, GLSL type system, shader stage metadata, pass framework.
  - `spirv_builder.*` abstraction for SPIR-V construction.
  - Vulkan/SPIR-V enums/capability-extension semantics.

- **Integration role**
  - Translation boundary between Gallium/Zink NIR and Vulkan-consumable SPIR-V modules.
  - Encodes stage-specific execution modes, resource layout conventions, and backend compatibility requirements.

- **Risks**
  - **Semantic fragility:** many `UNREACHABLE` branches assume prior lowering; NIR shape regressions can hard-fail.
  - **Capability/extension correctness:** each opcode path must emit exact SPIR-V capabilities/extensions; misses produce validation/runtime failures.
  - **Type inference heuristics:** constants/typeless ALU rely on inferred NIR alu type; fallback behavior (`nir_type_uint`) may hide subtle mismatches.
  - **Alias/memory-model behavior:** explicit alias decorations and coherent/atomic paths differ by memory model flags; mistakes can cause data races or over-conservative codegen.
  - **Stage-conditional complexity:** fragment/compute/mesh/task/tess/geom paths diverge heavily, increasing regression surface.
  - **Indexing/layout assumptions:** custom BO wrapping in non-native-vulkan mode and bit-size-indexed shared/scratch arrays are easy to break if type/layout contracts change.
  - **Sparse residency side channel:** separate residency SSA tracking (`resident_defs`) depends on instruction ordering/usage discipline.

- **Study notes**
  - Best read order:
    1. `ntv_context` + helper type constructors/caches.
    2. `nir_to_spirv` top-level setup/teardown.
    3. `emit_intrinsic` and `emit_alu` dispatchers.
    4. texture/image paths.
    5. CFG emitters.
    6. `ntv_shader_prepare` pass pipeline.
  - For debugging validator errors: start from emitted capability/extension path in the specific `emit_*` helper used by offending opcode.
  - For correctness audits: compare `ctx.sinfo` feature flags against emitted memory model/barrier/atomic behavior first.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/nir_to_spirv/nir_to_spirv.h`

- **Purpose**
  - Public interface for the NIR→SPIR-V translator and preparatory lowering.
  - Defines translation output container and driver-supplied feature/config contract.

- **Important symbols/config**
  - `SPIRV_VERSION(major, minor)` macro and specialization IDs:
    - `ZINK_WORKGROUP_SIZE_X/Y/Z`, `ZINK_VARIABLE_SHARED_MEM`.
  - `struct spirv_shader`:
    - `words`, `num_words`, `tcs_vertices_out_word` metadata.
  - `struct ntv_info`:
    - backend feature switches (memory model, explicit layout, float controls2, demote/helper behavior, native-vulkan mode, target SPIR-V version, bindless set index).
  - API:
    - `nir_to_spirv(...)`
    - `spirv_shader_delete(...)`
    - `ntv_shader_prepare(...)`
  - Inline descriptor helpers:
    - `type_is_counter`, `zink_sampler_type`, `zink_image_type`.

- **Dependencies**
  - Vulkan core types (`VkDescriptorType`), Mesa GLSL/NIR shader enums, Gallium pipe state.

- **Integration role**
  - Contract layer between higher-level Zink pipeline state/shader management and the translator implementation in `nir_to_spirv.c`.

- **Risks**
  - `ntv_info` flag mismatches with actual device/runtime capabilities can lead to invalid SPIR-V emission choices.
  - Descriptor type helpers assume valid sampler/image GLSL types; unexpected dims hit `UNREACHABLE`.

- **Study notes**
  - Treat `ntv_info` as the key compatibility surface: most major emission branches in `.c` are keyed from these fields.

