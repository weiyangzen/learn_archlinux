# Research: sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost_nir_algebraic.py

Source group: `group-021720-a564ad3c33bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost_nir.c`
- **Purpose:** Main NIR lowering/optimization pipeline for Panfrost Bifrost/Valhall backends before BIR codegen.
- **Key symbols/config:**
  - `bi_lower_bit_size` and `bi_vectorize_filter` enforce hardware/legal bit widths and vector widths, heavily gated by `pan_arch(gpu_id)` (notably v11+ removals).
  - `bi_optimize_loop` is the central iterative NIR cleanup loop (copy-prop, DCE, CSE, algebraic, loop/if opts).
  - `bi_optimize_late` runs late legalization (load/store vectorization, bit-size lowering, late algebraic, sink/move, divergent indirect lowering).
  - `bifrost_preprocess_nir` and `bifrost_postprocess_nir` split early vs stage-specific lowering.
  - `mem_access_size_align_cb` + `scratch_access_size_align_v9/v11` encode detailed memory access legality/alignment rules.
  - `bi_should_idvs`, `bifrost_nir_lower_vs_atomics`, `valhall_can_merge_workgroups` encode policy decisions with correctness constraints.
- **Dependencies:** NIR pass framework, Panfrost shared lowering helpers (`pan_nir_*`), architecture model (`pan_arch`, `pan_subgroup_size`), and backend compile entry (`bi_compile_variant`).
- **Integration role:** This file is the backend-facing NIR contract layer: it transforms generic NIR into a hardware-conformant form expected by Bifrost instruction selection/scheduling.
- **Risks/fragility:**
  - Many architecture-conditional heuristics and TODOs; behavior can regress on specific gens.
  - Explicit known workaround comments (e.g., `nir_opt_if` issue on G52) indicate delicate pass-order interactions.
  - Late algebraic loops and repeated cleanup suggest sensitivity to pass ordering and edge-case IR forms.
  - IDVS atomic lowering is intentionally narrow and can break if extra instructions appear between atomic/store_output.
- **Study notes:** Track the flow `preprocess -> postprocess -> optimize_late -> compile_shader_nir`; this explains most backend correctness/perf behavior changes.

### FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost_nir.h`
- **Purpose:** Public interface for generated/handwritten Bifrost-specific NIR algebraic passes.
- **Key symbols/config:**  
  - `bifrost_nir_lower_algebraic_late(nir_shader*, unsigned gpu_arch)`  
  - `bifrost_nir_opt_boolean_bitwise(nir_shader*)`
- **Dependencies:** `nir.h`, `nir_builder.h`.
- **Integration role:** Included by pipeline code (notably `bifrost_nir.c`) to run backend-specific late pattern rewrites.
- **Risks:** Very small surface, but ABI/signature mismatch with generated C would break build.
- **Study notes:** Treat as glue header for `bifrost_nir_algebraic.py` output.

### FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost_nir_algebraic.py`
- **Purpose:** Generates algebraic rewrite passes tailored for Bifrost/Valhall NIR legalization and cost-model tweaks.
- **Key symbols/config:**
  - `opt_bool_bitwise`: rewrites boolean bitwise ops to `bcsel` forms.
  - `algebraic_late`: large rule set for clamp fusion, size-conversion rewrites, v11+ instruction removals, b2f lowering, ldexp clamping, etc.
  - Emits two passes via `nir_algebraic.AlgebraicPass`: `bifrost_nir_opt_boolean_bitwise` and `bifrost_nir_lower_algebraic_late`.
- **Dependencies:** Mesa’s `nir_algebraic` generator infrastructure (`-p` import path from Meson).
- **Integration role:** Source-of-truth for many backend-specific instruction-availability rewrites consumed late in NIR pipeline.
- **Risks:**
  - Rule ordering matters; subtle reordering can change legality/perf.
  - Arch predicates (`gpu_arch >= 11`) are correctness-critical.
  - Duplicated behavior comments (e.g., pack/unpack) imply potential drift vs core NIR passes.
- **Study notes:** Cross-read with `bi_lower_bit_size` and `bi_vectorize_filter`; many constraints are split between pattern rewriting and generic bit-size/vector passes.

### FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/bir.c`
- **Purpose:** Core BIR utility logic for operand usage, register footprint accounting, side-effect classification, and small canonicalizations.
- **Key symbols/config:**
  - Register accounting: `bi_count_read_registers`, `bi_count_write_registers`, `bi_writemask`.
  - Effect/control helpers: `bi_side_effects`, `bi_reconverge_branches`.
  - CFG traversal helper: `bi_next_clause`.
  - MUX→CSEL canonicalization support: `bi_can_replace_with_csel`, `bi_csel_from_mux`.
- **Dependencies:** `bi_builder.h`, `compiler.h` (IR types/opcode props).
- **Integration role:** Shared low-level semantics used by optimization, scheduling, RA, and DCE passes.
- **Risks:** Opcode-specific special cases are dense; missing updates when opcodes evolve can cause miscompiles (bad liveness/register masks or incorrect DCE).
- **Study notes:** If debugging backend correctness, inspect register count helpers first; many downstream passes assume these are exact.

### FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/cmdline.c`
- **Purpose:** Standalone command-line disassembler for Bifrost/Valhall binaries.
- **Key symbols/config:**
  - Global options: `gpu_id` default `0x72120000`, `verbose`.
  - `disassemble()` loads raw file, optionally unwraps `MBS2` container and `OBJC` chunk, dispatches to `disassemble_bifrost` or `disassemble_valhall`.
  - GPU selection via numeric `--id` or name `--gpu` table.
- **Dependencies:** disassembler libs (`bifrost/disassemble.h`, `valhall/disassemble.h`), `pan_props` for `pan_arch`, `os_read_file`.
- **Integration role:** Developer/debugging tool for inspecting compiled shader binaries outside driver runtime.
- **Risks:**
  - CLI parsing is somewhat brittle (short opts/long opts mismatch patterns; positional indexing via `argv[optind + 1]` is easy to misuse).
  - GPU name table is fixed-size/manual; can lag newer parts.
- **Study notes:** Useful for validating codegen quickly; ensure input format expectations (`MBS2` vs raw ISA stream) are met.

### FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/compiler.h`
- **Purpose:** Central Bifrost IR API/types header: instruction model, indices/swizzles, CFG/block/clause structures, iterators, pass declarations, compile entrypoints.
- **Key symbols/config:**
  - Core types: `bi_index`, `bi_instr`, `bi_block`, `bi_clause`, `bi_context`.
  - Swizzle system (`enum bi_swizzle`) + helpers for compose/apply/replication tests.
  - Source/dest constructors and equivalence helpers (`bi_imm_*`, `bi_is_*`, `bi_replace_index`, etc.).
  - Preload register mapping (`bi_preload_reg`) and IDVS mode enum.
  - Extensive iterator macros and builder cursor API (`bi_builder_insert`, cursor helpers).
  - Declares nearly all backend passes, RA/liveness, pack/disasm interfaces.
- **Dependencies:** NIR headers, Panfrost compiler interfaces, generated opcode enums/props, utility libs.
- **Integration role:** Contract layer tying together NIR lowering, BIR transforms, scheduling, RA, and ISA emission.
- **Risks:**
  - Large union-heavy `bi_instr` is error-prone; opcode-dependent field interpretation must stay synchronized with opcode metadata.
  - Macro-heavy iteration/cursor patterns can hide control-flow mistakes.
  - Any change here has wide blast radius across backend.
- **Study notes:** Learn `bi_index` semantics + swizzle helpers first; most transformations manipulate these abstractions directly.

### FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/gen_disasm.py`
- **Purpose:** Generates C disassembler decode/print code from ISA descriptions.
- **Key symbols/config:**
  - Parsing/expansion: `parse_instructions`, `expand_states`.
  - Decode strategy: exact-bit mask matching + derived-field reserved checks + priority by mask specificity.
  - LUT generation for derived/indirect modifiers (`build_lut`, `invert_lut`).
  - Emits per-op disasm functions and top-level `bi_disasm_fma`/`bi_disasm_add`.
- **Dependencies:** `bifrost_isa.py`, `mako`, ISA XML.
- **Integration role:** Build-time codegen for human-readable disassembly tooling.
- **Risks:**
  - Uses `eval` for generated predicate lambdas; acceptable in trusted build context but brittle if inputs are corrupted.
  - Assumes unambiguous encoding; asserts will fail if ISA metadata conflicts.
- **Study notes:** Good reference for understanding encoding constraints and derived modifier logic.

### FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/meson.build`
- **Purpose:** Build graph for Bifrost backend libraries and generated sources.
- **Key symbols/config:**
  - Defines `libpanfrost_bifrost_files` source set.
  - Custom codegen targets: `bifrost_gen_disasm.c`, `bi_opcodes.c/h`, `bi_swizzles.c`, `bi_printer.c`, `bi_packer.c`, `bi_builder.h`, `bifrost_nir_algebraic.c`.
  - Produces static libs: `panfrost_bifrost_disasm`, `panfrost_bifrost`.
- **Dependencies:** Python generator scripts, ISA XML inputs, NIR dependencies, Valhall subdir outputs.
- **Integration role:** Orchestrates compilation of handwritten + generated backend components.
- **Risks:** Generator input/output coupling is tight; small script/schema changes can break many targets. `build_by_default : false` means consumers must link explicitly.
- **Study notes:** If touching generator scripts, validate this file’s target dependencies first to avoid stale generated code.

### FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/nodearray.h`
- **Purpose:** Inline hybrid sparse/dense associative array for node-indexed `uint16` values, optimized for small sparse sets with fallback to dense storage.
- **Key symbols/config:**
  - Types: `nodearray`, `nodearray_sparse`, `nodearray_value`.
  - Mode check: `nodearray_is_sparse()` via `sparse_capacity != ~0U`.
  - Core operation: `nodearray_orr()` (`elem |= value`) with binary-search insertion in sparse mode and conversion threshold to dense mode.
  - Sparse encode/decode helpers and iterators/macros.
- **Dependencies:** C stdlib/memory ops and alignment macro `ALIGN_POT`.
- **Integration role:** Utility container likely used in dataflow/liveness-style analyses where default-zero semantics are useful.
- **Risks:**
  - Manual memory management/reallocation logic in header-inline code is performance-focused but easy to misuse.
  - Threshold heuristics (`max_sparse`, `max/4`) can affect memory/perf tradeoff.
- **Study notes:** Understand sparse ordering invariant and `nodearray_sparse_search`; correctness of insertion/upgrade path depends on it.

