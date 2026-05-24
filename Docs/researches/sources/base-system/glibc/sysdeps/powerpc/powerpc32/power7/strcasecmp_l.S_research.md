# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/strcasecmp_l.S

Source group: `group-002888-b45766391f21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/Implies`
- **Purpose:** Declares sysdeps inheritance for this POWER7 directory.
- **Important config/symbols:** Two implied parents: `powerpc/powerpc32/power6/fpu` and `powerpc/powerpc32/power6`.
- **Dependencies:** Relies on glibc sysdeps resolver order; this directory only overrides selected routines.
- **Integration role:** POWER7 picks up POWER6 baseline/FPU implementations unless a POWER7-specific file exists.
- **Risks/study notes:** Wrong inheritance ordering can silently select slower or incompatible routines.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/Makefile`
- **Purpose:** Per-subdir tuning flags for POWER7 string routines.
- **Important config/symbols:** In `subdir=string`, adds `-funroll-loops` for `strncase.c` and `strncase_l.c`.
- **Dependencies:** glibc per-sysdeps make fragment merge behavior.
- **Integration role:** Forces additional compiler loop unrolling only for specific case-insensitive bounded compare sources.
- **Risks/study notes:** Performance-sensitive; may increase code size and alter I-cache behavior.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/memchr.S`
- **Purpose:** Optimized bounded byte search (`memchr`) for POWER7.
- **Important symbols/config:** `ENTRY(__memchr)`, `cmpb` byte-compare strategy, `dcbt` prefetch, small-range fast path, endian-specific bit-position decode.
- **Dependencies:** POWER7 ISA (`cmpb`, `popcntw` in LE path), `sysdep.h` macros, ABI register conventions.
- **Integration role:** Provides architecture-tuned libc `memchr`; exports weak alias `memchr`.
- **Risks/study notes:** Careful overflow handling (`s + n` saturation) prevents range-wrap bugs; correctness depends on masking bytes before original pointer and last-word bound checks.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/memcmp.S`
- **Purpose:** Highly tuned `memcmp`/`bcmp`/`__memcmpeq` implementation for POWER7.
- **Important symbols/config:** `EALIGN(memcmp,4,0)`, large aligned/unaligned code trees, CR-field pipelining (`cr1/cr5/cr6/cr7`), LE/BE load variants (`lwbrx` vs `lwz`), stack save/restore for non-volatiles.
- **Dependencies:** POWER7 load/compare behavior, endian conditionals, glibc aliasing and hidden defs.
- **Integration role:** Core byte-sequence comparison for libc and internal equality checks (`__memcmpeq` alias).
- **Risks/study notes:** Very branch-dense; highest risk is subtle edge-case regressions in short-tail and unaligned/page-boundary logic. Commented guards show explicit avoidance of speculative faulting loads.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/memcpy.S`
- **Purpose:** Optimized non-overlap copy (`memcpy`) for POWER7.
- **Important symbols/config:** Size-tiered paths (`<32`, aligned large, unaligned large), VSX/Altivec instructions (`lxvd2x/stxvd2x`, `vperm`), alignment fixups, returns original dst.
- **Dependencies:** POWER7 vector facilities, `sysdep.h`, ABI stack/frame save for r30/r31.
- **Integration role:** Primary high-throughput copy primitive for libc callers requiring non-overlap semantics.
- **Risks/study notes:** Not `memmove`; overlap is UB by C standard. Unaligned vector path intentionally may recopy portions for throughput.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/mempcpy.S`
- **Purpose:** POWER7-optimized `mempcpy` (copy then return `dst+len`).
- **Important symbols/config:** `ENTRY(__mempcpy)`, structure closely mirrors `memcpy.S` with changed return epilogue (`add 3,30,5`).
- **Dependencies:** Same alignment/vector assumptions as `memcpy`.
- **Integration role:** Used by internal libc/string code needing post-copy end pointer.
- **Risks/study notes:** Same overlap caveat as `memcpy`; maintenance risk from near-duplicate logic diverging from `memcpy` fixes.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/memrchr.S`
- **Purpose:** Reverse bounded byte search (`memrchr`) for POWER7.
- **Important symbols/config:** Backward scanning with `cmpb`, descending prefetch hint (`dcbt ... ,16`), start/end masking, small-range path.
- **Dependencies:** Endian-specific load handling (`lwzx`/`lwbrx`) and trailing-match decode.
- **Integration role:** Provides optimized reverse search routine and weak alias `memrchr`.
- **Risks/study notes:** Reverse boundary math is delicate (`s+n-1` alignment and lower-bound checks) and easy to break in refactors.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/memset.S`
- **Purpose:** Optimized fill routine (`memset`) for POWER7.
- **Important symbols/config:** Three size classes (`small/medium/big`), value replication with `insrwi`, zero-specialized huge path using `dcbz`, mixed scalar/VSX store loops.
- **Dependencies:** POWER7 cache-line behavior (`dcbz` zeroing), stack temp to seed FP/VSX fill value.
- **Integration role:** Core libc memory fill primitive tuned for long buffers and zero-fill throughput.
- **Risks/study notes:** `dcbz` path is performance-critical and architecture-sensitive; must preserve strict tail handling and alignment transitions.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/rawmemchr.S`
- **Purpose:** Unbounded forward search for first matching byte (`rawmemchr`).
- **Important symbols/config:** `cmpb`-based word scanning, alignment prologue, LE/BE bit-index decode to compute byte offset.
- **Dependencies:** Caller guarantees target byte exists; no length guard by design.
- **Integration role:** Faster specialized primitive often used by internal string code where sentinel existence is known.
- **Risks/study notes:** If precondition is violated, it can scan beyond valid memory; correctness relies on API contract.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/strcasecmp.S`
- **Purpose:** Case-insensitive string compare using locale lowercase table.
- **Important symbols/config:** `__STRCMP` macro indirection, optional extended-locale model, TLS/GOT fetch of current locale in non-`_l` variant, 4-byte unrolled byte loop.
- **Dependencies:** `locale-defines.h` (`LOCALE_CTYPE_TOLOWER`), libc TLS locale state, SHARED/non-SHARED codegen paths.
- **Integration role:** Backend for `strcasecmp` and template include target for `strcasecmp_l`.
- **Risks/study notes:** Locale lookup path is integration-critical; incorrect TLS/GOT handling would break non-C locale behavior.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/strcasecmp_l.S`
- **Purpose:** Thin wrapper instantiating locale-explicit variant.
- **Important symbols/config:** Defines `USE_IN_EXTENDED_LOCALE_MODEL`, `STRCMP=strcasecmp_l`, `__STRCMP=__strcasecmp_l`, then includes `strcasecmp.S`.
- **Dependencies:** Template behavior in `strcasecmp.S`.
- **Integration role:** Reuses identical core compare loop while switching locale source from TLS default to argument locale.
- **Risks/study notes:** Macro-template coupling means edits in base file affect both symbols; verify both ABI signatures after changes.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/strchr.S`
- **Purpose:** Find first occurrence of `c` in C string, with null-termination semantics.
- **Important symbols/config:** Dual `cmpb` against `c` and `\0`, special `c==0` path (`L(null_match)`), two-word loop with merge logic.
- **Dependencies:** Endian-specific bit-index extraction, `index` weak alias.
- **Integration role:** High-frequency libc string search routine.
- **Risks/study notes:** Must correctly distinguish `c` before `\0`; LE path compares derived masks to decide whether match or no-match.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/strchrnul.S`
- **Purpose:** `strchrnul` implementation (returns pointer to `c` or terminating `\0`).
- **Important symbols/config:** Similar to `strchr` but no no-match null return; merged `c/null` detection drives final pointer result.
- **Dependencies:** POWER7 `cmpb`, endian-specific mask handling.
- **Integration role:** Utility primitive used by parsing/tokenization code paths expecting “match or end”.
- **Risks/study notes:** Logic is close to `strchr`; divergence bugs are possible when only one file is patched.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/strlen.S`
- **Purpose:** Optimized null-terminator scan (`strlen`).
- **Important symbols/config:** Initial misalignment mask, `cmpb` null-byte detection, two-word unrolled loop, LE/BE offset decode.
- **Dependencies:** POWER7 compare-byte instruction and branch behavior; alias/hide macros.
- **Integration role:** Fundamental libc string-length primitive.
- **Risks/study notes:** Early-word masking for pre-string bytes is correctness-critical for unaligned starts.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power7/strnlen.S`
- **Purpose:** Bounded string-length scan (`strnlen`) with max length cap.
- **Important symbols/config:** Computes end address (`s+n-1`), small-range path (`<=16`), loop bound to last valid word, returns `n` if no null found.
- **Dependencies:** Same `cmpb` machinery/endian handling as `strlen`, plus strict range checks.
- **Integration role:** Safe length primitive for bounded buffers in libc and applications.
- **Risks/study notes:** Off-by-one protection around last word is central; code explicitly checks found-null position against max length before returning.

