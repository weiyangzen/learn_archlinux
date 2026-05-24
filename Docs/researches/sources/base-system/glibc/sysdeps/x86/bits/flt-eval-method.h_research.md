# Research: sources/base-system/glibc/sysdeps/x86/bits/flt-eval-method.h

Source group: `group-003219-4239481a55ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/x86/bits/dl_find_object.h`
- **Purpose:** x86-specific feature macros for `dl_find_object` support metadata, especially EH-frame related fields.
- **Important symbols/config:** `DLFO_STRUCT_HAS_EH_DBASE` (0 on `__x86_64__`, 1 otherwise), `DLFO_STRUCT_HAS_EH_COUNT` (0), `DLFO_EH_SEGMENT_TYPE` (`PT_GNU_EH_FRAME`).
- **Dependencies:** Must be included via `<dlfcn.h>` (`_DLFCN_H` enforcement). Relies on ELF program-header constants.
- **Integration role:** Shapes libc/loader-visible struct layout expectations for unwind/discovery paths on x86 variants.
- **Risks:** ABI/layout mismatch if arch macros are wrong or if consumers include this header directly.
- **Study notes:** Key signal is that 32-bit x86 and x86_64 differ in EH dbase presence.

## `sources/base-system/glibc/sysdeps/x86/bits/endianness.h`
- **Purpose:** Declares byte order for x86 targets.
- **Important symbols/config:** `__BYTE_ORDER` set to `__LITTLE_ENDIAN`.
- **Dependencies:** Must be included through `<endian.h>` (`_BITS_ENDIAN_H` gate).
- **Integration role:** Used by low-level headers/macros that depend on compile-time endianness.
- **Risks:** Very low; only dangerous if bypassing wrapper include discipline.
- **Study notes:** Confirms i386/x86_64 are treated uniformly as little-endian.

## `sources/base-system/glibc/sysdeps/x86/bits/floatn.h`
- **Purpose:** x86 policy layer for TS 18661-3 floating extensions (`_Float128`, `_Float64x`) and compiler-compat fallbacks.
- **Important symbols/config:** `__HAVE_FLOAT128`, `__HAVE_DISTINCT_FLOAT128`, `__HAVE_FLOAT64X`, `__HAVE_FLOAT64X_LONG_DOUBLE`, `__f128(x)`, `__CFLOAT128`, fallback typedefs/builtins for older GCC/Clang.
- **Dependencies:** `<features.h>` for compiler/version probes (`__GNUC_PREREQ`, `__glibc_clang_prereq`, `__glibc_has_attribute` style infrastructure), then `<bits/floatn-common.h>`.
- **Integration role:** Central compatibility shim letting libc headers expose stable floatN APIs across mixed compiler generations and C/C++ modes.
- **Risks:** High subtlety around compiler-version conditionals; wrong branch can cause type ABI drift or missing builtins. Intel SYCL exclusion is a notable special case.
- **Study notes:** Distinguish “format availability” vs “ABI-distinctness”; this file mostly gates declarations rather than implementing arithmetic.

## `sources/base-system/glibc/sysdeps/x86/bits/flt-eval-method.h`
- **Purpose:** Defines glibc’s effective floating-expression evaluation mode macro for x86.
- **Important symbols/config:** `__GLIBC_FLT_EVAL_METHOD` derived from `__FLT_EVAL_METHOD__`; maps `-1` to `2`; defaults to `0` on x86_64, `2` otherwise.
- **Dependencies:** Must come via `<math.h>` (`_MATH_H` check).
- **Integration role:** Normalizes compiler behavior so math headers and libc code can reason about intermediate precision consistently.
- **Risks:** Precision/rounding behavior changes if compiler macro semantics differ; can affect numerics and test expectations.
- **Study notes:** The `-1 -> 2` mapping is a compatibility normalization for x87-style excess precision semantics.

