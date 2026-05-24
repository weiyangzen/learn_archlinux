# Research: sources/graphics/mesa/src/amd/llvm/ac_llvm_helper.cpp

Source group: `group-020738-c253cd084a90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/llvm/ac_llvm_build.c`

- **Purpose**: Core AMDGPU LLVM IR builder layer for Mesa shaders. It creates typed IR helpers, emits AMDGPU intrinsics, handles shader-stage exports/interpolation/memory ops, and implements wave-level control/dataflow utilities.
- **Important symbols/config**:
  - `ac_llvm_context_init` / `ac_llvm_context_dispose`: initialize LLVM context/module/builder, scalar/vector type cache, constants, metadata IDs, flow stack.
  - Type/bit helpers: `ac_get_elem_bits`, `ac_get_type_size`, `ac_to_integer(_type)`, `ac_to_float(_type)`.
  - Intrinsic plumbing: `ac_build_intrinsic`, `ac_build_type_name_for_intr`.
  - Buffer/image ops: `ac_build_buffer_*`, `ac_build_safe_tbuffer_load`, `ac_build_image_opcode`, cache-flag mapping via `ac_get_llvm_cache_flags`.
  - Wave/subgroup ops: ballot/vote, `readlane`/`writelane`, `mbcnt`, `dpp`, `ds_swizzle`, scan/reduce (`ac_build_inclusive_scan`, `ac_build_exclusive_scan`, `ac_build_reduce`).
  - Control flow stack: `ac_build_ifcc`/`else`/`endif`, loop begin/break/continue/end.
  - Export path: `ac_build_export`, `ac_build_export_null`, `ac_export_mrt_z`.
  - Wait/synchronization: `ac_build_s_barrier`, `ac_build_waitcnt`, optimization barrier inline asm.
- **Dependencies**: Mesa AMD headers (`ac_gpu_info.h`, `ac_shader_util.h`, `ac_nir.h`, `shader_enums.h`, `sid.h`), util helpers (`bitscan`, `u_format`, atomics), LLVM C API. Runtime behavior heavily gated on `gfx_level`, `wave_size`, `LLVM_VERSION_MAJOR`.
- **Integration role**: Shared backend utility used by NIR-to-LLVM translation and shader stage codegen to produce AMDGPU-specific IR that later goes through optimizer/backend in `ac_llvm_helper.cpp`.
- **Risks**:
  - Many generation-specific branches (GFX6..GFX12) and LLVM-version branches; easy to regress older/newer targets.
  - Intrinsic name/type-string construction is brittle to LLVM intrinsic signature changes.
  - `UNREACHABLE`/assert-heavy paths can hard-fail if caller contracts drift.
  - Memory/coherency correctness depends on precise `access` flags and waitcnt/cache flag encoding.
- **Study notes**:
  - Read in slices: context/types -> intrinsic wrapper -> memory/image ops -> wave ops -> control flow.
  - Track contract assumptions in `ac_image_args` asserts; they encode calling invariants.
  - Compare GFX10+ and pre-GFX10 scan/shuffle implementations to understand portability strategy.

## `sources/graphics/mesa/src/amd/llvm/ac_llvm_build.h`

- **Purpose**: Public interface for the IR builder layer in `ac_llvm_build.c`; defines context/state structs, enums, and function prototypes used across AMD shader codegen.
- **Important symbols/config**:
  - Address spaces: `AC_ADDR_SPACE_*` (flat/global/gds/lds/const/const_32bit).
  - Wait flags: `AC_WAIT_*` abstraction (fine-grained on GFX12, coarser on older chips).
  - Central state: `struct ac_llvm_context` with cached types/constants/metadata IDs and shader target info.
  - IR contracts: `struct ac_export_args`, `enum ac_image_opcode`, `enum ac_atomic_op`, `struct ac_image_args`.
  - Calling conventions: `enum ac_llvm_calling_convention` for shader stages.
- **Dependencies**: `ac_llvm_util.h`, shader arg/util headers, `nir_opcodes.h`, LLVM C Core headers.
- **Integration role**: ABI contract between C/C++ helper implementations and all AMD backend users; this is the stable “surface area” for shader IR emission.
- **Risks**:
  - Header/API drift vs implementation (`ac_llvm_build.c`, `ac_llvm_helper.cpp`) can silently break compile or behavior.
  - Bitfield-heavy `ac_image_args` requires strict initialization discipline by callers.
  - Typos in older APIs (`lable_id` params) show legacy naming debt.
- **Study notes**:
  - Use this file as the function index map before diving into implementation.
  - Focus on struct fields in `ac_llvm_context`; they explain most helper assumptions.

