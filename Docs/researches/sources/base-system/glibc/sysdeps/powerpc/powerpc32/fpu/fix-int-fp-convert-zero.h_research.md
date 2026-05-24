# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/fix-int-fp-convert-zero.h

Source group: `group-002865-9004297a7dfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/Makefile`
- Purpose: Per-subdir build tweaks for PPC32 FPU sysdeps.
- Important symbols/configuration:
  - In `math`: disables builtin expansion for `lrintf/lrintf32` and `lroundf/lroundf32` when compiling `s_lrint.c`/`s_lround.c` to avoid alias/signature mismatch.
  - In `misc`: appends `fprsave` and `fprrest` to `sysdep_routines`.
- Dependencies: glibc subdir build logic (`subdir`), target source filenames.
- Integration role: Ensures architecture-specific math implementations and FPR helper assembly objects are selected and compiled safely.
- Risks: If builtin suppression is removed, compiler may fold calls incorrectly and break ABI/behavior.
- Study notes: This file is a small but critical guardrail for alias-heavy math symbols.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/__longjmp-common.S`
- Purpose: Core PPC32 `__longjmp` restore path, including GPR/FPR state and optional VMX state.
- Important symbols/configuration:
  - Entry symbol is macro-driven: `__longjmp_symbol`.
  - Conditional VMX support via `__NO_VMX__`; AltiVec detection via `_dl_hwcap` and `PPC_FEATURE_HAS_ALTIVEC`.
  - Uses `JB_*` offsets (`JB_GPR1`, `JB_LR`, `JB_GPRS`, `JB_FPRS`, `JB_VRS`, `JB_VRSAVE`, `JB_CR`).
  - Pointer hardening via `PTR_DEMANGLE*`; optional stack validation via `CHECK_SP`.
  - Probe hooks: `LIBC_PROBE(longjmp, ...)` and `LIBC_PROBE(longjmp_target, ...)`.
- Dependencies: `sysdep.h`, `pointer_guard.h`, `stap-probe.h`, `jmpbuf-offsets.h` or `novmxsetjmp.h`, rtld/global hwcap data.
- Integration role: Shared implementation included by wrapper files to produce VMX/non-VMX and rtld/libc variants.
- Risks: Very sensitive to jmpbuf layout, ABI offsets, and alignment logic in misaligned VMX save area restoration.
- Study notes: Read together with `setjmp-common.S`; they form a strict save/restore contract.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/__longjmp.S`
- Purpose: Builds concrete `__longjmp` variants from the common assembly body.
- Important symbols/configuration:
  - rtld/non-libc build: plain `__longjmp`.
  - libc build: `strong_alias(__vmx__longjmp, __longjmp)` plus VMX body include.
  - Compatibility build for old symbol versions (`GLIBC_2_0`..`GLIBC_2_3_4`) defines `__NO_VMX__` and emits `__novmx__longjmp`.
- Dependencies: `libc-symbols.h`, `rtld-global-offsets.h`, `shlib-compat.h`, `__longjmp-common.S`.
- Integration role: Symbol-version/compatibility dispatcher layer over one implementation template.
- Risks: Incorrect macro sequencing (`#undef JB_SIZE`, symbol redefine order) can produce wrong ABI objects.
- Study notes: This is mostly packaging/ABI plumbing, not algorithmic logic.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/configure`
- Purpose: Generated Autoconf script fragment probing compiler codegen for `fcfid` and `fctidz`.
- Important symbols/configuration:
  - Caches `libc_cv_ppc_fcfid`, `libc_cv_ppc_fctidz`.
  - Defines `HAVE_PPC_FCFID` / `HAVE_PPC_FCTIDZ` in `confdefs.h` when detected.
- Dependencies: compiler output (`-S`), `grep` over produced assembly.
- Integration role: Feeds compile-time feature macros used by math conversion workarounds.
- Risks: Probe depends on compiler behavior/flags; unusual toolchains may mis-detect and select slower/bug-workaround paths.
- Study notes: Generated from `configure.ac`; edits belong in `.ac`, not this file.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/configure.ac`
- Purpose: Source Autoconf logic for PPC conversion-instruction detection.
- Important symbols/configuration:
  - `AC_CACHE_CHECK` probes for `fcfid` and `fctidz`.
  - Uses compile-to-assembly plus grep pattern matching.
