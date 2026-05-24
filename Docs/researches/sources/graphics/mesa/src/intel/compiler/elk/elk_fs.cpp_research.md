# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_fs.cpp

Source group: `group-021494-d5340b6bf051`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_fs.cpp`

### Purpose
- Core Intel ELK fragment-style backend driver file: owns IR instruction objects (`elk_fs_inst`, `elk_fs_reg`), mid-end optimization/lowering pipeline, and stage compile orchestration.
- Bridges from NIR-lowered shader IR to backend-ready instruction streams, then hands off to codegen (`elk_fs_generator`).

### Important symbols and configuration
- `elk_fs_inst`:
  - Instruction metadata, src/dst sizing, flag read/write tracking, payload/control-source classification.
  - Hazard logic (`has_source_and_destination_hazard`, partial writes, SIMD/source-region rules).
- `elk_fs_reg`:
  - Register file abstraction (`VGRF`, `ATTR`, `UNIFORM`, `ARF`, etc.), stride/contiguity/size math.
- `elk_fs_visitor`:
  - Main compiler pass host. Key pipelines:
    - `optimize()` pass loop (algebraic, CSE, copy-prop, DCE, SIMD lowering, payload lowering, integer mul lowering, regioning/minmax/sub_sat lowering, etc.).
    - Stage entry flows: `run_vs`, `run_tcs`, `run_tes`, `run_gs`, `run_fs`, `run_cs`.
    - Register allocation flow: scheduling mode trials, pressure tracking, spill decisions, post-RA scheduling.
- SIMD/ISA constraint logic:
  - `get_fpu_lowered_simd_width`, `get_sampler_lowered_simd_width`, `get_lowered_simd_width`.
  - Centralizes hardware generation/platform restrictions and PRM-based workarounds.
- FS/CS compile entry points:
  - `elk_compile_fs`, `elk_compile_cs` choose SIMD variants, manage uniform sharing across variants, emit final machine code, update `prog_data`.
- Device/config knobs used heavily:
  - `devinfo->ver/verx10/platform`, debug flags, shader keys (`elk_fs_prog_key`, `elk_cs_prog_key`), `prog_data` capability/state bits.

### Dependencies
- Internal compiler modules: EU ISA helpers, CFG/live variable analysis, dead control flow, builders, NIR lowering helpers, register alloc/scheduler infrastructure.
- NIR and Mesa shader metadata (`nir_shader`, interpolation modes, system values).
- Intel device/workaround/debug plumbing (`intel_device_info`, `intel_wa`, debug macros).

### Integration role
- This is the backend “control tower” for Intel ELK shader compilation:
  - Consumes NIR + key + device info.
  - Produces staged backend IR optimized for hardware constraints.
  - Performs payload/URB/constant assignment and hardware workaround insertion.
  - Selects SIMD widths and emits final ISA through generator.
- Populates program data consumed by later driver state programming (dispatch mode, GRF starts, scratch, interpolation/barycentric flags, push constants, etc.).

### Risks and fragile areas
- Pass-order sensitivity: many optimizations depend on exact sequencing (`lower_*` vs `copy-prop` vs `DCE`).
- Hardware-generation branching is dense; small condition mistakes can silently miscompile only specific gens/platforms.
- Hazard/workaround code paths (send deps, flag deps, COMPR4, mixed-float and packed modes) are correctness-critical and easy to regress.
- SIMD lowering + zip/unzip transformations can affect predication, residency payload handling, and register pressure.
- Register allocation heuristics may trade throughput vs spill risk; behavior changes with scheduling mode and shader shape.

### Study notes
- Start with `optimize()` to understand pass graph and fixed-point loop.
- Then read `get_lowered_simd_width*` + `lower_simd_width()` for legality/lowering model.
- Next inspect `allocate_registers()` and scheduling fallback logic.
- For stage behavior, compare `run_fs()` and `elk_compile_fs()` (multi-SIMD compilation, throughput-based selection).
- For compute specifics, study `elk_compile_cs()` and `cs_fill_push_const_info()`.


