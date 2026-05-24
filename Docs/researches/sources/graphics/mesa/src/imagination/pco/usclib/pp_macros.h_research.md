# Research: sources/graphics/mesa/src/imagination/pco/usclib/pp_macros.h

Source group: `group-021440-a2ab07b20294`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imagination/pco/usclib/common.cl`

- **Purpose**
  - Defines small reusable USC library kernels for PCO: no-op VS/FS/CS, passthrough VS variants, query management CS kernels, shared-register load/store helpers, and an IDFWDF fence helper kernel.

- **Important symbols / configuration**
  - Kernel entrypoints: `vs_nop_common`, `fs_nop_common`, `cs_nop_common`, `vs_passthrough_common`, `vs_passthrough_rta_common`, `cs_query_availability_common`, `cs_query_copy_common`, `cs_query_reset_common`, `cs_store_sr_1024_common`, `cs_load_sr_256_common`, `cs_load_sr_16_common`, `cs_idfwdf_common`.
  - Internal helpers: `query_calc_global_id()`, `load_store_sr(...)`.
  - Heavy use of preamble-defined constants (`PVR_QUERY_*`, `PVR_LOAD_STORE_SR_*`, `PVR_IDFWDF_*`) and Vulkan query flags (`VK_QUERY_RESULT_*`).
  - `KERNEL(1)` vs `KERNEL(32)` encodes launch shape/workgroup assumptions.

- **Dependencies**
  - `libcl.h` API wrappers (`nir_*_pco` intrinsics/macros), and `compiler/libcl/libcl_vk.h` for Vulkan-related constants.
  - Relies on driver-side preamble/vtxin payload layout correctness.

- **Integration role**
  - This is core device-side “utility shader” logic likely compiled once and dispatched by the PCO backend for common runtime tasks (query ops, state save/restore, synchronization fences, simple pass-through stages).

- **Risks**
  - Multiple TODOs indicate incomplete behavior: parameter passing, common query ID path, 64-bit write lane ordering checks, multicore address offsetting, and texture flag/range emission.
  - `load_store_sr()` updates `size_remaining_dw` and `offset` by `block_size_dw` rather than `burst_len`; correctness depends on strict size alignment assumptions.
  - Query copy behavior depends on flag combinations and availability semantics; subtle regressions possible in partial/64-bit/with-availability modes.

- **Study notes**
  - Track where `PVR_QUERY_*`/`PVR_LOAD_STORE_SR_*` are defined and populated on CPU side.
  - Verify DMA store argument packing from `nir_dma_st_pco(...)` macro expansion.
  - Validate hardware meaning of `burst_len == 0` for 1024-dword path.

---

## `sources/graphics/mesa/src/imagination/pco/usclib/libcl.h`

- **Purpose**
  - Declares the PCO-specific libcl intrinsic surface used by `.cl` utility shaders.

- **Important symbols / configuration**
  - Memory/sync primitives: `nir_mutex_pco`, `nir_load/store_ssbo`, `nir_load/store_shared`.
  - PCO IO primitives: `nir_load_vtxin_pco`, `nir_load_coeff_pco`, `nir_load_preamble`, `nir_store_preamble_dynamic`.
  - DMA/shreg primitives: `nir_dma_ld_pco`, `nir_dma_st_pco`, `nir_dma_st_shregs_pco`, `nir_dma_ld_shregs_pco`.
  - Math/address helpers: `nir_uadd64_32`, `nir_umad64_32`, `nir_imad`, `nir_umax`.
  - Texture/sample primitive: `nir_smp_pco`.
  - Macro dispatch layer (`CAT2`, `SELECT_NAME`, `NUM_ARGS_PLUS_2`) provides arity-based overload emulation.

- **Dependencies**
  - Includes PVR interface/types and shader enums: `pvr_iface.h`, `compiler/libcl/libcl.h`, `shader_enums.h`, `pco_common.h`, `pp_macros.h`.

- **Integration role**
  - Acts as the ABI contract between high-level USC helper code and lower-level NIR/libcl lowering.

- **Risks**
  - Macro-heavy overload dispatch can hide type/arity mistakes until compile-time diagnostics are non-obvious.
  - ABI drift risk if intrinsic signatures change in backend lowering without synchronized header updates.

- **Study notes**
  - Follow generated/lowered implementations of each `nir_*_pco` symbol to confirm exact side effects and flag semantics.
  - Check how `nir_dma_st_pco` packs addr+data for 1-word vs 2-word stores.

---

## `sources/graphics/mesa/src/imagination/pco/usclib/meson.build`

- **Purpose**
  - Build pipeline for PCO USC library sources into SPIR-V and then generated C++/header artifacts.

- **Important symbols / configuration**
  - Source set: `common.cl`, `sync.cl`, `tex.cl`.
  - `custom_target('pco_usclib.spv', ...)` uses `prog_mesa_clc` with several include paths and `cl_args`.
  - `custom_target('pco_usclib.h', ...)` runs `prog_vtn_bindgen2` to emit `pco_usclib.cpp` and `pco_usclib.h`.
  - Declares `idep_pco_usclib` dependency with generated sources and local include dir.

- **Dependencies**
  - Build-time tools: `prog_mesa_clc`, `prog_vtn_bindgen2`.
  - Build deps: `pco_pygen_sources`, `pvr_xml_pack`.

- **Integration role**
  - Bridges CL utility code into compile-time embedded artifacts consumed by the PCO driver/compiler.

- **Risks**
  - Include-path ordering sensitivity can cause wrong header resolution.
  - Regeneration/dependency issues if depfile handling or tool inputs change.

- **Study notes**
  - Confirm where `pco_usclib.cpp/.h` are consumed in the driver and how kernel symbols are looked up.

---

## `sources/graphics/mesa/src/imagination/pco/usclib/pp_macros.h`

- **Purpose**
  - Provides preprocessor metaprogramming helpers for argument counting and function-name selection.

- **Important symbols / configuration**
  - `NUM_ARGS(...)`, `NUM_ARGS_PLUS_2(...)` count variadic macro arguments.
  - Token concatenation: `CAT2`, `CAT3`.
  - `SELECT_NAME(f, sep, ...)` builds symbol names like `foo__N` for overload routing.

- **Dependencies**
  - Standalone macro utility, consumed by `libcl.h` dispatch macros.

- **Integration role**
  - Enables arity-based pseudo-overloading for intrinsic wrappers (`nir_load_*`, `nir_dma_*`).

- **Risks**
  - Variadic macro edge cases (empty args, compiler differences) can break dispatch.
  - Hardcoded max-argument table limits extension flexibility.

- **Study notes**
  - Good to preprocess one translation unit (`-E`) to inspect final expanded calls for debugging.

---

## `sources/graphics/mesa/src/imagination/pco/usclib/sync.cl`

- **Purpose**
  - Synchronization/atomic-emulation helpers for environments lacking native atomic support in this path.

- **Important symbols / configuration**
  - `usclib_foreach_instance_atomic()` macro: mutex lock + per-instance serialized loop.
  - Atomic emulation functions:
    - `usclib_emu_ssbo_atomic_comp_swap(...)`
    - `usclib_emu_global_atomic_comp_swap(...)`
  - Barrier helper: `usclib_barrier(num_slots, counter_offset)`.
  - WG memory init: `usclib_zero_init_wg_mem(count)`.
  - Uses `PCO_MUTEX_ID_ATOMIC_EMU`, `PCO_MUTEX_ID_BARRIER`, and `ROGUE_MAX_INSTANCES_PER_TASK`.

- **Dependencies**
  - `libcl.h` intrinsics, plus HW defs from `csbgen/rogue/cdm.h` and `hwdef/rogue_hw_defs.h`.

- **Integration role**
  - Supplies correctness-first synchronization fallback logic for compute/workgroup operations.

- **Risks**
  - Performance bottleneck from full serialization around atomics.
  - Barrier correctness depends on accurate `num_slots` and all participants reaching the barrier; mismatch can deadlock/spin.
  - Mutex release/wakeup behavior is hardware-contract-sensitive.

- **Study notes**
  - Verify call sites to ensure barrier participant count and counter offset are consistent across kernels.

---

## `sources/graphics/mesa/src/imagination/pco/usclib/tex.cl`

- **Purpose**
  - Texture/sampler state decoding utilities and texture-layout math used by USC library code.

- **Important symbols / configuration**
  - State introspection:
    - `usclib_tex_state_levels`, `usclib_tex_state_samples`, `usclib_tex_state_address`, `usclib_tex_state_array_max`, `usclib_tex_state_base_level`.
    - `usclib_smp_state_mipfilter`.
  - Size/LOD helpers:
    - `usclib_tex_state_size(...)`
    - `usclib_tex_lod_dval_post_clamp_resource_to_view_space(...)`
  - Addressing/layout:
    - `usclib_twiddle3d(coords, size)` computes twiddled 3D offset.

- **Dependencies**
  - Packed-field unpackers from `csbgen/rogue/texstate.h`.
  - Math helpers from `util/u_math.h` and `libcl.h` intrinsics (`nir_umax`).

- **Integration role**
  - Centralizes hardware texture-state interpretation and layout logic to keep compiler-generated shader paths consistent.

- **Risks**
  - Subtle off-by-one handling (`width+1`, `height+1`, `depth+1`) must stay aligned with hardware encoding conventions.
  - Cube/image array dimension remapping logic is branchy and easy to regress.
  - `usclib_twiddle3d` is complex and TODO-marked as optimization target; correctness/perf should be regression-tested.

- **Study notes**
  - Cross-check unpacked struct fields against Rogue spec docs and generated XML pack/unpack sources.
  - Add focused tests for mip/baselevel interactions and cube-array image sizing.

