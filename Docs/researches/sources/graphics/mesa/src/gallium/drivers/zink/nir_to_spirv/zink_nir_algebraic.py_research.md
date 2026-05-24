# Research: sources/graphics/mesa/src/gallium/drivers/zink/nir_to_spirv/zink_nir_algebraic.py

Source group: `group-021175-6c84aa366f2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/zink/nir_to_spirv/spirv_builder.c`

- **Purpose:** Implements a low-level SPIR-V module builder used by Zink’s NIR-to-SPIR-V path. It accumulates SPIR-V words in sectioned buffers, allocates IDs, emits instructions/types/constants/decorations, and serializes final module layout.
- **Important symbols/configuration:**
  - Buffer plumbing: `spirv_buffer_grow`, `spirv_buffer_prepare`, `spirv_buffer_emit_word`, `spirv_buffer_emit_string`.
  - Sectioned builder state is consumed from `struct spirv_builder` (caps/extensions/imports/memory model/entry points/exec modes/debug/decorations/types/locals/instructions).
  - Dedup caches:
    - Type dedup for non-aggregate types via `get_type_def` + `b->types` hash table (`non_aggregate_type_hash/equals`).
    - Constant dedup via `get_const_def` + `b->consts` hash table (`const_hash/equals`).
  - Emission helpers for broad opcode coverage: control flow (`OpBranch*`, `OpPhi`, merges), memory ops (`OpLoad/Store` variants, atomics/barriers), image ops (sample/fetch/gather/read/write/query), function ops, mesh/interlock helpers, decorations/member decorations.
  - Final assembly: `spirv_builder_get_num_words`, `spirv_builder_get_words`, plus `spirv_builder_begin_local_vars` for local-var insertion point.
- **Dependencies:**
  - Mesa util layer: `set`, `hash_table`, `ralloc`, `u_bitcast`, `half_float`, `typed_memcpy`, `xxhash`.
  - SPIR-V enums/opcodes/types from included headers.
- **Integration role:**
  - Core backend utility translating higher-level NIR lowering decisions into valid binary SPIR-V word streams.
  - Encodes section ordering and capability emission expected by downstream SPIR-V consumers/drivers.
- **Risks/edge cases:**
  - Heavy reliance on `assert`; invalid inputs in non-assert builds can silently produce malformed modules.
  - Manual word-count/opcode assembly is error-prone when adding new op variants.
  - Correctness depends on callers passing proper operand IDs/types and legal combinations (e.g., image operand masks, coherent flags, scope semantics).
  - Aggregate types are intentionally not deduplicated; misuse can bloat modules.
  - `local_vars_begin` ordering is subtle; wrong call timing around `spirv_builder_begin_local_vars` can misplace local variables.
- **Study notes:**
  - Good entry points for understanding binary layout: `spirv_builder_get_words` and section buffers.
  - For type/const reuse behavior, focus on `get_type_def` and `get_const_def`.
  - Image opcode selection logic (sparse/proj/dref/lod/grad) is concentrated in `spirv_builder_emit_image_sample` and related read/fetch/gather helpers.

---

### `sources/graphics/mesa/src/gallium/drivers/zink/nir_to_spirv/spirv_builder.h`

- **Purpose:** Public interface and data model for the SPIR-V builder used by the Zink NIR-to-SPIR-V translator.
- **Important symbols/configuration:**
  - Core structs:
    - `spirv_buffer` (word storage + capacity accounting).
    - `spirv_builder` (all SPIR-V sections, dedup tables, ID allocator state).
    - `spriv_tex_src` (texture/image source operands and flags for sampling/fetch/gather emitters).
  - Inline ID allocator: `spirv_builder_new_id`.
  - Large API surface grouped around:
    - Module metadata (`emit_cap`, `emit_extension`, `emit_mem_model`, entry point/execution modes).
    - Types/constants/variables.
    - Arithmetic/dataflow/control flow.
    - Memory model ops, atomics, barriers.
    - Image and ext-inst ops.
    - Finalization (`get_num_words`, `get_words`, local-vars boundary).
- **Dependencies:**
  - SPIR-V core + GLSL std450 headers.
  - Forward-declared Mesa `hash_table`/`set` used internally by `.c`.
- **Integration role:**
  - Contract between NIR-to-SPIR-V lowering code and the binary emitter implementation.
  - Centralizes all builder operations so translation code can stay at SPIR-V semantic level instead of raw word packing.
- **Risks/edge cases:**
  - API is broad and low-level; misuse (wrong type IDs, wrong storage classes, inconsistent flags) is easy.
  - No explicit lifecycle/init helpers in this header snippet; callers must correctly zero/init builder state and memory context externally.
  - Some APIs have subtle behavior differences (e.g., constants/types routed to `types_const_defs`, function vars to `local_vars`).
- **Study notes:**
  - Use this header as the operation map; then trace specific emitters in `spirv_builder.c`.
  - `spriv_tex_src` is key to understanding image op lowering choices.

---

### `sources/graphics/mesa/src/gallium/drivers/zink/nir_to_spirv/zink_nir_algebraic.py`

- **Purpose:** Codegen script that creates a NIR algebraic lowering pass for Zink, specifically lowering boolean-to-boolean conversions (`b2b`) into forms suitable for the SPIR-V path.
- **Important symbols/configuration:**
  - Rewrite table `lower_b2b`:
    - `('b2b32', a) -> ('b2i32', a)`
    - `('b2b1', a) -> ('ine', a, 0)`
  - `main()` parses `--import-path`, prepends to `sys.path`, and calls `run()`.
  - `run()` imports `nir_algebraic`, prints include line, and renders `AlgebraicPass("zink_nir_lower_b2b", lower_b2b)`.
- **Dependencies:**
  - Python stdlib: `argparse`, `sys`.
  - External generator module `nir_algebraic` resolved via `--import-path`.
- **Integration role:**
  - Build-time/helper script that emits C code for a NIR optimization/lowering pass consumed by Zink’s NIR pipeline before SPIR-V emission.
- **Risks/edge cases:**
  - Requires correct `--import-path`; failure to locate `nir_algebraic` breaks generation.
  - Transform rules are minimal and targeted; behavior changes rely on NIR algebraic semantics and pass ordering elsewhere.
- **Study notes:**
  - This file is generator glue, not runtime shader translation logic.
  - Start from generated pass output and where `zink_nir_lower_b2b` is invoked in the NIR pass pipeline to assess effect.

