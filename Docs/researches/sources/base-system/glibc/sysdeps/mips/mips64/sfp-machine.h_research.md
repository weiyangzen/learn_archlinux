# Research: sources/base-system/glibc/sysdeps/mips/mips64/sfp-machine.h

Source group: `group-002830-21984af1cf4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mips/mips64/Implies`
- Purpose: Declares sysdeps inheritance for MIPS64 so glibc pulls IEEE-754 support layers.
- Important symbols/config: `mips/ieee754`, `ieee754/flt-32`, `ieee754/dbl-64`.
- Dependencies: glibc sysdeps resolution mechanism; IEEE float/double implementations in referenced directories.
- Integration role: Selects architecture math/FP behavior at configure/build time for MIPS64 targets.
- Risks: If inheritance order changes, MIPS64 may pick wrong generic FP code paths.
- Study notes: This file is purely declarative; behavior comes from inherited directories.

## `sources/base-system/glibc/sysdeps/mips/mips64/Makefile`
- Purpose: Adds soft-fp headers for math subdir builds.
- Important symbols/config: `ifeq ($(subdir),math)`, `CPPFLAGS += -I../soft-fp`.
- Dependencies: `soft-fp` header tree; glibc subdir-specific build logic.
- Integration role: Ensures math objects (like software long-double ops) can include soft-fp internals.
- Risks: Relative include path is fragile if directory structure changes.
- Study notes: Scope-limited to `math`, avoiding global include pollution.

## `sources/base-system/glibc/sysdeps/mips/mips64/Versions`
- Purpose: Symbol-version script fragment for libm on MIPS64.
- Important symbols/config: `libm { GLIBC_2.1 { exp2l; } }`.
- Dependencies: glibc symbol versioning/linker scripts.
- Integration role: Guarantees `exp2l` is exported in `GLIBC_2.1` for this target.
- Risks: Version-tag mismatch can break ABI compatibility for existing binaries.
- Study notes: Comment indicates historical omission elsewhere; this target intentionally preserves export.

## `sources/base-system/glibc/sysdeps/mips/mips64/__longjmp.c`
- Purpose: MIPS64 `__longjmp` restoring saved execution context and transferring control.
- Important symbols/config: `__longjmp`, `__jmp_buf_internal_tag`, `__mips_hard_float`, `_MIPS_SIM`, optional `CHECK_SP`.
- Dependencies: layout of `jmp_buf` internals from `<setjmp.h>`; MIPS register conventions; GCC inline asm.
- Integration role: Counterpart to `__sigsetjmp_aux`; restores GP/SP/FP/RA/callee-saved GPRs and FP regs, sets return value in `$2`.
- Risks: Highly ABI-sensitive; incorrect register/ordering causes crashes or silent corruption. Inline asm assumes exact compiler behavior.
- Study notes: SP/FP restore is intentionally last and in one asm block to avoid compiler using them for addressing during restore.

## `sources/base-system/glibc/sysdeps/mips/mips64/add_n.S`
- Purpose: `__mpn_add_n` for GMP-style limb-wise addition on 64-bit MIPS.
- Important symbols/config: function `__mpn_add_n`; unrolled loops by 4 limbs; carry in register `$2`.
- Dependencies: GMP mpn calling conventions as embedded in glibc; MIPS64 integer instructions.
- Integration role: Core big-integer primitive used by multiprecision math (libc/libm internals needing mpn).
- Risks: Borrow/carry propagation bugs are subtle; loop tail and initial remainder loop must stay consistent.
- Study notes: Uses pipeline-friendly preload pattern and final epilogue add to return carry.

## `sources/base-system/glibc/sysdeps/mips/mips64/addmul_1.S`
- Purpose: `__mpn_addmul_1` computes `res += s1 * limb` with carry return.
- Important symbols/config: ISA split `__mips_isa_rev < 6` (`dmultu`/`mflo`/`mfhi`) vs rev6 (`dmulu`/`dmuhu`); warm-up/cool-down phases.
- Dependencies: MIPS multiply semantics and HI/LO registers on older ISA.
- Integration role: Building block for schoolbook multiplication/accumulation in mpn layer.
- Risks: ISA-conditional paths must stay behaviorally identical; carry chain correctness is critical.
- Study notes: Structured to hide multiply latency by overlapping loads and arithmetic.

