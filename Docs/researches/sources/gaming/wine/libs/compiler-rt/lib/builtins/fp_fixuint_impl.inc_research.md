# Research: sources/gaming/wine/libs/compiler-rt/lib/builtins/fp_fixuint_impl.inc

Source group: `group-020030-3be877dd22cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/assembly.h`
- Purpose: Cross-platform assembler macro layer for compiler-rt builtin assembly sources.
- Important symbols/config: `SEPARATOR`, `HIDDEN`, `LOCAL_LABEL`, `SYMBOL_IS_FUNC`, `DEFINE_COMPILERRT_*`, ARM mode helpers (`DEFINE_CODE_STATE`, `IT/ITT/ITE`, `JMP`, `POP_PC`), ARM64EC `FUNC_SYMBOL` hashing behavior, `NO_EXEC_STACK_DIRECTIVE`.
- Dependencies: Compiler predefined macros (`__ELF__`, `__APPLE__`, `__arm__`, `__thumb*`, `__ARM_EABI__`, `__arm64ec__`).
- Integration role: Normalizes symbol naming/visibility/function typing across ELF/Mach-O/COFF and ARM ISA modes so handwritten asm routines link correctly.
- Risks/study notes: Many ABI-sensitive branches; wrong macro path can break symbol resolution or code-state transitions (ARM/Thumb). `__ARM_ARCH` assumptions and preconditions should be validated per target toolchain.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/ctzdi2.c`
- Purpose: Implements `__ctzdi2` (count trailing zeros in 64-bit signed input, precondition `a != 0`).
- Important symbols/config: `dwords` split, branchless lane select via `f = -(x.s.low == 0)`, guarded builtin remap to `__ctzsi2` on specific GCC/arch combinations.
- Dependencies: `int_lib.h`, compiler builtin `__builtin_ctz`, fallback `__ctzsi2`.
- Integration role: Supplies runtime helper when target lacks direct 64-bit ctz lowering.
- Risks/study notes: Caller must avoid zero input; special GCC recursion workaround indicates fragile backend behavior on some 64-bit non-ctz platforms.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/divdi3.c`
- Purpose: Signed 64-bit division helper `__divdi3`.
- Important symbols/config: Sign extraction with arithmetic shift, absolute-value transform, quotient sign reapply, unsigned core call `__udivmoddi4`.
- Dependencies: `int_lib.h`, `__udivmoddi4`.
- Integration role: Canonical signed wrapper over unsigned long division routine.
- Risks/study notes: Division-by-zero handling delegated to unsigned backend behavior; two’s-complement and arithmetic-right-shift assumptions are required.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/divmoddi4.c`
- Purpose: Returns signed 64-bit quotient and writes remainder (`*rem`).
- Important symbols/config: `d = __divdi3(a,b)` then `*rem = a - d*b`.
- Dependencies: `int_lib.h`, `__divdi3`.
- Integration role: Convenience ABI function used by frontends needing quotient+remainder in one call.
- Risks/study notes: Potential overflow in `d*b` on edge cases is expected in two’s-complement wrap model used by these builtins.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/divmodsi4.c`
- Purpose: Signed 32-bit quotient+remainder helper.
- Important symbols/config: Same pattern as 64-bit variant using `__divsi3`.
- Dependencies: `int_lib.h`, `__divsi3`.
- Integration role: ABI support for codegen requiring both results.
- Risks/study notes: Same signed-overflow model caveat as `divmoddi4`.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/divsi3.c`
- Purpose: Signed 32-bit division `__divsi3`.
- Important symbols/config: Sign normalization and restoration; computes unsigned division as `(su_int)a/(su_int)b`; ARM EABI alias `__aeabi_idiv`.
- Dependencies: `int_lib.h`; may lower to `__udivsi3` if hardware unsigned divide absent.
- Integration role: Fundamental signed division runtime for targets lacking native lowering.
- Risks/study notes: Division-by-zero behavior not explicitly guarded; ABI aliasing depends on ELF support and ARM EABI config.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/divti3.c`
- Purpose: Signed 128-bit division `__divti3` when `CRT_HAS_128BIT`.
- Important symbols/config: Same sign-strip/reapply scheme, delegates to `__udivmodti4`.
- Dependencies: `int_lib.h`, `CRT_HAS_128BIT`, `__udivmodti4`.
- Integration role: Extends integer runtime ops to TI mode platforms.
- Risks/study notes: Entire file is feature-gated; portability depends on compiler support for 128-bit integer mode.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/emutls.c`
- Purpose: Implements emulated TLS (`__emutls_get_address`) for environments lacking native ELF TLS model compatibility.
- Important symbols/config: `__emutls_control`, per-thread `emutls_address_array`, one-time init, lock+atomic index assignment, platform branches (`pthread` vs Win32 TLS), Bionic destructor-round delay (`EMUTLS_SKIP_DESTRUCTOR_ROUNDS`), custom aligned alloc/free.
- Dependencies: `int_lib.h`, `int_util.h`, libc alloc/string, pthread APIs or Win32 TLS/critical-section APIs, atomics (`__atomic_*` or MSVC interlocked fallback).
- Integration role: Runtime backing for compiler-generated `__emutls_v.*` control objects and thread-local storage emulation.
- Risks/study notes: Concurrency/lifecycle heavy code; destructor-order subtleties are platform-specific. Alignment checks and abort-on-failure are strict by design.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/fixdfdi.c`
- Purpose: Convert `double` to signed 64-bit integer (`__fixdfdi`).
- Important symbols/config: Hardware-FP path uses `__fixunsdfdi` with sign handling; soft-float path includes `fp_fixint_impl.inc`; ARM EABI alias/wrapper `__aeabi_d2lz`.
- Dependencies: `fp_lib.h`, optional `fp_fixint_impl.inc`, `__fixunsdfdi`.
- Integration role: ABI conversion builtin for float-to-int lowering.
- Risks/study notes: Saturation semantics in soft-float path; hardware path relies on helper behavior and FP exception side effects.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/fixsfdi.c`
- Purpose: Convert `float` to signed 64-bit integer (`__fixsfdi`).
- Important symbols/config: Mirrors `fixdfdi` with `__fixunssfdi`; ARM EABI alias `__aeabi_f2lz`.
- Dependencies: `fp_lib.h`, optional `fp_fixint_impl.inc`, `__fixunssfdi`.
- Integration role: Single-precision counterpart for compiler conversion lowering.
- Risks/study notes: Same hard/soft-float behavioral split and saturation expectations.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/fixunsdfdi.c`
- Purpose: Convert `double` to unsigned 64-bit integer (`__fixunsdfdi`).
- Important symbols/config: Hardware path splits into high/low 32-bit chunks using `2^32`; non-positive returns 0; soft path via `fp_fixuint_impl.inc`; ARM EABI `__aeabi_d2ulz`.
- Dependencies: `fp_lib.h`, optional `fp_fixuint_impl.inc`.
- Integration role: Core unsigned conversion helper used directly and by signed wrappers.
- Risks/study notes: Precision/rounding edge behavior near 64-bit limits is critical; saturation handled in soft path.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/fixunssfdi.c`
- Purpose: Convert `float` to unsigned 64-bit integer (`__fixunssfdi`).
- Important symbols/config: Promotes to `double`, then same high/low split; soft path via `fp_fixuint_impl.inc`; ARM EABI `__aeabi_f2ulz`.
- Dependencies: `fp_lib.h`, optional include impl.
- Integration role: Unsigned single-precision conversion builtin.
- Risks/study notes: Promotion to `double` simplifies math but precision boundaries still need careful tests.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/floatdidf.c`
- Purpose: Convert signed 64-bit int to `double` with round-to-even semantics.
- Important symbols/config: Hardware path uses bias constants (`2^52`, `2^32`) and bit tricks; soft path manually normalizes/rounds and packs `double_bits`; ARM EABI alias `__aeabi_l2d`.
- Dependencies: `int_lib.h`, `double_bits`, builtin clz in soft path.
- Integration role: Integer-to-double ABI primitive.
- Risks/study notes: Manual rounding logic is subtle; verify tie-to-even and boundary values (`INT64_MIN`, large odd integers).

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/floatdisf.c`
- Purpose: Convert signed 64-bit int to `float`.
- Important symbols/config: Sign extraction, significant-digit counting via `__builtin_clzll`, manual rounding/packing into `float_bits`; ARM EABI alias `__aeabi_l2f`.
- Dependencies: `int_lib.h`.
- Integration role: Narrower-precision int-to-float runtime helper.
- Risks/study notes: Significant precision loss for large inputs is intentional; tie handling depends on P/Q/R logic.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/floatundidf.c`
- Purpose: Convert unsigned 64-bit int to `double`.
- Important symbols/config: Hardware trick with `2^84`, `2^52` constants and split words; soft path manual normalize/round/pack; ARM EABI alias `__aeabi_ul2d`.
- Dependencies: `int_lib.h`.
- Integration role: Unsigned integer to double conversion runtime.
- Risks/study notes: Constant-based construction is optimized but non-obvious; soft/hard paths should be cross-validated for exactness.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/floatundisf.c`
- Purpose: Convert unsigned 64-bit int to `float`.
- Important symbols/config: Manual rounding pipeline and IEEE-754 field packing; ARM EABI alias `__aeabi_ul2f`.
- Dependencies: `int_lib.h`.
- Integration role: Unsigned int-to-float builtin used by codegen on limited targets.
- Risks/study notes: Large values rapidly quantize; correctness hinges on sticky-bit handling in rounding stages.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/fp_fixint_impl.inc`
- Purpose: Shared inline implementation for floating-point to signed integer conversion in soft-float builds.
- Important symbols/config: `__fixint(fp_t)`, extracts sign/exponent/significand via `fp_lib.h` masks, zero for negative exponent, saturation to `[fixint_min, fixint_max]`.
- Dependencies: Requires `fixint_t`/`fixuint_t` typedefs and `fp_lib.h` constants.
- Integration role: Included by multiple `fix*` source files to avoid duplication.
- Risks/study notes: Treats out-of-range as saturation, not trap/undefined; confirm this matches expected compiler-rt ABI semantics.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/fp_fixuint_impl.inc`
- Purpose: Shared soft-float inline conversion to unsigned integer.
- Important symbols/config: `__fixuint(fp_t)`, negative sign or exponent<0 => 0, too-large exponent => all-ones saturation.
- Dependencies: `fp_lib.h`, caller-provided `fixuint_t`.
- Integration role: Reused unsigned conversion core for `fixuns*` builtins.
- Risks/study notes: Saturation to max unsigned on overflow is deliberate; NaN behavior follows bit-decomposition path, worth targeted tests.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/fp_lib.h`
- Purpose: Central soft-float configuration/utilities for binary32/binary64/(some)binary128 operations.
- Important symbols/config: Type families (`rep_t`, `fp_t`), masks (`signBit`, `exponentMask`, etc.), helpers (`toRep`, `fromRep`, `normalize`, wide multiply/shift helpers), precision-select macros (`SINGLE_PRECISION`, `DOUBLE_PRECISION`, `QUAD_PRECISION`), fallback `__compiler_rt_logb*`.
- Dependencies: `int_lib.h`, `int_math.h`, compiler builtins, endian macros (`_YUGA_BIG_ENDIAN`).
- Integration role: Foundational header consumed by most FP builtin implementations.
- Risks/study notes: Compile-time mode selection is strict; mismatched precision macro causes build failure. Endianness and IEEE assumptions are explicit and critical.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/int_endianness.h`
- Purpose: Determines target endianness macros for compiler-rt internals.
- Important symbols/config: Defines `_YUGA_LITTLE_ENDIAN` / `_YUGA_BIG_ENDIAN` using compiler builtins or OS headers; hard error if unresolved.
- Dependencies: Platform headers (`sys/endian.h`, `machine/endian.h`, Solaris byteorder headers) or compiler predefined macros.
- Integration role: Enables layout-correct unions/struct overlays in integer/fp bit utilities.
- Risks/study notes: Nonstandard toolchains can fail detection path; this is a hard-stop compile error by design.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/int_lib.h`
- Purpose: Core internal config header for integer builtins ABI/types/prototypes.
- Important symbols/config: alias macros (`FNALIAS`, `COMPILER_RT_ALIAS`), ABI attributes (`COMPILER_RT_ABI`, `AEABI_RTABI`), inline/noinline portability macros, declarations for division/parity/clz-related helpers, MSVC shims for `__builtin_ctz/clz/clzll`.
- Dependencies: standard headers (or NetBSD kernel variants), `int_types.h`, `int_util.h`.
- Integration role: Common contract header included by nearly all integer builtin sources.
- Risks/study notes: Assumes two’s-complement + arithmetic right shift; unsupported aliasing on non-ELF is intentionally compile-error guarded.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/int_math.h`
- Purpose: Provides libm-like operations through compiler builtins or MSVC equivalents to avoid direct libm dependency.
- Important symbols/config: `crt_isfinite/isinf/isnan`, `crt_copysign*`, `crt_fabs*`, `crt_fmax*`, `crt_scalbn*`, `CRT_INFINITY`, `crt_logbl`.
- Dependencies: compiler builtins; MSVC path includes `<math.h>`, `<ymath.h>`.
- Integration role: Shared utility layer for FP builtins requiring math primitives.
- Risks/study notes: Behavior differences between builtin and MSVC wrappers should be monitored, especially for NaN/signaling edge cases.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/int_types.h`
- Purpose: Defines internal scalar/union types for 32/64/128-bit integer and FP bit manipulation.
- Important symbols/config: `si_int/su_int/di_int/du_int`, split unions (`dwords`, `udwords`, `twords`, `utwords`), 128-bit feature gate `CRT_HAS_128BIT`, `float_bits`, `double_bits`, complex typedef compatibility.
- Dependencies: `int_endianness.h`, compiler support for `mode(TI)` where enabled.
- Integration role: Structural backbone for cross-width arithmetic and reinterpret-cast style operations.
- Risks/study notes: Layout correctness depends on endianness macros and compiler support; MSVC disables 128-bit mode intentionally.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/int_util.h`
- Purpose: Declares common non-inline utility interfaces/macros.
- Important symbols/config: `compilerrt_abort()`, `__compilerrt_abort_impl`, compile-time assertion macros using `__COUNTER__`.
- Dependencies: `NORETURN`/`UNUSED` from `int_lib.h` include ordering in users.
- Integration role: Lightweight safety/assert infrastructure referenced across runtime code.
- Risks/study notes: Actual abort implementation is external (`int_util.c`), so linkage completeness matters.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/mingw_fixfloat.c`
- Purpose: MinGW/ARM Windows compatibility wrappers exposing alternate symbol names for int/float conversions.
- Important symbols/config: Wrapper exports `__dtoi64`, `__stoi64`, `__dtou64`, `__stou64`, `__i64tod`, `__i64tos`, `__u64tod`, `__u64tos`.
- Dependencies: `int_lib.h`, underlying conversion builtins.
- Integration role: ABI glue so toolchain/runtime expectations map onto compiler-rt implementations.
- Risks/study notes: Pure forwarding layer; correctness inherits underlying functions, but symbol availability is platform-critical.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/popcountdi2.c`
- Purpose: 64-bit population count (`__popcountdi2`).
- Important symbols/config: SWAR bit-hack reductions with masks `0x55..`, `0x33..`, `0x0F..`; final 7-bit result mask.
- Dependencies: `int_lib.h`.
- Integration role: Software fallback when target lacks native popcount instruction/lowering.
- Risks/study notes: Constant widths/suffixes must remain correct for portability and no sign-extension issues.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/popcountsi2.c`
- Purpose: 32-bit population count (`__popcountsi2`).
- Important symbols/config: Similar SWAR reduction steps, final mask `0x3F`.
- Dependencies: `int_lib.h`.
- Integration role: 32-bit fallback bitcount primitive.
- Risks/study notes: Straightforward and branchless; ensure compiler does not mis-optimize due to signedness if types change.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/udivdi3.c`
- Purpose: Unsigned 64-bit division wrapper `__udivdi3`.
- Important symbols/config: Returns `__udivmoddi4(a,b,0)`.
- Dependencies: `int_lib.h`, `__udivmoddi4`.
- Integration role: ABI entrypoint for quotient-only unsigned division.
- Risks/study notes: Division-by-zero semantics inherited from core implementation.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/udivmoddi4.c`
- Purpose: Core unsigned 64-bit division+remainder (`__udivmoddi4`) via shift/subtract long division.
- Important symbols/config: Numerous high/low-word special cases, power-of-two fast paths, normalization using `__builtin_clz/ctz`, iterative subtract with branchless carry extraction.
- Dependencies: `int_lib.h`, `udwords`.
- Integration role: Central backend for many signed/unsigned 64-bit divide/mod builtins.
- Risks/study notes: Most complex integer routine here; high chance of corner-case regressions (zero divisor, word-boundary shifts, exact powers of two). Needs exhaustive tests.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/udivmodsi4.c`
- Purpose: Unsigned 32-bit division+remainder helper.
- Important symbols/config: Uses `d = __udivsi3(a,b)` then `*rem = a - d*b`.
- Dependencies: `int_lib.h`, `__udivsi3`.
- Integration role: API convenience wrapper around quotient primitive.
- Risks/study notes: No null-check on `rem`; callers must pass valid pointer in this implementation.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/udivmodti4.c`
- Purpose: Core unsigned 128-bit division+remainder (`CRT_HAS_128BIT` only), analogous to 64-bit algorithm.
- Important symbols/config: Uses `utwords` halves, `__builtin_clzll/ctzll`, special-case lattice and iterative branchless subtraction.
- Dependencies: `int_lib.h`, 128-bit type support.
- Integration role: Fundamental backend for TI-mode divide/mod wrappers.
- Risks/study notes: Algorithmic complexity + 128-bit shifts make this high-risk; tests should focus on boundary shift counts and mixed high/low operand patterns.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/udivsi3.c`
- Purpose: Unsigned 32-bit division primitive `__udivsi3`.
- Important symbols/config: Bitwise long division from PowerPC guide; guards `d==0`/`n==0`; normalization by clz; ARM EABI alias `__aeabi_uidiv`.
- Dependencies: `int_lib.h`, builtins `__builtin_clz`.
- Integration role: Base quotient routine used directly and by mod/divmod helpers.
- Risks/study notes: `d==0` returns 0 (non-trapping), which may differ from hardware exception expectations; important for compatibility assumptions.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/udivti3.c`
- Purpose: Unsigned 128-bit quotient wrapper.
- Important symbols/config: Calls `__udivmodti4(a,b,0)` under `CRT_HAS_128BIT`.
- Dependencies: `int_lib.h`, `__udivmodti4`.
- Integration role: TI-mode quotient ABI entrypoint.
- Risks/study notes: Feature-gated; semantics fully delegated to `__udivmodti4`.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/umoddi3.c`
- Purpose: Unsigned 64-bit modulo `__umoddi3`.
- Important symbols/config: Calls `__udivmoddi4` and returns computed remainder.
- Dependencies: `int_lib.h`, `__udivmoddi4`.
- Integration role: Mod-only ABI helper.
- Risks/study notes: No independent logic; behavior follows core divide routine including divide-by-zero handling.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/umodsi3.c`
- Purpose: Unsigned 32-bit modulo `__umodsi3`.
- Important symbols/config: Computes `a - __udivsi3(a,b)*b`.
- Dependencies: `int_lib.h`, `__udivsi3`.
- Integration role: Lightweight mod helper when combined quotient/remainder API not used.
- Risks/study notes: Inherits divide-by-zero behavior from `__udivsi3`.

## `sources/gaming/wine/libs/compiler-rt/lib/builtins/umodti3.c`
- Purpose: Unsigned 128-bit modulo helper (`CRT_HAS_128BIT`).
- Important symbols/config: Remainder via `__udivmodti4`.
- Dependencies: `int_lib.h`, `__udivmodti4`.
- Integration role: TI-mode mod ABI entrypoint.
- Risks/study notes: Entirely delegated semantics; ensure consistent behavior with `udivti3`/`udivmodti4` during validation.

