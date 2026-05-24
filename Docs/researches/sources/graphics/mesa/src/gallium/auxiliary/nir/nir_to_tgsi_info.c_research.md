# Research: sources/graphics/mesa/src/gallium/auxiliary/nir/nir_to_tgsi_info.c

Source group: `group-020988-3f09b3adc9ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/auxiliary/nir/nir_draw_helpers.c`
- **Purpose**: NIR lowering helpers for legacy draw-style fragment effects: polygon stipple (`pstipple`), anti-aliased line (`aaline`), anti-aliased point (`aapoint`), ported from TGSI-era transforms.
- **Important symbols/config**:
  - `nir_lower_pstipple_fs`: injects a hidden sampler uniform (`stipple_tex`), samples using `frag_coord.xy / 32`, discards when sampled alpha is zero.
  - `nir_lower_aaline_fs` + `lower_aaline_instr`: adds a new FS input varying (`aaline`) and rewrites color-output alpha by computed line/stipple coverage.
  - `nir_lower_aapoint_fs` + `nir_lower_aapoint_impl`: adds FS input varying (`aapoint`), computes radial distance coverage, does `discard_if`, modulates output alpha.
  - `bool_type` handling supports `nir_type_bool1`/`nir_type_bool32`; `aapoint` also has `nir_type_float32` fallback path.
- **Dependencies**: NIR builder/intrinsics, GLSL type helpers, TGSI varying index helper (`tgsi_get_generic_gl_varying_index`).
- **Integration role**: Pre-translation shader rewriting in Gallium paths that still rely on draw/TGSI behavior compatibility.
- **Risks**:
  - `fixedUnit` parameter in `nir_lower_pstipple_fs` is unused in this code path.
  - Appends new varyings by “highest location + 1”; correctness relies on upstream location management.
  - Inserts discard operations (`uses_discard`), which can affect early-z/perf.
- **Study notes**: This file is a compatibility bridge layer, not generic NIR optimization.

## `sources/graphics/mesa/src/gallium/auxiliary/nir/nir_draw_helpers.h`
- **Purpose**: Public interface for draw helper lowerings.
- **Important symbols/config**:
  - Declares `nir_lower_pstipple_fs`, `nir_lower_aaline_fs`, `nir_lower_aapoint_fs`.
  - Exposes `nir_alu_type`-driven boolean mode selection to callers.
- **Dependencies**: Forward declarations only (`nir_shader`, `nir_variable`), C/C++ guards.
- **Integration role**: Called by drivers/state-tracker components that need these legacy FS effects.
- **Risks**: API includes `fixedUnit` in `nir_lower_pstipple_fs`; implementation currently doesn’t use it, so caller expectations must match real behavior.
- **Study notes**: Thin header; behavior is entirely in `.c`.

## `sources/graphics/mesa/src/gallium/auxiliary/nir/nir_to_tgsi.c`
- **Purpose**: Full NIR→TGSI compiler backend, including NIR lowering/optimization pipeline, TGSI instruction selection, register handling, and final token emission.
- **Important symbols/config**:
  - Core compiler state: `struct ntt_compile`.
  - Emission path split:
    - Build intermediate `ntt_insn` per NIR block (`ntt_emit_*` family),
    - Run liveness + temp register allocation (`ntt_live_regs`, `ntt_allocate_regs`),
    - Serialize to `ureg` TGSI tokens (`ntt_emit_*_ureg`).
  - Major translators: `ntt_emit_alu`, `ntt_emit_intrinsic`, `ntt_emit_texture`, `ntt_emit_mem`, `ntt_emit_image_load_store`.
  - Pipeline control: `nir_to_tgsi_options(...)`, `ntt_fix_nir_options`, `ntt_optimize_nir`.
  - Compatibility lowerings: txp/tex arg packing, 64-bit split-to-vec2 strategy, atomic pre-dec lowering, bool/int lowering variants for non-native integer hardware.
- **Dependencies**: NIR core + legacy helpers, TGSI ureg/opcode metadata/parser, Gallium `pipe_screen` caps, utility libs (`u_dynarray`, bitsets, hash tables, ralloc).
- **Integration role**:
  - Converts NIR shader IR to TGSI tokens for TGSI-dependent drivers/emulators (notably legacy/virtualized paths).
  - Also exposes `pipe_shader_state_to_tgsi_tokens`.