## `sources/base-system/glibc/sysdeps/mips/mips64/bsd-_setjmp.S`
- Purpose: BSD `_setjmp` entry as tail-call wrapper to `__sigsetjmp(arg, 0)`.
- Important symbols/config: `_setjmp`, `PTR_LA t9, __sigsetjmp`, `move a1, zero`, PIC GP setup macros.
- Dependencies: MIPS PIC/non-PIC calling conventions; `__sigsetjmp` implementation.
- Integration role: Provides API variant that does not save signal mask.
- Risks: Must remain true tail call; extra frame/setup would break unwind/longjmp correctness.
- Study notes: `libc_hidden_def (_setjmp)` keeps internal calls efficient.

## `sources/base-system/glibc/sysdeps/mips/mips64/bsd-setjmp.S`
- Purpose: BSD `setjmp` entry as tail-call wrapper to `__sigsetjmp(arg, 1)`.
- Important symbols/config: `setjmp`, `dli a1, 1`, PIC-aware dispatch through `t9`.
- Dependencies: Same as `_setjmp` wrapper plus exported `setjmp` ABI.
- Integration role: API path that requests signal mask saving.
- Risks: PIC macro mismatch (`#ifdef PIC` vs `__PIC__` usage) is easy to misread/maintain.
- Study notes: Tail-call property is explicitly required by comment.

## `sources/base-system/glibc/sysdeps/mips/mips64/e_sqrtl.c`
- Purpose: Software-emulated `long double` square root (`__ieee754_sqrtl`).
- Important symbols/config: soft-fp macros `FP_UNPACK_Q`, `FP_SQRT_Q`, `FP_PACK_Q`, `FP_HANDLE_EXCEPTIONS`; alias `libm_alias_finite`.
- Dependencies: `<soft-fp.h>`, `<quad.h>`, MIPS soft-fp machine definitions.
- Integration role: Provides libm `sqrtl` path where hardware long-double sqrt is not used/available.
- Risks: Exception/rounding behavior depends entirely on soft-fp config correctness.
- Study notes: Straight macro-driven implementation, minimal control flow.

## `sources/base-system/glibc/sysdeps/mips/mips64/gmp-mparam.h`
- Purpose: Machine parameter header for GMP/mpn integration on MIPS64.
- Important symbols/config: `_LONG_LONG_LIMB`, `BITS_PER_MP_LIMB 64`, `BYTES_PER_MP_LIMB 8`.
- Dependencies: Inclusion order with `gmp.h`; `__WORDSIZE`.
- Integration role: Defines limb size/type assumptions used by mpn assembly routines in this directory.
- Risks: Incorrect inclusion timing triggers hard error; mismatched limb size breaks all mpn arithmetic.
- Study notes: Small but foundational configuration file.

## `sources/base-system/glibc/sysdeps/mips/mips64/lshift.S`
- Purpose: `__mpn_lshift` left-shifts limb array by `cnt` bits, returns shifted-out high bits.
- Important symbols/config: reverse traversal from end; 4-limb unrolled loop; return value assembled in `$2`.
- Dependencies: mpn ABI and limb size (64-bit); MIPS shift/or arithmetic.
- Integration role: Used in normalization and high-level multiprecision operations.
- Risks: Off-by-one at boundaries (`size==1`, large `cnt`) and overlap assumptions between src/dst.
- Study notes: Computes complementary shift via `dsubu $13,$0,$7` to avoid explicit `64-cnt`.

## `sources/base-system/glibc/sysdeps/mips/mips64/mul_1.S`
- Purpose: `__mpn_mul_1` computes `res = s1 * limb` with carry out.
- Important symbols/config: ISA-conditional multiply handling; warm-up/cool-down loop staging.
- Dependencies: Same multiply-path dependency as `addmul_1.S`.
- Integration role: Primitive for multiprecision multiplication kernels.
- Risks: HI/LO sequencing hazards on pre-r6 ISA; carry accumulation correctness.
- Study notes: Very similar skeleton to `addmul_1` but without adding existing `res` limb.

