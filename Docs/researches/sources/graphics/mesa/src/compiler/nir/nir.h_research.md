# Research: sources/graphics/mesa/src/compiler/nir/nir.h

Source group: `group-020856-4558a2e8a2fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir.h`

### Purpose
`nir.h` is the primary public/internal contract for Mesa’s NIR intermediate representation. It defines:
- Core IR data model (shader, function, control flow, instructions, SSA defs/sources, variables).
- IR mutation APIs (create/insert/move/remove/clone/rewrite).
- Validation/metadata protocols.
- The full pass surface (lowering, optimization, analysis, linking helpers).

It is effectively the “hub header” for all NIR pipeline stages.

### Important Symbols and Configuration
- Debug and pass controls:
  - `nir_debug`, `nir_debug_print_shader[]`, `NIR_DEBUG_*` flags.
  - `NIR_PASS`, `NIR_LOOP_PASS`, `NIR_PASS_ASSERT_NO_PROGRESS` macros.
- Fundamental IR types:
  - `nir_shader`, `nir_function`, `nir_function_impl`.
  - `nir_block`, `nir_if`, `nir_loop`, `nir_cf_node`.
  - `nir_instr` and subclasses: `nir_alu_instr`, `nir_intrinsic_instr`, `nir_tex_instr`, `nir_deref_instr`, `nir_phi_instr`, `nir_jump_instr`, etc.
  - SSA/use graph: `nir_def`, `nir_src`.
  - Variable model: `nir_variable` + dense `nir_variable_data` bitfields.
- Metadata correctness model:
  - `nir_metadata_*` enum (`block_index`, `dominance`, `live_defs`, `loop_analysis`, `instr_index`, `divergence`, etc.).
  - `nir_progress()` API to preserve/invalidate metadata after transformations.
- Instruction semantics/config:
  - `nir_op_info`/`nir_op_infos[]` and `nir_intrinsic_info`/`nir_intrinsic_infos[]`.
  - FP controls: `nir_fp_math_control`, execution-mode rounding/denorm helpers.
  - IO semantics: `nir_io_semantics`, `nir_io_xfb`.
- Massive options structs that configure lowerings (examples):
  - `nir_lower_tex_options`, `nir_lower_subgroups_options`,
  - `nir_lower_compute_system_values_options`,
  - `nir_opt_preamble_options`, `nir_lower_shader_calls_options`.

### Dependencies
Key direct dependencies include:
- Mesa compiler/type infrastructure: `glsl_types.h`, `shader_enums.h`, `shader_info.h`, `nir_opcodes.h`, `nir_intrinsics.h`.
- Utility/data-structure layer: lists, sets, hash tables, sparse bitsets, dynarrays, allocator, logging, thread mutexes.
- This file also relies on generated or companion headers (`nir_intrinsics_indices.h`, inline helper headers).

### Integration Role
`nir.h` sits between frontends (GLSL/SPIR-V/OpenCL lowering), mid-end optimization passes, and backend code generators:
- Frontends build NIR using creation APIs and structural invariants from this header.
- Mid-end passes use declarations here for canonical transforms and analyses.
- Backends consume post-lowering NIR and rely on declared semantics/options to request required lowering behavior.

Any code touching NIR IR shape, source/use links, or metadata lifecycle is coupled to this header.

### Risks and Fragile Areas
- Source/use list integrity:
  - `nir_src` must be rewritten/cleared with helper APIs (`nir_src_rewrite`, `nir_instr_clear_src`) to avoid use-list corruption.
- Tagged pointer parent model:
  - `nir_src._parent` stores either `nir_instr*` or `nir_if*` with low-bit tagging; misuse breaks CFG/use ownership assumptions.
- Metadata preservation bugs:
  - Incorrect `nir_progress(..., preserved_metadata)` causes stale dominance/liveness/divergence data and hard-to-debug miscompiles.
- Bit-size/component invariants:
  - Many helpers assume valid component counts/bit sizes (1/8/16/32/64); violating them triggers validation failure or undefined behavior.
- Fast-math and FP control semantics:
  - `nir_fp_math_control` bits are restrictive flags; mishandling can silently change numerical behavior.
- Deref mode ambiguity:
  - Generic-pointer/multi-mode derefs require correct use of `may_be`/`must_be` helpers; assuming a single mode can be wrong.
- Struct layout assumptions:
  - `nir_def_instr_nonconst` depends on static offset equality across instruction structs; ABI/layout changes are high risk.

### Study Notes
- Suggested reading order:
  1. IR core (`nir_instr`, `nir_def`, `nir_src`, `nir_block`, `nir_function_impl`, `nir_shader`).
  2. Metadata and pass macros (`nir_metadata`, `NIR_PASS`, validation helpers).
  3. Instruction families (`ALU`, `intrinsic`, `tex`, `deref`) and their info tables.
  4. Lower/opt API surface by subsystem (IO, memory, texture, control flow, scalarization, vectorization).
- Practical focus:
  - Learn cursor insertion/removal APIs (`nir_cursor`, `nir_instr_insert/remove`) and rewrite helpers first.
  - Treat `nir_validate_*` + metadata handling as mandatory guardrails when adding/changing passes.


