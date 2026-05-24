# Research: sources/graphics/mesa/src/broadcom/compiler/nir_to_vir.c

Source group: `group-020816-710eaf28d6c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/broadcom/compiler/meson.build`

### Purpose
Build definition for the Broadcom V3D compiler static library inside Mesa, including source list, generated sources, include paths, and link-time dependencies.

### Important symbols / configuration
- `libbroadcom_compiler_files`: core compiler sources (`nir_to_vir.c`, VIR opts, register allocation, QPU emission, NIR lowering helpers).
- `v3d_nir_lower_algebraic_c`: `custom_target` generating `v3d_nir_lower_algebraic.c` from Python script.
- `libbroadcom_compiler`: `static_library(...)` with:
  - sources: file list + `v3d_xml_pack` + generated algebraic source
  - include dirs: Mesa core, Gallium, Broadcom dirs
  - `dependencies`: `dep_libdrm`, `dep_valgrind`, `idep_nir_headers`, `idep_mesautil`
  - `gnu_symbol_visibility: 'hidden'`
  - `build_by_default: false`
- `v3d_libs += libbroadcom_compiler`: exports this lib to the broader V3D build aggregate.

### Dependencies
- Build-time Python + NIR algebraic dependency files.
- Mesa internal include/dependency graph (NIR headers, utility libs).
- External runtime/dev deps: libdrm, valgrind headers/support.

### Integration role
This file is the entry point that wires Broadcom compiler components into Mesa’s meson DAG; it controls whether codegen/lowering pieces are compiled and linked into V3D driver artifacts.

### Risks
- Generated source (`v3d_nir_lower_algebraic.c`) is a single-point build dependency; script/dep mismatch can break builds.
- `build_by_default: false` means missing linkage can silently exclude compiler if not pulled by parent targets.
- Hidden symbol visibility can expose unresolved internal-link assumptions if code expects default visibility.

### Study notes
- Track source membership changes here when adding/removing compiler passes.
- Verify custom target inputs when debugging stale/generated algebraic lowering behavior.
- Cross-check `v3d_libs` consumers in parent meson files to confirm inclusion path.

---

## `sources/graphics/mesa/src/broadcom/compiler/nir_to_vir.c`

### Purpose
Main lowering/translation unit from NIR to V3D VIR, plus late-stage orchestration: NIR optimization, VIR emission per stage, TMU/TLB/VPM sequencing, control-flow lowering, and handoff to register allocation and final QPU assembly.

### Important symbols / configuration
- Pipeline entry points:
  - `v3d_optimize_nir(...)`: iterative NIR pass pipeline (scalarization, CSE, DCE, peephole, loop opts, vectorize, unroll, sink, etc.).
  - `nir_to_vir(...)`: stage setup + input/output setup + function/body emission.
  - `v3d_nir_to_vir(...)`: full compile driver including debug dumps, end-of-shader emission, VIR opts, RA retry loop, final `v3d_vir_to_qpu(...)`.
- TMU general path and pipelining:
  - `ntq_emit_tmu_general`, `ntq_flush_tmu`, `ntq_add_pending_tmu_flush`, `ntq_tmu_fifo_overflow`.
  - Atomic op mapping (`v3d_general_tmu_op_for_atomic`, `v3d_tmu_get_type_from_op`).
- NIR emission core:
  - `ntq_emit_alu`, `ntq_emit_intrinsic`, `ntq_emit_tex`, `ntq_emit_load_input`, `ntq_store_def`, `ntq_get_src`.
- Control flow lowering:
  - Uniform vs nonuniform IF/loop paths (`ntq_emit_uniform_if`, `ntq_emit_nonuniform_if`, `ntq_emit_uniform_loop`, `ntq_emit_nonuniform_loop`).
  - Execution-mask tracking via `c->execute`.
- Stage-specific epilogues:
  - `emit_frag_end`, `emit_vert_end`, `emit_geom_end`.
- Thread-switch / scoreboard handling:
  - `vir_emit_thrsw`, `vir_emit_last_thrsw`, `vir_restore_last_thrsw`, `vir_remove_thrsw`.
- RA resilience:
  - On allocation failure: reduce `c->threads`, retry, possibly remove THRSW when single-threaded.

### Dependencies
- Mesa util + NIR infrastructure (`nir.h`, `nir_builder.h`, hash/ralloc/util helpers).
- V3D compiler/private interfaces (`v3d_compiler.h`, device info, packet packing headers).
- Downstream modules in this compiler directory: VIR optimizers, RA, VIR-to-QPU backend.

### Integration role
Acts as the central semantic bridge from frontend NIR IR to backend V3D machine-oriented VIR. It coordinates correctness-sensitive hardware protocols (TMU/TLB/VPM/barriers), shader-stage ABI/payload handling, and prepares IR shape for allocation/assembly passes.

### Risks
- High correctness sensitivity around TMU queueing/flush timing and control-flow interaction.
- Scoreboard/thread-switch ordering around TLB reads/writes can hang hardware if violated.
- Many `assert`/`UNREACHABLE`/`abort` paths: malformed or newly introduced NIR patterns can hard-fail.
- Nonuniform control-flow plus unifa/register-derived offsets is explicitly guarded due to known unsafe behavior.
- RA fallback changes thread count and can alter performance/behavioral timing characteristics.

### Study notes
- Read in this order for comprehension:
  1. `v3d_nir_to_vir` (top-level flow)
  2. `nir_to_vir` (stage setup)
  3. `ntq_emit_intrinsic` / `ntq_emit_alu` (instruction mapping)
  4. TMU helpers (`ntq_emit_tmu_general` + flush logic)
  5. control-flow emitters
  6. RA retry/finalization block
- When debugging shader miscompiles, correlate:
  - NIR pass effects (`v3d_optimize_nir`)
  - TMU dependency flushes (`ntq_get_src` forcing flushes)
  - end-of-shader TLB/VPM emission and last-THRSW handling.