## `sources/base-system/glibc/sysdeps/x86/bits/fp-logb.h`
- **Purpose:** Declares x86 behavior flags for `logb` edge-case results.
- **Important symbols/config:** `__FP_LOGB0_IS_MIN=1`, `__FP_LOGBNAN_IS_MIN=1`.
- **Dependencies:** `<math.h>` inclusion path required.
- **Integration role:** Guides math header/function semantics for zero/NaN `logb` cases on this architecture family.
- **Risks:** If mismatched with actual libm behavior, standards conformance and callers’ edge-case handling break.
- **Study notes:** Minimal file, but semantically important for floating-point corner-case contracts.

## `sources/base-system/glibc/sysdeps/x86/bits/indirect-return.h`
- **Purpose:** Defines `__INDIRECT_RETURN` annotation for `swapcontext`-style control flow on CET shadow-stack systems.
- **Important symbols/config:** If `__CET__ & 2`, use `__attribute__((__indirect_return__))` when available, else fallback `__returns_twice__`; otherwise empty.
- **Dependencies:** Must be included via `<ucontext.h>`; depends on compiler attribute support probes.
- **Integration role:** Prevents unsafe optimizer assumptions for functions that resume via indirect branch under CET.
- **Risks:** Missing/wrong annotation can create miscompilations in context-switch paths, especially with modern control-flow hardening.
- **Study notes:** Security-hardened ABI/optimizer contract file, not a runtime implementation.

## `sources/base-system/glibc/sysdeps/x86/bits/link.h`
- **Purpose:** x86/x86_64 audit interface ABI definitions for PLT enter/exit hooks (`LD_AUDIT` path).
- **Important symbols/config:** Register/retval structs (`La_i86_regs`, `La_i86_retval`, `La_x86_64_regs`, `La_x86_64_retval`, vector unions/types), hook prototypes (`la_*_gnu_pltenter`, `la_*_gnu_pltexit`), x32 aliases.
- **Dependencies:** Included through `<link.h>`; relies on ELF types (`Elf32_Sym`, `Elf64_Sym`, `Elf*_Addr`), integer types, GCC vector attributes.
- **Integration role:** Defines architecture-specific binary contract between dynamic loader and auditing modules.
- **Risks:** Very high ABI sensitivity: field order/alignment/vector layout must match loader expectations exactly; compiler attribute differences can break third-party auditors.
- **Study notes:** Compare 32-bit, x86_64, and x32 paths carefully; `__ILP32__` branches affect padding/extra fields.

## `sources/base-system/glibc/sysdeps/x86/bits/setjmp.h`
- **Purpose:** Defines machine-dependent internal `__jmp_buf` layout for x86 family.
- **Important symbols/config:** `__jmp_buf` size/type varies: 64-bit wordsize uses `long[8]`; x32-on-x86_64 uses `long long[8]`; 32-bit x86 uses `int[6]`.
- **Dependencies:** Must come from `<setjmp.h>` or `<pthread.h>`; uses `<bits/wordsize.h>` and `_ASM` guard.
- **Integration role:** Core ABI underpinning for `setjmp`/`longjmp` and related cancellation/context machinery.
- **Risks:** Any layout mismatch is catastrophic (stack/register restore corruption, undefined control flow).
- **Study notes:** Distinguish LP64 vs x32 vs i386, not just “64-bit vs 32-bit CPU”.

## `sources/base-system/glibc/sysdeps/x86/bits/wordsize.h`
- **Purpose:** Determines x86 word-size and syscall-width feature macros.
- **Important symbols/config:** `__WORDSIZE` (64 for x86_64 non-ILP32, else 32), `__WORDSIZE32_SIZE_ULONG`, `__WORDSIZE32_PTRDIFF_LONG`, `__WORDSIZE_TIME64_COMPAT32=1`, `__SYSCALL_WORDSIZE=64` on x86_64 (including x32).
- **Dependencies:** Preprocessor arch macros only (`__x86_64__`, `__ILP32__`).
- **Integration role:** Foundational configuration header consumed by many other `bits/*` headers for type/ABI selection.
- **Risks:** Mis-detection propagates widely into type sizes, syscall wrappers, and time ABI behavior.
- **Study notes:** Important nuance: x32 is 32-bit userland wordsize with 64-bit syscall ABI.