- Dependencies: Autoconf macros (`AC_TRY_COMMAND`, `AC_DEFINE`), target compiler.
- Integration role: Upstream source of feature defines consumed by math implementations and helper headers.
- Risks: Legacy macro style (`AC_TRY_COMMAND`) and assembly-text heuristics can be fragile across compilers.
- Study notes: Key to understanding why runtime code branches on `HAVE_PPC_FCFID/FCTIDZ`.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/fix-int-fp-convert-zero.h`
- Purpose: Declares whether PPC needs workaround for integer-zero to FP conversion sign bug.
- Important symbols/configuration:
  - `FIX_INT_FP_CONVERT_ZERO` defined as `(!HAVE_PPC_FCFID)`.
  - Documents GCC bug 67771 (`-0` vs `+0` in `FE_DOWNWARD` without `fcfid`).
- Dependencies: `HAVE_PPC_FCFID` from configure probes.
- Integration role: Header-level switch used by math code paths needing sign-of-zero correctness.
- Risks: If feature probe is wrong, behavior under directed rounding may violate expected semantics.
- Study notes: Tiny file, high semantic impact in floating-point corner cases.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/fprrest.S`
- Purpose: Assembly helpers to restore callee-saved FPRs (`fp14..fp31`) from stack frame.
- Important symbols/configuration:
  - Entry `_restfpr_all` and aliases `_restf14`, `_restfpr_14`, ... `_restfpr_29`.
  - Restores LR from caller frame near tail (`lwz r0,8(r1); mtlr r0`).
- Dependencies: PPC ABI stack layout assumptions, `sysdep.h` macros.
- Integration role: Misc sysdep routine used by generated/hand-written prologue/epilogue sequences.
- Risks: Hardcoded offsets must match ABI frame layout exactly.
- Study notes: Companion to `fprsave.S`; read as a matched pair.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/fprsave.S`
- Purpose: Assembly helpers to save callee-saved FPRs (`fp14..fp31`) and LR.
- Important symbols/configuration:
  - Entry `_savefpr_all` and aliases `_savef14`, `_savefpr_14`, ... `_savefpr_29`.
  - Emits CFI annotations (`cfi_offset`) for unwinding.
  - Saves LR into caller frame slot `8(r1)`.
- Dependencies: `sysdep.h`, unwinder expectations, ABI frame conventions.
- Integration role: Provides standardized save stubs wired by build (`sysdep_routines`).
- Risks: Bad CFI/offset drift can break exceptions/unwinding/debugging.
- Study notes: Check symmetry with `fprrest.S` when auditing frame correctness.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/s_llrint.c`
- Purpose: `__llrint(double)` implementation for PPC32 with hardware/soft fallback logic.
- Important symbols/configuration:
  - `_ARCH_PWR4`: uses inline `fctid`.
  - Else: uses `rint`, `HAVE_PPC_FCTIDZ`, and manual mantissa/exponent reconstruction.
  - Special-cases `LLONG_MIN`; includes bug workaround for GCC/libgcc bug 59412 (exception behavior).
  - Alias export via `libm_alias_double`.
- Dependencies: `math_private.h` bit extraction macros, configure macro `HAVE_PPC_FCTIDZ`.
- Integration role: Provides correct `llrint` semantics and exception behavior across differing PPC hardware/compiler paths.
- Risks: Corner cases around out-of-range, NaN/Inf propagation, and exception flags are subtle.
- Study notes: Manual conversion path exists mainly to avoid incorrect libgcc exception side effects.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/s_llrintf.c`
- Purpose: `__llrintf(float)` counterpart to `s_llrint.c`.
- Important symbols/configuration:
  - `_ARCH_PWR4` fast path with `fctid`.
  - Fallback uses `rintf`, `HAVE_PPC_FCTIDZ`, thresholds (`0x1p31f`, `0x1p55f`), and bit-level reconstruction.
  - Alias via `libm_alias_float`.
- Dependencies: `GET_FLOAT_WORD`, `fabsf`, configure feature macro.
- Integration role: Float-specific path preserving rounding-mode semantics with PPC quirks/workarounds.
- Risks: Precision/threshold boundaries and shift sizes are easy places for regression.
- Study notes: Structure mirrors double version, with float exponent/mantissa constants.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/s_llround.c`
- Purpose: `__llround(double)` (round-half-away-from-zero, mode-independent).
- Important symbols/configuration:
  - `_ARCH_PWR5X` path uses `round()` then barrier (`math_opt_barrier`) to prevent compile-time redirection/folding.
  - `HAVE_PPC_FCTIDZ` path biases by `±0.5` in controlled ranges to emulate required tie behavior.
  - Fallback includes manual integer reconstruction and GCC bug 59412 exception workaround.
  - Post-step adjusts on `>= 0.5` residual and avoids spurious inexact for large magnitudes.
