# Research: sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-ulong-xx.input

Source group: `group-003213-b7597d5d4546`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/Makefile`
- **Purpose:** Adds 32-bit-specific `scanf` integer conversion test variants when building `stdio-common`.
- **Key config/symbols:**  
  - `fmt-xscanf-int-convs += int long`  
  - `fmt-xscanf-uint-convs += uint ulong`
- **Dependencies/integration:** Guarded by `ifeq ($(subdir),stdio-common)`, so it only affects stdio test matrix generation.
- **Risk/study notes:** Missing/incorrect entries here would silently drop 32-bit coverage for signed/unsigned int/long scan paths.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/Versions`
- **Purpose:** 32-bit symbol version map adjustment for locale conversion helpers.
- **Key symbols:** Exposes `strtoll_l; strtoull_l;` under `GLIBC_2.3` in `libc`.
- **Dependencies/integration:** Works with glibc symbol versioning/linker scripts; comment documents historical 64-bit omission.
- **Risk/study notes:** Version-script edits are ABI-sensitive; wrong placement can break compatibility or symbol resolution across architectures.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/divdi3-symbol-hacks.h`
- **Purpose:** Avoids unnecessary PLT calls for compiler-emitted 64-bit div/mod helper symbols on 32-bit shared libc.
- **Key symbols/config:** Assembler aliases:  
  `__divdi3 = __divdi3_internal`, `__udivdi3 = __udivdi3_internal`, `__moddi3 = __moddi3_internal`, `__umoddi3 = __umoddi3_internal`.
- **Dependencies/integration:** Active only for `IS_IN(libc) && SHARED && !LIBC_NONSHARED`, not in assembler, not in `divdi3.c` self-build (`in_divdi3_c` guard).
- **Risk/study notes:** Deliberate symbol trickery; fragile if build flags/symbol names change.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/divdi3.c`
- **Purpose:** Implements 64-bit divide/modulo helpers for 32-bit targets (`__divdi3`, `__udivdi3`, `__moddi3`, `__umoddi3`).
- **Important symbols/config:**
  - Hard guard: `#if __WORDSIZE != 32 #error`.
  - Core worker: `__udivmoddi4(n, d, rp)` (unsigned divide + optional remainder).
  - Uses GMP low-level macros (`udiv_qrnnd`, `umul_ppmm`, `sub_ddmmss`) and normalization path controlled by `UDIV_NEEDS_NORMALIZATION`.
  - Endianness-dependent `DWunion` split.
  - `strong_alias(..._internal)` plus `compat_symbol(..., GLIBC_2_0)` for shared builds.
