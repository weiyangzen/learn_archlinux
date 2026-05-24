# Research: sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_tgsi_soa.c

Source group: `group-020985-f112fd27925d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_tgsi_soa.c`

- **Purpose:** Core TGSI-to-LLVM SoA translator for Gallium/llvmpipe. It wires TGSI instruction decoding to LLVM IR emission, including control flow, register I/O, texturing, memory/image ops, atomics, and shader-stage-specific hooks.
- **Important symbols/configuration:** `lp_build_tgsi_soa` (main entry), opcode emitters (`*_emit`), fetch/store backends (`emit_fetch_*`, `emit_store_*`), execution-mask/control-flow helpers (`lp_exec_*`, `mask_vec`), resource ops (`emit_tex`, `emit_sample`, `load_emit`, `store_emit`, `atomic_emit`), stage interfaces (`gs_iface`, `tcs_iface`, `tes_iface`), and debug toggles `DEBUG_EXECUTION`, `DUMP_GS_EMITS`.
- **Dependencies:** Heavy use of TGSI metadata/parsing (`tgsi_*`), Gallivm/lp_build helpers (`lp_bld_*`), LLVM C API (`LLVMBuild*`, types, atomics), and callback interfaces for sampler/image/tessellation/geometry.
- **Integration role:** This is the orchestration layer between parsed TGSI bytecode and backend-specific runtime hooks. It initializes build contexts, configures per-op actions, allocates/normalizes register storage (inline vs indirect arrays), and emits prologue/epilogue behavior per shader stage.
- **Risks/fragility:**
  - Control-flow masking is complex (switch/default deferral, call/ret stacks, nested loops); subtle bugs can silently miscompile divergent paths.
  - Many safety checks are `assert`-based; release builds may not guard invalid IR/state.
  - Gather/scatter and SSBO/shared paths are lane-scalarized loops, with potential performance and correctness sensitivity.
  - 64-bit values are split/packed across channels; writemask/channel handling is easy to break.
  - Constant-buffer OOB semantics rely on caller-provided valid fallback buffers (explicitly documented in comments).
  - LLVM API evolution (opaque pointers, atomic semantics) can break assumptions.
- **Study notes:** Read in this order: `lp_build_tgsi_soa` setup table -> fetch/store family -> control-flow mask helpers -> texture/image/memory emitters -> stage-specific overrides -> prologue/epilogue. Track one opcode end-to-end (for example `TGSI_OPCODE_SAMPLE_D`) to understand dataflow plus mask interaction.

---

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_type.c`

- **Purpose:** Type utility implementation for Gallivm: maps `lp_type` to LLVM types, validates LLVM values/types, initializes `lp_build_context`, and provides debug/introspection helpers.
- **Important symbols/configuration:** `lp_build_elem_type`, `lp_build_vec_type`, `lp_check_elem_type`, `lp_check_vec_type`, `lp_sizeof_llvm_type`, `lp_build_context_init`, `lp_build_count_ir_module`. FP16 behavior is gated by `lp_has_fp16()`.
- **Dependencies:** LLVM C Core type/value APIs, Gallivm state/context, and shared limits/constants from `lp_bld_limits.h`.
- **Integration role:** Foundational utility used across builder code to keep scalar/vector/int/float typing coherent and to precompute common constants (`undef`, `zero`, `one`) per context.
- **Risks/fragility:**
  - `lp_sizeof_llvm_type` handles a limited LLVM type-kind set and asserts on unexpected kinds.
  - Type checks rely on fixed LLVM kind expectations; backend/API changes can cause brittle failures.
  - Minor logging inconsistency (`printf` vs `debug_printf`) suggests uneven diagnostics paths.
- **Study notes:** Pair with all callsites of `lp_build_context_init`; many later codepaths assume its `vec_type/int_vec_type/zero/one` invariants.

---

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_type.h`

- **Purpose:** Public type model and helpers for SIMD/vector typing in Gallivm.
- **Important symbols/configuration:** `struct lp_type` bitfields (`floating`, `fixed`, `sign`, `norm`, preservation flags, `width`, `length`), vector limits (`LP_MAX_VECTOR_WIDTH=512`, `LP_MAX_VECTOR_LENGTH`, `LP_MIN_VECTOR_ALIGN`), runtime width `lp_native_vector_width`, `struct lp_build_context`, inline constructors (`lp_type_float_vec`, `lp_type_int_vec`, etc.), and format-to-type conversion helpers.
- **Dependencies:** LLVM C headers and Gallium format metadata (`util/format/u_format.h`).
- **Integration role:** Contract layer shared by all Gallivm builders. It standardizes how arithmetic semantics and vector layout are represented before LLVM IR emission.
- **Risks/fragility:**
  - Bitfield-based type metadata is compact but easy to misuse if flags are partially initialized.
  - `length`/`width` assumptions are strict; bad combinations can propagate deep into IR generation.
  - Documentation/comments indicate semantic subtleties (signed-zero/nan preservation) that require consistent downstream enforcement.
- **Study notes:** Treat this as the schema for all `lp_build_*` code. When debugging type issues, validate `lp_type` creation first, then check `lp_check_*` and context init outputs.

