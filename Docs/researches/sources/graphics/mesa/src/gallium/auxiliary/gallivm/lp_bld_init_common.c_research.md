# Research: sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_init_common.c

Source group: `group-020979-622031f36a6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_format_yuv.c`
- **Purpose:** Builds LLVM IR to unpack subsampled packed YUV/RGBG-family formats and convert them into RGBA AoS vectors.
- **Important symbols/config:** `uyvy_to_yuv_soa`, `yuyv_to_yuv_soa`, `yuv_to_rgb_soa` (fixed-point coeffs 298/409/-100/-208/516), `rgb_to_rgba_aos`, and dispatcher `lp_build_fetch_subsampled_rgba_aos`.
- **Dependencies:** `util_format_description`, CPU caps (`has_sse2`), `lp_build_gather`, `lp_build_compare/select`, LLVM bit ops/shifts.
- **Integration role:** Format-specific fetch path for `UTIL_FORMAT_LAYOUT_SUBSAMPLED` blocks (2x1, 32-bit); converts gathered packed texel blocks into shader-ready RGBA bytes.
- **Risks:** Endianness-sensitive bit packing; correctness depends on `i` lane values being pixel-in-block selectors (0/1); x86 per-lane shift avoidance path diverges from generic path; many format cases rely on channel-swizzle conventions.
- **Study notes:** U/V-swapped variants (`VYUY`, `YVYU`) are implemented by argument swapping, not separate math; packed Bayer-like formats are decoded by reusing YUV unpackers as generic byte extractors.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_gather.c`
- **Purpose:** Central IR builder for gather/scatter memory access, including scalar/vector fetch assembly, widening/padding, and masked gather/scatter intrinsics.
- **Important symbols/config:** `lp_build_gather_elem_ptr`, `lp_build_gather_elem`, `lp_build_gather_elem_vec`, `lp_build_gather`, `lp_build_gather_avx2`, `lp_build_masked_gather`, `lp_build_masked_scatter`.
- **Dependencies:** CPU feature probes (`has_avx2`), LLVM intrinsics via `lp_build_intrinsic`, packing/swizzle helpers, LLVM version guards (`LLVM_VERSION_MAJOR`).
- **Integration role:** Shared low-level primitive for texture/vertex/resource fetching throughout gallivm; used directly by format fetch logic (e.g., YUV path).
- **Risks:** Alignment semantics are subtle for non-power-of-two widths (e.g., 96-bit); intrinsic naming/signatures vary across LLVM versions; disabled/tuned AVX2 branches indicate architecture-dependent performance sensitivity.
- **Study notes:** Function tries to choose fetch shape (scalar vs vector, float vs int) to minimize bad LLVM codegen; `vector_justify` matters on big-endian and for reinterpretation workflows.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_gather.h`
- **Purpose:** Public API declarations for gather/scatter and helper constructors.
- **Important symbols/config:** Declares element-level gather, full gather, vector/array gather builders, masked gather/scatter entry points.
- **Dependencies:** `lp_bld_type.h` (`struct lp_type`) and `gallivm_state`.
- **Integration role:** Stable interface consumed by format builders, samplers, and other IR-generation modules.
- **Risks:** Header does not encode contract details (alignment/justification semantics are in `.c`), so misuse risk is at call sites.
- **Study notes:** Treat this as the index to gather features; read `.c` for behavior differences under CPU/LLVM feature gates.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_init.c`
- **Purpose:** MCJIT-based gallivm lifecycle management: context/module/builder setup, pass manager wiring, module compilation, JIT symbol hookup, teardown.
- **Important symbols/config:** `gallivm_create/destroy`, `gallivm_free_ir`, `gallivm_compile_module`, `gallivm_jit_function`, `init_gallivm_engine`, `create_pass_manager`.
- **Dependencies:** pass manager wrapper (`lp_passmgr_*`), JIT creation wrapper (`lp_build_create_jit_compiler_for_module`), debug/perf flags (`gallivm_debug`, `gallivm_perf`), hooks (`printf`, clock, coro malloc/free).
- **Integration role:** Core entry point for non-ORCJIT builds; every generated shader/function module goes through this lifecycle.
- **Risks:** DataLayout handling is intentionally workaround-heavy; order-sensitive disposal of engine/module/debug objects; behavior diverges when cached object code is present.
- **Study notes:** Compile path finalizes DI/builder first, then creates engine, then runs passes; many debug features (bitcode dump, asm disassembly) are injected here.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_init.h`
- **Purpose:** Declares gallivm state structure and initialization/JIT API.
- **Important symbols/config:** `struct gallivm_state` dual layout for `GALLIVM_USE_ORCJIT` vs MCJIT; hooks and resource descriptor fields; `lp_bld_ppc_disable_denorms`.
- **Dependencies:** LLVM C API headers (`ExecutionEngine` or `Orc`), `func_pointer`, arch detect.
- **Integration role:** Shared contract for all gallivm subsystems that need module/builder/context, JIT hooks, and texture/sampler descriptors.
- **Risks:** Struct fields are backend-conditional, so backend-specific code must avoid mixing MCJIT/ORCJIT assumptions.
- **Study notes:** Header documents an important ORCJIT rule: after compile, module-associated structures must not be modified.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_init_common.c`
- **Purpose:** Common initialization utilities and global option handling shared by init backends.
- **Important symbols/config:** Globals `gallivm_perf`, `gallivm_debug`, option tables (`GALLIVM_PERF`, `GALLIVM_DEBUG`), `lp_build_init_native_width`, `lp_init_env_options`, `gallivm_verify_function`.
- **Dependencies:** debug option framework, CPU caps for vector width.
- **Integration role:** Normalizes runtime configuration and validation behavior before backend-specific JIT setup.
- **Risks:** User/env overrides can materially change optimization and debug behavior; native vector width is capped to 256 by default despite wider hardware.
- **Study notes:** `gallivm_verify_function` is debug-build gated; `symbols` debug flag is masked for non-normal users for safety.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_init_orc.cpp`
- **Purpose:** ORCJIT/LLJIT backend implementation of gallivm lifecycle and compilation.
- **Important symbols/config:** `LPJit` singleton, per-module `JITDylib`, IR transform layer (`module_transform` pass pipeline), `LPObjectCacheORC`, `gallivm_compile_module`, `gallivm_jit_function`.
- **Dependencies:** LLVM ORC C++ APIs, target machine builder, pass manager wrappers, CPU feature/mattr helpers, debug/perf globals.
- **Integration role:** Modern JIT path replacing MCJIT in ORCJIT builds; handles lazy compilation on first symbol lookup and per-module symbol mapping.
- **Risks:** Heavy LLVM-version conditionals; global singleton and mutex imply thread-safety/ordering sensitivity; module ownership transfer after compile forbids further IR edits.
- **Study notes:** Uses per-module JITDylibs to isolate symbols; also sets arch-specific ABI/codemodel fallbacks (RISC-V, PPC, LoongArch, Windows JITLink cases).

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_intr.c`
- **Purpose:** Helpers for declaring/calling LLVM intrinsics and attaching function/call attributes.
- **Important symbols/config:** `lp_format_intrinsic`, `lp_declare_intrinsic*`, `lp_add_function_attr`, `lp_build_intrinsic`, `lp_build_intrinsic_binary_anylength`, map helpers.
- **Dependencies:** LLVM type/value reflection, debug logging, bit scanning (`u_bit_scan`), vector concat/extract helpers.
- **Integration role:** Shared utility layer used by gather/logic/math code paths to emit target intrinsics safely and consistently.
- **Risks:** Hard abort if intrinsic name no longer resolves; attribute string mapping must track LLVM attribute naming; anylength splitter rejects unsupported non-divisible vector shapes.
- **Study notes:** Always adds `nounwind` for emitted intrinsics; supports intrinsic-width adaptation by widening/splitting vectors around hardware/intrinsic vector sizes.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_intr.h`
- **Purpose:** API contract for intrinsic helpers.
- **Important symbols/config:** `LP_MAX_FUNC_ARGS`, `enum lp_func_attr`, prototypes for declaration/call/map/anylength helpers.
- **Dependencies:** LLVM C Core types plus `struct lp_type`.
- **Integration role:** Included by modules that need intrinsic emission without directly duplicating declaration/attribute logic.
- **Risks:** Attr enum must stay aligned with implementation mapping in `lp_bld_intr.c`.
- **Study notes:** `LP_MAX_FUNC_ARGS` and map helpers are practical limits for generated call shapes.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_ir_common.c`
- **Purpose:** Implements execution-mask machinery for vectorized control flow (if/switch/loop/return) in generated shader IR.
- **Important symbols/config:** `lp_exec_mask_update`, `lp_exec_mask_init/fini`, `lp_exec_mask_store`, loop handlers (`lp_exec_bgnloop`, `lp_exec_endloop`), conditional stack ops, `lp_exec_break/continue`.
- **Dependencies:** `lp_exec_mask`/limits from header, LLVM builder ops, flow/mask helpers, memory allocation.
- **Integration role:** Core predicate-control subsystem used by TGSI/NIR translators to preserve per-lane semantics under SIMD execution.
- **Risks:** Deeply stateful stacks (`function/loop/cond/switch`) can desynchronize on mismatched push/pop; nesting-limit overflow paths intentionally degrade behavior; break semantics differ for loops vs switches.
- **Study notes:** Mask state is global across call stack levels by design (`mask_has_*` scans all active function contexts), which is key to correctness for nested subroutines.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_ir_common.h`
- **Purpose:** Declares execution-mask data model and API for control-flow lowering.
- **Important symbols/config:** `LP_MAX_NUM_FUNCS`, `enum lp_exec_mask_break_type`, `struct lp_exec_mask` with per-function stacks for cond/switch/loop.
- **Dependencies:** LLVM Core types, `LP_MAX_TGSI_NESTING`.
- **Integration role:** Shared structure contract for codegen paths that manipulate execution masks.
- **Risks:** Fixed-size stacks imply hard nesting limits; callers must maintain strict push/pop discipline.
- **Study notes:** Header reveals how return, switch, loop, and conditional masks are composed into `exec_mask`.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_jit_sample.c`
- **Purpose:** Builds sampler/image operation callouts to JIT-resident function tables; also supports legacy static-state sampling paths.
- **Important symbols/config:** `lp_bld_llvm_sampler_soa_emit_fetch_texel`, `lp_bld_llvm_sampler_soa_emit_size_query`, `lp_bld_llvm_image_soa_emit_op`, `load_texture_functions_ptr`, vector width adapters `widen_to_simd_width`/`truncate_to_type_width`.
- **Dependencies:** sampler/image builder interfaces, descriptor layout (`lp_descriptor`), function-type constructors from `lp_bld_jit_types`, flow helpers for exec-mask guarding.
- **Integration role:** Main bridge from generated shader IR to runtime texture/image operation implementations (bindless/resource descriptor aware).
- **Risks:** Argument packing depends on `sample_key`/op flags; vector width adaptation may hide lane mismatches; descriptor offset assumptions are layout-sensitive.
- **Study notes:** For sparse/conditional execution, code emits `if(any_active_lane)` to avoid unnecessary calls and preserves outputs through temporaries when masks may be zero.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_jit_sample.h`
- **Purpose:** Public constructors/destructors for LLVM-backed sampler/image SOA providers and static state wrappers.
- **Important symbols/config:** `lp_sampler_static_state`, `lp_image_static_state`, `lp_bld_llvm_sampler_soa_create`, `lp_bld_llvm_image_soa_create`.
- **Dependencies:** `lp_bld_sample.h`.
- **Integration role:** Factory surface used by higher-level llvmpipe paths to instantiate JIT sampling backends.
- **Risks:** Lifetime is manual (`FREE`-based destroy); no ownership of referenced static state arrays.
- **Study notes:** Sampler static wrapper intentionally interleaves sampler+texture state for key handling.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_jit_types.c`
- **Purpose:** Defines LLVM struct types matching runtime JIT resource/layout structs and emits member accessors + function signatures for sample/size/image callbacks.
- **Important symbols/config:** Type builders (`lp_build_create_jit_*_type`, `lp_build_jit_resources_type`), descriptor/buffer helpers (`lp_llvm_descriptor_base`, `lp_llvm_buffer_*`), dynamic-state filler functions, signature builders (`lp_build_sample_function_type`, `lp_build_size_function_type`, `lp_build_image_function_type`).
- **Dependencies:** struct layout checks (`LP_CHECK_MEMBER_OFFSET/SIZE`), resource limits/macros, format descriptions for image component types.
- **Integration role:** ABI glue between generated LLVM IR and C runtime data/function tables for textures/samplers/images/buffers.
- **Risks:** Any C struct layout drift breaks JIT ABI; multiple access paths (dynamic override, descriptor pointer, resources array) increase branching complexity.
- **Study notes:** Supports bindless-like descriptor mode via `gallivm->texture_descriptor/sampler_descriptor`; function signatures are keyed by sampler/image operation flags.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_jit_types.h`
- **Purpose:** Declares JIT-visible resource structs, field enums, descriptor layouts, and related helper prototypes.
- **Important symbols/config:** `lp_jit_buffer`, `lp_jit_texture`, `lp_jit_sampler`, `lp_jit_image`, `lp_jit_resources`, `lp_descriptor`, `lp_texture_functions`, plus field index enums and macros.
- **Dependencies:** Gallivm limits, sample interfaces, pipe constants.
- **Integration role:** Canonical ABI contract consumed by both IR generators and runtime-side texture/image dispatch logic.
- **Risks:** Union-heavy `lp_descriptor`/texture structs require strict offset consistency; comments indicate intentional aliasing of sample/image function pointer storage.
- **Study notes:** `LP_MAX_TEX_FUNC_ARGS` and function-table structs define upper bounds and dispatch shape for JIT callbacks.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_limits.h`
- **Purpose:** Central constants for llvmpipe/gallivm shader and resource limits plus shader-cap initialization helper.
- **Important symbols/config:** `LP_MAX_TGSI_*` constants, `LP_MAX_TGSI_NESTING` (80), `lp_has_fp16`, `gallivm_init_shader_caps`.
- **Dependencies:** pipe shader caps/types, CPU caps detection.
- **Integration role:** Shared limit source across translators and runtime capability reporting.
- **Risks:** Limits are policy choices; changing them affects allocation behavior, CTS compatibility, and advertised driver capabilities.
- **Study notes:** `fp16_const_buffers` deliberately disabled due to known test issue; max instruction counts are bounded high but not truly unbounded.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_logic.c`
- **Purpose:** Emits LLVM IR for comparisons, selects, and “any true” reduction helpers with architecture-sensitive codegen choices.
- **Important symbols/config:** `lp_build_compare(_ext)`, `lp_build_cmp(_ordered)`, `lp_build_select`, `lp_build_select_bitwise`, `lp_build_select_aos`, `lp_build_any_true_range(_n)`.
- **Dependencies:** CPU caps, intrinsic helper (`lp_build_intrinsic` for blend instructions), type/const/swizzle helpers.
- **Integration role:** Foundational predicate/select layer used widely by format conversion, control-flow masking, and arithmetic builders.
- **Risks:** Select strategy varies (vector select vs bitwise vs x86 blend intrinsics) and may impact correctness/perf on older LLVM/backends; unsigned SIMD compares on SSE are flagged as inefficient.
- **Study notes:** Mask convention is lane-wise `0` or `~0`; `lp_build_select` includes significant heuristics to work around backend limitations.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_logic.h`
- **Purpose:** Public declarations for compare/select/logical reduction helpers.
- **Important symbols/config:** APIs for compare variants, select variants, and any-true checks.
- **Dependencies:** pipe compare enums, LLVM types, `lp_build_context`.
- **Integration role:** Lightweight interface layer consumed by many builder modules.
- **Risks:** Caller must obey mask/value shape contracts documented implicitly in implementation.
- **Study notes:** `lp_build_cmp` vs `lp_build_cmp_ordered` is the key NaN-behavior distinction.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_misc.cpp`
- **Purpose:** C++ bridge exposing LLVM functionality needed by gallivm C-side code: native target init, JIT compiler creation, memory/object cache plumbing, target features, misc wrappers.
- **Important symbols/config:** `lp_set_target_options`, `lp_bld_init_native_targets`, `lp_build_create_jit_compiler_for_module`, `lp_build_fill_mattrs`, `ShaderMemoryManager`, `LPObjectCache`, plus helper wrappers (`lp_get_called_value`, `lp_set_module_stack_alignment_override`).
- **Dependencies:** LLVM C++ ExecutionEngine/Target APIs, CPU caps, debug/env options (`GALLIVM_LLC_OPTIONS`).
- **Integration role:** Critical backend utility for MCJIT path and shared target-feature configuration used by JIT setup.
- **Risks:** Extensive arch/LLVM-version conditionals; target feature mismatches can cause invalid codegen; memory manager lifecycle is nontrivial (code retention beyond engine lifetime).
- **Study notes:** Contains workaround to force LLVM static destructors to register early (`lp_run_atexit_for_destructors`) to avoid shutdown-time thread/destructor crashes.