- **Dependencies/integration:** Depends on `gmp.h`, `stdlib/gmp-impl.h`, `stdbit.h`, libc symbol-version/alias machinery; consumed by compiler-generated helper calls and internal libc arithmetic paths.
- **Risk/study notes:** High regression sensitivity around normalization, shift-edge cases, divide-by-zero trap behavior (`d0 = 1 / d0` intentional), and ABI visibility rules.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/llabs.c`
- **Purpose:** 32-bit sysdeps wrapper for `llabs` and aliasing to `imaxabs`.
- **Important symbols:** Includes shared implementation `#include <stdlib/llabs.c>` then `weak_alias (llabs, imaxabs)`.
- **Dependencies/integration:** Reuses generic stdlib source, adds inttypes alias expected by API.
- **Risk/study notes:** Alias correctness matters for `intmax_t` API consistency.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/lldiv.c`
- **Purpose:** 32-bit sysdeps wrapper for `lldiv`, with alias plumbing for `imaxdiv`.
- **Important symbols/config:** Temporary macro rename (`#define imaxdiv __libc_imaxdiv`) before including `stdlib/lldiv.c`, then `weak_alias (lldiv, imaxdiv)`.
- **Dependencies/integration:** Prevents alias clashes while reusing common implementation.
- **Risk/study notes:** Preprocessor alias trick is brittle if upstream symbol naming changes.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-int-d.input`
- **Purpose:** Data-driven tests for `%d` into 32-bit `int`.
- **Important patterns:** Exercises overflow/underflow clamping, signs, whitespace, assignment suppression (`%*d`), and width limits (`%1d`, `%2d`, `%8d`, `%15d`).
- **Dependencies/integration:** Consumed by scanf-format test harness (not shown) that parses colon-delimited expected outcomes.
- **Risk/study notes:** Encodes saturating behavior at `INT_MIN/INT_MAX`; if parser semantics change, many edge rows fail.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-int-i.input`
- **Purpose:** `%i` tests for 32-bit `int` with base autodetection.
- **Important patterns:** Decimal/hex/octal plus binary prefixes (`0b`/`0B`), width truncation, signed overflow clamp, suppression/whitespace variants.
- **Dependencies/integration:** Validates glibc `%i` handling across prefixes and field-width interactions.
- **Risk/study notes:** Binary-prefix acceptance is a key compatibility point; width+prefix corner cases are easy to break.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-long-d.input`
- **Purpose:** `%ld` tests on 32-bit where `long` == 32-bit signed.
- **Important patterns:** Mirrors `int %d` expectations (same numeric limits), including overflow clamp and width/suppression behavior.
- **Dependencies/integration:** Ensures `long` path is independently exercised even when width matches `int`.
- **Risk/study notes:** Detects accidental divergence between `%d` and `%ld` scanner code paths.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-long-i.input`
- **Purpose:** `%li` tests (`long` + base autodetect) on 32-bit.
- **Important patterns:** Same base matrix as `%i` (`0x`, octal, `0b`), with signed saturation and width/prefix edge cases.
- **Dependencies/integration:** Confirms `%i` logic is consistent in `long` destination path.
- **Risk/study notes:** Particularly sensitive to parser-state bugs around sign + prefix + width.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-uint-b.input`
- **Purpose:** `%b` tests for unsigned int binary input.
- **Important patterns:** Accepts plain binary and `0b/0B`; includes negative inputs mapping via unsigned wrap semantics, overflow saturation to `UINT_MAX`, widths/suppression/whitespace.
- **Dependencies/integration:** Validates glibc binary-conversion extension for unsigned targets.
- **Risk/study notes:** `%b` is nontraditional in older C environments; cross-libc portability differs.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-uint-o.input`
- **Purpose:** `%o` tests for unsigned int octal scanning.
- **Important patterns:** Negative input wrap, max/overflow (`37777777777`, `40000000000`…), width truncation behavior, plus-sign handling.
- **Dependencies/integration:** Covers octal parser branch and unsigned assignment semantics.
- **Risk/study notes:** Field width + leading zero interactions are a common source of regressions.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-uint-u.input`
- **Purpose:** `%u` tests for unsigned decimal.
- **Important patterns:** Negative input accepted then wrapped, overflow saturates to `UINT_MAX`, widths and explicit `+` handling.
- **Dependencies/integration:** Baseline unsigned decimal behavior checks for 32-bit.
- **Risk/study notes:** Confirms expected glibc behavior that may differ from simplistic “reject negatives for unsigned” assumptions.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-uint-x.input`
- **Purpose:** `%x` tests for unsigned hex scanning.
- **Important patterns:** Case-insensitive digits/prefixes, negative wrap, overflow to `UINT_MAX`, width-limited parse with and without `0x`.
- **Dependencies/integration:** Hex scanner branch validation.
- **Risk/study notes:** Prefix handling under narrow widths (`%1x`, `%2x`) is especially fragile.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-uint-xx.input`
- **Purpose:** `%X` tests for unsigned hex (uppercase format specifier).
- **Important patterns:** Input accepts mixed-case hex/prefix forms; expected behavior matches `%x`.
- **Dependencies/integration:** Ensures `%X` path is functionally equivalent to `%x`.
- **Risk/study notes:** Catches accidental case-sensitive parser behavior.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-ulong-b.input`
- **Purpose:** `%lb` tests for unsigned long binary on 32-bit (`unsigned long` == 32-bit).
- **Important patterns:** Same semantics as `%b` unsigned int (wrap/saturation/width/prefix handling).
- **Dependencies/integration:** Distinct destination type path validation for `unsigned long`.
- **Risk/study notes:** Guards against `unsigned int` vs `unsigned long` codepath drift despite equal width here.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-ulong-o.input`
- **Purpose:** `%lo` unsigned long octal tests.
- **Important patterns:** Mirrors `%o` unsigned-int matrix with 32-bit unsigned long limits and width effects.
- **Dependencies/integration:** Exercises octal scanner + `unsigned long` assignment.
- **Risk/study notes:** Useful for detecting incorrect type-specific range checks.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-ulong-u.input`
- **Purpose:** `%lu` unsigned long decimal tests.
- **Important patterns:** Negative wrap, positive overflow saturation, width/suppression/whitespace variants.
- **Dependencies/integration:** Decimal unsigned-long assignment path coverage.
- **Risk/study notes:** Confirms consistent semantics with `%u` in 32-bit ABI context.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-ulong-x.input`
- **Purpose:** `%lx` unsigned long hex tests.
- **Important patterns:** Mixed-case input acceptance, prefix parsing, width truncation, overflow/wrap behavior.
- **Dependencies/integration:** Hex parser validation for `unsigned long`.
- **Risk/study notes:** Prefix + width edge cases remain the highest-value checks.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-32/tst-scanf-format-ulong-xx.input`
- **Purpose:** `%lX` unsigned long hex tests with uppercase specifier.
- **Important patterns:** Behavioral parity with `%lx` across sign/prefix/width/overflow variants.
- **Dependencies/integration:** Confirms `%lX` dispatch does not diverge from `%lx`.
- **Risk/study notes:** Large matrix is mostly redundancy by design to prevent subtle parser regressions.