- Dependencies: `math.h`, `math_private.h`, `math-barriers.h`, configure feature macros.
- Integration role: Central `llround` semantics implementation tuned for PPC ISA/rounding mode differences.
- Risks: Tie-handling and overflow clipping behavior are specification-sensitive; small arithmetic changes can break conformance.
- Study notes: Comments explain why native PPC “round to nearest even” cannot directly implement POSIX `llround`.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/s_llroundf.c`
- Purpose: `__llroundf(float)` implementation with PPC-specific fallback behavior.
- Important symbols/configuration:
  - `HAVE_PPC_FCTIDZ` fast conversion path.
  - Non-`fctidz` path uses thresholds and bit extraction (`GET_FLOAT_WORD`) to avoid buggy libgcc exception behavior.
  - Final residual check enforces half-away-from-zero.
- Dependencies: float math helpers and configure feature macro.
- Integration role: Float variant aligned with `llround` semantics and PPC exception/ABI constraints.
- Risks: Float range cutoffs and final adjustment logic are brittle around boundary values.
- Study notes: Simpler than double variant due to smaller mantissa/exponent space.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/s_lrint.c`
- Purpose: PPC32 `__lrint(double)` with shared aliasing to float entry points.
- Important symbols/configuration:
  - `NO_MATH_REDIRECT` plus temporary macro redirection avoids header redirect conflicts.
  - Inline asm `fctiw` conversion to integer in current rounding mode.
  - Symbol sharing: `strong_alias(__lrint, __lrintf)` and both libm aliases.
- Dependencies: `<math.h>`, `fenv_private.h`, libm alias macros.
- Integration role: Provides one implementation body for both `lrint` and `lrintf` on PPC32.
- Risks: Build relies on Makefile flags disabling builtin `lrintf`/`lrintf32`; otherwise signature/builtin mismatch risk.
- Study notes: Minimal code because PPC instruction already matches `lrint` rounding semantics.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/s_lround.c`
- Purpose: PPC32 `__lround(double)` and aliased float form.
- Important symbols/configuration:
  - `_ARCH_PWR5X` uses `round`.
  - Else path manually emulates half-away-from-zero with `±0.5` biasing and integer-detection trick (`+/- 0x1p+52`).
  - Handles out-of-range forcing, then uses `fctiwz` to force invalid exceptions for oversized values.
  - `strong_alias(__lround, __lroundf)` and dual libm aliases.
- Dependencies: math/libm alias headers, PPC FP conversion instruction semantics.
- Integration role: Long-int rounding primitive for PPC32 with strict exception and tie behavior.
- Risks: Overflow boundary constants (`0x7fffffff.8p0`, `-0x80000000.8p0`) and exception forcing are subtle.
- Study notes: Closely related to `llround` logic but with 32-bit `long` range handling.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/s_lroundf.S`
- Purpose: Placeholder noting `__lroundf` is provided by `s_lround.S` via aliasing.
- Important symbols/configuration: No code; just documentation comment.
- Dependencies: Build system/source mapping.
- Integration role: Prevents duplicate implementation while preserving file presence in sysdeps layout.
- Risks: Low; confusion possible if expecting standalone float asm.
- Study notes: Functional behavior lives entirely in `s_lround.c`.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/setjmp-common.S`
- Purpose: Core PPC32 `__sigsetjmp` save path, with optional VMX state capture.
- Important symbols/configuration:
  - Entry symbol macro: `__sigsetjmp_symbol`; tail-calls `__sigjmp_save_symbol@local`.
  - Saves SP/LR/CR, GPR14-31, FPR14-31 into jmpbuf offsets.
  - Pointer hardening with `PTR_MANGLE*`.
  - Optional AltiVec save gated by `_dl_hwcap` + `PPC_FEATURE_HAS_ALTIVEC`, with aligned/misaligned vector save logic and `VRSAVE`.
  - Probe hook: `LIBC_PROBE(setjmp, ...)`.
- Dependencies: same family as longjmp (`pointer_guard.h`, `stap-probe.h`, `jmpbuf-offsets.h`/`novmxsetjmp.h`, rtld hwcap state).
- Integration role: Counterpart to `__longjmp-common.S`; defines saved context format and CPU-feature conditional fields.
- Risks: Any mismatch with longjmp restore offsets/order corrupts control flow/state restoration.
- Study notes: Misaligned VMX save path uses permutation to avoid overwriting adjacent memory.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/fpu/setjmp.S`
- Purpose: Builds versioned/non-versioned `__sigsetjmp` objects using the common body.
- Important symbols/configuration:
  - rtld build: plain `__sigsetjmp` + `__sigjmp_save`.
  - libc build: versioned VMX symbol `__vmx__sigsetjmp` as `GLIBC_2_3_4`, hidden aliasing.
  - Shared compatibility build emits non-VMX `GLIBC_2_0` symbol via `__NO_VMX__`.
- Dependencies: `libc-symbols.h`, `rtld-global-offsets.h`, `shlib-compat.h`, `setjmp-common.S`.
- Integration role: ABI/version management layer for setjmp family, paralleling longjmp wrapper strategy.
- Risks: Symbol version or macro ordering mistakes can break binary compatibility across glibc versions.
- Study notes: Essential for understanding dual jmpbuf formats (VMX vs non-VMX) across historic symbol versions.