## `sources/graphics/mesa/src/amd/llvm/ac_llvm_helper.cpp`

- **Purpose**: C++ bridge to LLVM internals not exposed in pure C API: optimizer pipelines, backend codegen-to-ELF stream, and atomic instruction builders with sync scopes.
- **Important symbols/config**:
  - `ac_llvm_run_atexit_for_destructors`: ordering workaround to avoid LLVM static-dtor/thread teardown crashes.
  - `ac_midend_optimizer`: new pass manager pipeline (`AlwaysInliner`, `SROA`, `LICM`, `SimplifyCFG`, `EarlyCSE`) plus analysis manager lifecycle reset.
  - `ac_backend_optimizer`: legacy pass manager for target codegen/object emission.
  - `raw_memory_ostream`: growable malloc-backed output stream for ELF bytes.
  - Atomic helpers: `ac_build_atomic_rmw`, `ac_build_atomic_cmp_xchg` with explicit sync scope ID.
- **Dependencies**: LLVM C++ IR/pass/codegen APIs, plus Mesa utility macros and `ac_llvm_*` headers.
- **Integration role**: Executes optimization/codegen stages for modules built through `ac_llvm_build.*`; provides lifecycle APIs consumed by `ac_llvm_util.c`.
- **Risks**:
  - Mixed new PM (mid-end) and legacy PM (backend) means LLVM upgrades can break either path.
  - Pass pipeline is intentionally minimal; performance/code quality may depend on external LLVM defaults.
  - Manual buffer growth/ownership in `raw_memory_ostream` must stay memory-safe.
- **Study notes**:
  - Understand why analysis managers are explicitly cleared after each module run.
  - Keep an eye on `#if LLVM_VERSION_MAJOR` branches; they indicate known LLVM API churn points.

## `sources/graphics/mesa/src/amd/llvm/ac_llvm_util.c`

- **Purpose**: LLVM target/compiler lifecycle utilities for AMD backend: one-time target init, target machine creation, compiler object setup/teardown, and function/module attribute helpers.
- **Important symbols/config**:
  - Initialization path: `ac_init_llvm_target`, `ac_init_shared_llvm_once`, `ac_init_llvm_once`.
  - LLVM option setup includes:
    - `-amdgpu-atomic-optimizations=true`
    - `-amdgpu-enable-image-intrinsic-optimizer=false` (explicit GFX12 workaround comment).
  - Target machine creation: `ac_create_target_machine` chooses triple based on `AC_TM_SUPPORTS_SPILL`.
  - Compiler lifecycle: `ac_init_llvm_compiler`, `ac_destroy_llvm_compiler`.
  - Attribute helpers: `ac_get_llvm_attribute`, `ac_add_function_attr`, target-dependent attr setters.
- **Dependencies**: LLVM C support/core APIs, Mesa threading (`c11/threads.h`), AMD family/util headers, helper hooks from `ac_llvm_helper.cpp`.
- **Integration role**: Entry point for creating per-thread LLVM compiler state (`tm`, midend/backend optimizers) used by shader compilation flow.
- **Risks**:
  - Global option parsing and one-time init ordering can create process-wide side effects.
  - Triple/processor validation failures abort compiler setup for unsupported GPUs.
  - Feature flags/workarounds may become stale as LLVM/GFX behavior changes.
- **Study notes**:
  - Start here to trace full compile lifecycle, then jump to helper/build layers.
  - The once-flag split for shared vs static LLVM builds is important for deployment behavior.

## `sources/graphics/mesa/src/amd/llvm/ac_llvm_util.h`

- **Purpose**: Public declarations for LLVM utility/compiler lifecycle APIs and shared enums used by AMD shader LLVM backend.
- **Important symbols/config**:
  - Enums: `ac_call_site_attr`, `ac_target_machine_options`, `ac_float_mode`.
  - Persistent compiler state: `struct ac_llvm_compiler` (`tm`, midend, backend).
  - API surface: init/teardown, module optimize/compile-to-ELF, attribute and target-feature helpers.
  - Inline capability helper: `ac_has_vec3_support`.
- **Dependencies**: AMD family defs, LLVM target machine headers, `llvm-config.h`.
- **Integration role**: Contract consumed by build and utility implementation files and higher-level shader compiler code.
- **Risks**:
  - API-level flags (`AC_TM_CHECK_IR`, float modes) materially affect optimization/debug behavior; misuse can hide or introduce IR issues.
  - Header must stay version-compatible with both C and C++ implementation halves.
- **Study notes**:
  - Treat this as the “compiler control plane” header, complementary to `ac_llvm_build.h` (IR construction plane).

