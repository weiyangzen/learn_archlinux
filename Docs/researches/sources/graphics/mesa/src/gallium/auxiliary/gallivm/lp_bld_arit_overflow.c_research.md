# Research: sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_arit_overflow.c

Source group: `group-020977-67c67fe9b0dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/f.cpp`
- **Purpose:** Utility source for generating minimax polynomial coefficients used by Gallivm fast `exp2/log2` approximations (not runtime path).
- **Key symbols/config:** `exp2`, `log2`, `f(x, variant)` with `variant 0` (exp2) and `variant 1` (log2 transform), `show_extra` no-op hook.
- **Dependencies:** Boost minimax tool API (`boost::math::ntl::RR`, polynomial helpers), external NTL library.
- **Integration role:** Offline coefficient-generation companion for constants embedded in `lp_bld_arit.c` (`lp_build_exp2_polynomial`, `lp_build_log2_polynomial`).
- **Risks:** Build process is manual and tied to specific Boost minimax workflow; easy to drift from checked-in runtime coefficients.
- **Study notes:** Compare generated arrays against `EXP_POLY_DEGREE/LOG_POLY_DEGREE` variants in `lp_bld_arit.c` before changing approximation accuracy/perf tradeoffs.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld.h`
- **Purpose:** Core Gallivm LLVM include wrapper plus context lifecycle helpers.
- **Key symbols/config:** Macro bans of context-less LLVM APIs (`LLVMInt32Type`, `LLVMCreateBuilder`, etc.); `lp_context_ref`; `lp_context_create/destroy`.
- **Dependencies:** `llvm-c/Core.h`, optional `llvm-c/Orc.h`, `LLVM_VERSION_MAJOR`, `GALLIVM_USE_ORCJIT`.
- **Integration role:** Enforces explicit `LLVMContextRef` usage across Gallivm, and unifies ORC/non-ORC context ownership.
- **Risks:** Version-conditional behavior (`opaque pointers` toggle for LLVM 15, ORC context ownership rules) can break on LLVM upgrades.
- **Study notes:** If adding new LLVM API calls, ensure context-explicit variants are used and not blocked macros.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_arit.c`
- **Purpose:** Main arithmetic IR-builder implementation for scalar/vector math, transcendental approximations, NaN handling, rounding, lerp, masks, FP state control.
- **Key symbols/config:** `EXP_POLY_DEGREE`, `LOG_POLY_DEGREE`; `gallivm_nan_behavior`; fast paths via x86/AVX/Altivec intrinsics; polynomial arrays for `exp2/log2`.
- **Dependencies:** Many Gallivm helpers (`const`, `intr`, `logic`, `pack`, `flow`, `bitarit`), CPU caps (`util_get_cpu_caps`), LLVM intrinsics.
- **Integration role:** Central math backend used by shader/JIT generation; wraps ISA-specific instructions and fallback IR while preserving API semantics for callers.
- **Risks:** Heavy architecture/version branching; multiple “undefined behavior” paths for special FP values; approximation accuracy tied to polynomial constants and range reductions; some fast paths intentionally disabled (`if (false)` guards).
- **Study notes:** Validate behavior through edge-case tests (NaN/Inf/denorm/zero), and cross-check against shader semantics (D3D/OpenCL/OpenGL) when adjusting min/max, round, log/exp, rsqrt code paths.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_arit.h`
- **Purpose:** Public API declarations for arithmetic builders in `lp_bld_arit.c`.
- **Key symbols/config:** `gallivm_nan_behavior` enum, lerp flags (`LP_BLD_LERP_*`), full function surface for math/rounding/transcendentals/FP-state.
- **Dependencies:** LLVM C core types plus Gallivm forward declarations.
- **Integration role:** Contract layer consumed by other Gallium/Gallivm modules generating LLVM IR.
- **Risks:** Large API surface; semantic coupling to implementation details (NaN modes, “safe” vs fast variants) can be misused if caller assumptions are wrong.
- **Study notes:** Start from this header when tracing math IR generation call chains.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_arit_overflow.c`
- **Purpose:** Integer arithmetic helpers that return result plus overflow bit via LLVM overflow intrinsics.
- **Key symbols/config:** `build_binary_int_overflow`, wrappers: `lp_build_uadd_overflow`, `lp_build_usub_overflow`, `lp_build_umul_overflow`.
- **Dependencies:** LLVM intrinsics `llvm.*with.overflow.i{16,32,64}`, Gallivm intrinsic helper.
- **Integration role:** Enables overflow-aware arithmetic sequences in IR while allowing chained OR accumulation through `ofbit`.
- **Risks:** Supports only scalar integer widths 16/32/64; assumes callers pass matching integer types and proper `i1` overflow accumulator.
- **Study notes:** Useful pattern when adding checked arithmetic without manual compare logic.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_arit_overflow.h`
- **Purpose:** Declarations for overflow-aware unsigned add/sub/mul helpers.
- **Key symbols/config:** Three APIs with in/out `LLVMValueRef *ofbit`.
- **Dependencies:** LLVM C API and `gallivm_state`.
- **Integration role:** Thin public interface for modules needing overflow tracking.
- **Risks:** Header exposes unsigned-only helpers; signed overflow helpers would need separate semantics/API.
- **Study notes:** Keep `ofbit` chaining convention consistent in callers.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_assert.c`
- **Purpose:** Builds runtime IR assertions by calling a native helper function.
- **Key symbols/config:** static `lp_assert(int condition, const char *msg)`, `lp_build_assert`.
- **Dependencies:** `u_debug`, Gallivm constant/function-pointer helpers, LLVM call builder.
- **Integration role:** Debug-time correctness checks embedded into generated code paths.
- **Risks:** Assertion call introduces runtime overhead; behavior depends on build/debug settings and host assert handling.
- **Study notes:** Check call sites to ensure assertion conditions are scalarizable (`i1`/`i32` expected).

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_assert.h`
- **Purpose:** Declaration for IR assertion builder.
- **Key symbols/config:** `lp_build_assert(gallivm, condition, msg)`.
- **Dependencies:** LLVM C API.
- **Integration role:** Simple debug utility API exposed to other builder modules.
- **Risks:** None beyond runtime/assert-side effects from implementation.
- **Study notes:** Pair with `lp_bld_assert.c` when debugging JIT invariants.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_bitarit.c`
- **Purpose:** Bitwise and shift operation builders over Gallivm vector/scalar types.
- **Key symbols/config:** `lp_build_or/xor/and/andnot/not`, shifts (`lp_build_shl/shr` + immediate), bit ops (`ctpop`, `bitreverse`, `cttz`, `ctlz`).
- **Dependencies:** Type/const/intrinsic helpers; LLVM bitcast and integer ops.
- **Integration role:** Canonical low-level bit-manipulation layer reused by arithmetic/conversion/format paths.
- **Risks:** Shift behavior undefined for oversized counts (explicitly documented); floating bitwise ops rely on bitcasts; `cttz` special-cases zero to `-1`.
- **Study notes:** Verify target semantics for `cttz/ctlz` second operand and zero handling across LLVM versions.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_bitarit.h`
- **Purpose:** Declarations for bitwise arithmetic helpers.
- **Key symbols/config:** APIs for logic, shifts, and bit-count/reversal ops.
- **Dependencies:** LLVM C API, builder/type forward declarations.
- **Integration role:** Public interface for Gallivm bit operations.
- **Risks:** Footer guard comment says `LP_BLD_ARIT_H` (typo in comment only), potential confusion but no functional issue.
- **Study notes:** Use this as entrypoint when tracking bit-level transformations.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_const.c`
- **Purpose:** Constant construction and numeric-limit utilities for Gallivm `lp_type`.
- **Key symbols/config:** `lp_mantissa`, `lp_const_shift/offset/scale/min/max/eps`, builders for scalars/vectors/masks/AOS strings/function pointers.
- **Dependencies:** `half_float` utilities, type/init/limits helpers, LLVM constant APIs.
- **Integration role:** Shared foundation for all builder modules needing typed constants and value-range metadata.
- **Risks:** Numeric assumptions (half handling, scale/offset for norm/fixed) are central and easy to regress; function-pointer constants rely on JIT mapping correctness.
- **Study notes:** Any change here propagates widely; run conversion/arithmetic tests after edits.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_const.h`
- **Purpose:** Public declarations/inlines for constant and numeric-range helpers.
- **Key symbols/config:** scalar constructors (`int32/int64/float/double`), pointer/string/function constant builders.
- **Dependencies:** `lp_bld_init.h`, LLVM types.
- **Integration role:** Header-level convenience and API contract for constant creation.
- **Risks:** `lp_build_const_int_pointer` emits IR with builder at current insertion point; misuse can affect instruction placement.
- **Study notes:** Useful to inspect when reasoning about how constants are typed in emitted IR.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_conv.c`
- **Purpose:** Type conversion engine across float/int/fixed/norm formats and vector widths, with ISA-specialized fast paths.
- **Key symbols/config:** `lp_build_half_to_float`, `lp_build_float_to_half`, normalized conversion helpers, `lp_build_conv_auto`, `lp_build_conv`, `lp_build_conv_mask`.
- **Dependencies:** CPU caps, many Gallivm helpers (arith/bitarit/pack/logic/intr/format/limits), LLVM conversion ops/intrinsics.
- **Integration role:** Critical glue between pipeline stages using different internal precisions/layouts while preserving channel-count and register-width invariants.
- **Risks:** Complex branching and many special cases; signed/unsigned FP conversion caveats noted in comments; accuracy/perf highly architecture-dependent; MinGW/GCC workaround indicates compiler fragility.
- **Study notes:** Keep `lp_test_conv` and format tests as primary safety net; study the two large pack fast paths (4x32->8-bit and 8x32->8-bit) before modifying.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_conv.h`
- **Purpose:** Declarations for conversion helpers and generic conversion APIs.
- **Key symbols/config:** auto conversion (`lp_build_conv_auto`), explicit conversion (`lp_build_conv`), mask conversion.
- **Dependencies:** `lp_bld_type.h`.
- **Integration role:** Public conversion interface used by format/sample/shader builder code.
- **Risks:** Caller must maintain src/dst channel-count invariants; wrong `lp_type` metadata yields silent semantic mismatch.
- **Study notes:** Prefer `lp_build_conv_auto` for backend-friendly width packing unless strict output shape is required.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_coro.c`
- **Purpose:** LLVM coroutine intrinsic wrappers plus runtime memory hook integration for Gallivm-generated coroutines.
- **Key symbols/config:** wrappers for `llvm.coro.*`, `lp_build_coro_begin_alloc_mem`, array allocator, suspend switch helper, malloc/free hooks (`coro_malloc/coro_free`).
- **Dependencies:** LLVM coroutine intrinsics, Gallivm control-flow/intrinsic helpers, `os_malloc_aligned/os_free_aligned`, LLVM version guards.
- **Integration role:** Encapsulates coroutine IR construction and host mapping of allocation hooks for JIT execution.
- **Risks:** LLVM-version-specific signatures (`coro.end` return type/args); hook mapping assumptions differ with ORCJIT/non-ORCJIT; alignment and allocation lifetimes must match coroutine lowering expectations.
- **Study notes:** On LLVM upgrades, verify every `#if LLVM_VERSION_MAJOR` branch against current intrinsic ABI.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_coro.h`
- **Purpose:** Public coroutine helper API and suspend-info struct.
- **Key symbols/config:** full coro wrapper declarations; `lp_build_coro_add_presplit` inline adds presplit coroutine attribute with LLVM-version handling.
- **Dependencies:** `lp_bld_intr.h`, LLVM C API.
- **Integration role:** Exposes coroutine build primitives to pipeline components using resumable shader/JIT flows.
- **Risks:** Attribute/intrinsic compatibility must track LLVM changes.
- **Study notes:** Pair header APIs with `lp_bld_coro.c` allocation hooks when adding new coroutine users.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_debug.cpp`
- **Purpose:** Debug/profiling utilities: value dumps, machine-code disassembly, perf symbol map export, and DWARF debug metadata construction.
- **Key symbols/config:** `lp_debug_dump_value`, `lp_disassemble`, `lp_profile`, `lp_bld_debug_info_type`, `lp_function_add_debug_info`, `global_shader_index`.
- **Dependencies:** LLVM C/C++ APIs (disassembler, DIBuilder, module/IR), OS/file helpers, arch detection, optional `PROFILE`.
- **Integration role:** Observability layer for generated IR/native code and debug-info emission for shader dumps.
- **Risks:** Disassembly heuristics are arch-specific and bounded by fixed extent; debug-info type mapping is partial; filesystem assumptions (`/tmp/nir_shaders`) may fail in constrained envs.
- **Study notes:** Useful first stop for JIT inspection tooling and symbolization/perf workflow understanding.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_debug.h`
- **Purpose:** Debug flag definitions and declarations for debug/disassembly/profile/DI helpers.
- **Key symbols/config:** `gallivm_debug` flags (`IR`, `ASM`, `PERF`, etc.), `gallivm_perf` flags, `lp_build_name` macro-like inline.
- **Dependencies:** LLVM DebugInfo C API, OS detection.
- **Integration role:** Central toggle/entrypoint header for Gallivm instrumentation and debug naming.
- **Risks:** Debug flags affect codegen behavior/overhead; naming helper compiled out when `MESA_DEBUG` is off.
- **Study notes:** Check this header when enabling diagnostics or tracking unexpected perf/debug side effects.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_flow.c`
- **Purpose:** Control-flow and stack-allocation builders for LLVM IR (if/else, loops, predication masks, allocas at entry).
- **Key symbols/config:** block insertion helper, skip/mask contexts, loop/for-loop builders, `lp_build_if/else/endif`, `lp_build_alloca/_undef/array_alloca`.
- **Dependencies:** Gallivm init/type/flow headers, LLVM basic block and branch APIs.
- **Integration role:** Shared structured-flow abstraction used by many higher-level Gallivm emitters; ensures mem2reg-friendly allocation placement.
- **Risks:** Incorrect block positioning/branch patching can create invalid CFG; mask logic assumes specific mask representation; loop helpers rely on caller type consistency.
- **Study notes:** Read alongside generated IR when debugging control-flow shape or PHI/alloca promotion issues.