- **Risks**:
  - Large cap-dependent behavior surface; subtle driver-specific workarounds (many virgl notes).
  - 64-bit handling is constrained and heavily lowered/scalarized; regressions likely around component/writemask mapping.
  - Complex RA/liveness logic over custom intermediate; fragile if opcode metadata assumptions shift.
  - Multiple “UNREACHABLE” paths assume earlier lowerings always ran.
- **Study notes**:
  - Read in layers: NIR pre-lowering pipeline → per-instr translation → RA/liveness → ureg emission.
  - Track where behavior diverges for `native_integers` false; many special cases live there.

## `sources/graphics/mesa/src/gallium/auxiliary/nir/nir_to_tgsi.h`
- **Purpose**: API contract for NIR→TGSI translation.
- **Important symbols/config**:
  - `struct nir_to_tgsi_options` toggles (`lower_cmp`, `lower_fabs`, `unoptimized_ra`, `lower_ssbo_bindings`, `non_compute_membar_needs_all_modes`, `keep_double_immediates`, `ubo_vec4_max`).
  - Entry points: `nir_to_tgsi`, `nir_to_tgsi_options`, `pipe_shader_state_to_tgsi_tokens`.
  - Exports `nir_to_tgsi_compiler_options`.
- **Dependencies**: Gallium pipe defs, NIR forward declarations.
- **Integration role**: Stable interface for callers selecting default vs tuned translation behavior.
- **Risks**: Option interactions are non-trivial; some flags are compatibility workarounds, not pure optimizations.
- **Study notes**: Use this header to map external knobs to the large logic in `nir_to_tgsi.c`.

## `sources/graphics/mesa/src/gallium/auxiliary/nir/nir_to_tgsi_info.c`
- **Purpose**: Scans NIR shaders to populate `tgsi_shader_info` metadata (semantics, interpolation, resource usage, side effects, properties).
- **Important symbols/config**:
  - `nir_tgsi_scan_shader`: main scanner.
  - `scan_instruction`: per-instruction feature/side-effect detection (`uses_*`, `writes_memory`, opcode counts).
  - `gather_usage` helpers: derive FS input component usage masks from deref paths, including compact/64-bit cases.
- **Dependencies**: NIR deref/path APIs, TGSI semantic mapping (`tgsi_from_mesa`), TGSI scan info struct, util math/prim helpers.
- **Integration role**: Feeds TGSI-side metadata required for linking, declaration setup, and driver behavior decisions.
- **Risks**:
  - Usage-mask derivation across nested derefs/indirects is subtle and easy to mis-handle.
  - Stage-specific semantic/property logic is broad; omissions can silently miscompile.
  - Uses fixed-size bit masks (`uint64_t processed_inputs/outputs`), so assumptions about max tracked slots matter.
- **Study notes**: Good place to understand how NIR shader IO turns into TGSI semantic/interpolation metadata.

## `sources/graphics/mesa/src/gallium/auxiliary/nir/nir_to_tgsi_info.h`
- **Purpose**: Declaration wrapper for NIR→TGSI shader-info scan utility.
- **Important symbols/config**:
  - `nir_tgsi_scan_shader(...)` is conditionally available via `#if DRAW_LLVM_AVAILABLE`.
  - Stub inline no-op when DRAW LLVM path is not built.
- **Dependencies**: Build-time macro `DRAW_LLVM_AVAILABLE`, forward declarations.
- **Integration role**: Keeps callers buildable across configurations where llvmpipe/draw LLVM path is absent.
- **Risks**: Silent no-op in non-LLVM builds can hide missing metadata if callers assume scan always runs.
- **Study notes**: This is build-configuration plumbing, not runtime logic.

## `sources/graphics/mesa/src/gallium/auxiliary/nir/pipe_nir.h`
- **Purpose**: Inline helper to create Gallium shader state objects directly from a `nir_shader`.
- **Important symbols/config**:
  - `pipe_shader_from_nir(struct pipe_context*, nir_shader*)` dispatches by `nir->info.stage`.
  - Graphics stages call `create_*_state`; compute/kernel maps to `pipe_compute_state` with `static_shared_mem = nir->info.shared_size`.
- **Dependencies**: Gallium `pipe_context` creation hooks, shader stage enums, NIR shader info.
- **Integration role**: Small adapter used by frontends/drivers to hand NIR to Gallium in a stage-correct way.
- **Risks**:
  - Assumes `pipe_context` supports all stage creation callbacks used.
  - `MESA_SHADER_KERNEL` shares compute creation path; correctness depends on backend expectations.
- **Study notes**: Minimal but central convenience function for NIR-first submission paths.