## `sources/base-system/glibc/sysdeps/mips/mips64/rshift.S`
- Purpose: `__mpn_rshift` right-shifts limb array by `cnt` bits, returns shifted-out low bits.
- Important symbols/config: forward traversal; 4-limb unroll; initial result precomputed with `dsll`.
- Dependencies: mpn ABI, MIPS64 shifts and memory addressing.
- Integration role: Companion to `lshift` for normalization/denormalization steps.
- Risks: Tail store addresses and loop-carried limb handoff are error-prone.
- Study notes: Mirrors `lshift` structure with opposite direction/data flow.

## `sources/base-system/glibc/sysdeps/mips/mips64/setjmp.S`
- Purpose: Assembly front-end `__sigsetjmp` capturing hard-to-read registers and tail-calling C helper.
- Important symbols/config: passes `a2=sp`, `a3=fp`, and on non-o32 `a4=gp`; calls `__sigsetjmp_aux`.
- Dependencies: ABI-specific arg passing (`_MIPS_SIM`), PIC GP setup macros.
- Integration role: Bridges ABI/register state into `setjmp_aux.c`, which stores into `jmp_buf`.
- Risks: Wrong argument mapping across ABIs would corrupt saved context.
- Study notes: `hidden_def(__sigsetjmp)` indicates internal symbol visibility optimization.

## `sources/base-system/glibc/sysdeps/mips/mips64/setjmp_aux.c`
- Purpose: Saves register context into `jmp_buf` and delegates signal-mask save.
- Important symbols/config: `inhibit_stack_protector`, stores FP regs conditionally on `__mips_hard_float`, stores `__pc/__sp/__fp/__gp/__regs[]`, calls `__sigjmp_save`.
- Dependencies: exact `jmp_buf` internal layout; contract with assembly wrapper for `sp/fp/gp` arguments.
- Integration role: Data capture half of setjmp/longjmp pair for MIPS64.
- Risks: Any struct-layout drift or register set mismatch with `__longjmp` breaks nonlocal jump safety.
- Study notes: Stack protector intentionally disabled (referenced BZ #22624) to avoid clobbering saved registers pre-store.

## `sources/base-system/glibc/sysdeps/mips/mips64/sfp-machine.h`
- Purpose: MIPS64 soft-fp machine backend configuration for operation kernels, NaN policy, rounding/exception plumbing.
- Important symbols/config: `_FP_W_TYPE_SIZE 64`; `_FP_MUL_MEAT_*`, `_FP_DIV_MEAT_*`; `__mips_nan2008`-dependent NaN rules; hard-float exception macros with `_FPU_GETCW/_FPU_SETCW`.
- Dependencies: generic soft-fp framework macros; `<fenv.h>`, `<fpu_control.h>`.
- Integration role: Central policy/mechanics file used by soft-fp math implementations (e.g., `e_sqrtl.c`).
- Risks: NaN-encoding branch differences (`nan2008` vs legacy) can cause observable ABI/behavior differences; exception bits handling is architecture-sensitive.
- Study notes: `_FP_CHOOSENAN` behavior differs significantly across NaN modes and is key for conformance testing.

## `sources/base-system/glibc/sysdeps/mips/mips64/sub_n.S`
- Purpose: `__mpn_sub_n` subtracts equal-length limb vectors with borrow return.
- Important symbols/config: borrow tracked via `$2`; dual-loop (remainder + unrolled by 4); final epilogue subtract.
- Dependencies: mpn ABI, 64-bit limb assumptions.
- Integration role: Fundamental primitive for multiprecision subtraction and comparisons.
- Risks: Borrow logic (`sltu`/carry merge) is subtle; any mis-ordering breaks multi-limb correctness.
- Study notes: Structurally parallel to `add_n.S`, easing comparative verification.

## `sources/base-system/glibc/sysdeps/mips/mips64/submul_1.S`
- Purpose: `__mpn_submul_1` computes `res -= s1 * limb`, returning final carry/borrow-like value.
- Important symbols/config: ISA split for multiply, staged loop pipeline, subtraction borrow detection via `sgtu`.
- Dependencies: same multiply and mpn ABI dependencies as other `*_mul_1` files.
- Integration role: Core operation in division and multiplication correction steps in mpn algorithms.
- Risks: Mixed carry-from-product plus borrow-from-subtract chain is high risk for corner-case bugs.
- Study notes: Close sibling of `addmul_1.S`; diff-focused review between the two is an efficient validation strategy.

