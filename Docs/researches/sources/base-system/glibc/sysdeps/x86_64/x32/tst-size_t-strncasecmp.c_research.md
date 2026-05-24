# Research: sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-strncasecmp.c

Source group: `group-003263-94f4431b676c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/x32/Implies-after`
- **Purpose:** Declares that this sysdeps layer implies `wordsize-32` after x32 selection.
- **Important config:** Single token `wordsize-32`; drives inclusion/selection of 32-bit-wordsize behavior in glibc sysdeps resolution.
- **Integration role:** Core ABI glue for x32 (ILP32 on x86_64) so generic code sees 32-bit word-size assumptions.
- **Risks/study notes:** Mis-ordering in sysdeps implication chains can silently pick wrong headers/macros for ABI-critical code.

### `sources/base-system/glibc/sysdeps/x86_64/x32/Makefile`
- **Purpose:** x32-specific build/test tuning per subdir (`elf`, `math`, `string`, `wcsmbs`).
- **Important symbols/config:**  
  `test-xfail-tst-platform-1 = yes`; `CFLAGS-s_llround.c += -fno-builtin-lround...`; extra `tests += tst-size_t-*`.
- **Dependencies:** glibc subdir build framework; test names must exist in this sysdeps tree.
- **Integration role:** Encodes known platform quirk (AT_PLATFORM=i686 on x32), math alias/compiler workaround, and enables ABI-regression tests for `size_t` argument handling.
- **Risks/study notes:** XFAIL can mask regressions if kernel/userspace behavior changes; `-fno-builtin-*` prevents compiler rewrites needed for alias semantics.

### `sources/base-system/glibc/sysdeps/x86_64/x32/_itoa.h`
- **Purpose:** Specializes integer-to-ASCII internals for x32.
- **Important symbols/config:** `_ITOA_NEEDED 0`, `_ITOA_WORD_TYPE unsigned long long int`, then `#include_next <_itoa.h>`.
- **Dependencies:** Upstream generic `_itoa.h` contract.
- **Integration role:** Forces 64-bit conversion word type despite 32-bit `long` in x32 ABI.
- **Risks/study notes:** Subtle formatting/perf bugs possible if `_ITOA_WORD_TYPE` mismatches arithmetic assumptions elsewhere.

### `sources/base-system/glibc/sysdeps/x86_64/x32/divdi3.c`
- **Purpose:** Explicit no-op override marker for this sysdeps path.
- **Important symbols/config:** Comment only.
- **Integration role:** Indicates no x32-specific `divdi3` implementation required here.
- **Risks/study notes:** Empty file can be confusing; correctness depends on inherited implementation chain.

### `sources/base-system/glibc/sysdeps/x86_64/x32/dl-tls.h`
- **Purpose:** TLS ABI definitions used by dynamic linker/runtime on x32/x86_64.
- **Important symbols/config:** `tls_index` with `uint64_t ti_module/ti_offset`; `__tls_get_addr`; `TLS_DTV_OFFSET 0`; `TLS_TP_OFFSET 0`.
- **Dependencies:** `<stdint.h>`, rtld TLS machinery.
- **Integration role:** Defines GOT TLS index representation and offset model used in runtime TLS relocations/access.
- **Risks/study notes:** ABI-critical layout; any width/offset drift breaks TLS access across DSOs.

### `sources/base-system/glibc/sysdeps/x86_64/x32/gmp-mparam.h`
- **Purpose:** GMP limb/word parameterization for x32 builds.
- **Important symbols/config:** `_LONG_LONG_LIMB`; `BITS_PER_MP_LIMB 64`, `BITS_PER_LONGINT 32`, etc.
- **Dependencies:** GMP headers (`__GMP_H__` include-order check).
- **Integration role:** Chooses 64-bit limbs on ILP32 ABI, balancing arithmetic throughput with 32-bit `long`.
- **Risks/study notes:** Include-order guard is important; wrong limb config causes ABI/perf/correctness issues in multi-precision math.

### `sources/base-system/glibc/sysdeps/x86_64/x32/string-optype.h`
- **Purpose:** Defines optimized string word-access type for x32.
- **Important symbols/config:** `typedef unsigned long long int __attribute__((__may_alias__)) op_t;`
- **Dependencies:** String/memory optimized implementations consuming `op_t`.
- **Integration role:** Ensures 64-bit word operations are legal under strict aliasing rules.
- **Risks/study notes:** `__may_alias__` is compiler-sensitive; removing it can introduce miscompilations.

### `sources/base-system/glibc/sysdeps/x86_64/x32/symbol-hacks.h`
- **Purpose:** Reuses generic symbol hack definitions.
- **Important symbols/config:** `#include <sysdeps/generic/symbol-hacks.h>`.
- **Integration role:** Confirms no x32-specific symbol hack delta required.
- **Risks/study notes:** Minimal file, but inheritance changes in generic header can affect x32 unexpectedly.

### `sources/base-system/glibc/sysdeps/x86_64/x32/sysdep.h`
- **Purpose:** x32 assembler/C asm-string macro remapping of LP-sized ops and registers.
- **Important symbols/config:** `LP_OP(insn)->insn##l`, `ASM_ADDR .long`, `R*_LP` macros map to 32-bit register names (`eax`, `r8d`, etc.) in assembler and string forms.
- **Dependencies:** base `sysdeps/x86_64/sysdep.h`, local `x86-lp_size.h`.
- **Integration role:** Central ABI bridge so assembly code uses ILP32-width operations on x86_64 ISA.
- **Risks/study notes:** High risk area; wrong register width macro causes truncation/ABI breakage.

### `sources/base-system/glibc/sysdeps/x86_64/x32/test-size_t.h`
- **Purpose:** Shared harness for x32 `size_t` calling-convention tests.
- **Important symbols/config:** `parameter_t` union overlays `size_t len` with function pointer to force/register-shape passing behavior.
- **Dependencies:** `string/test-string.h` (`TEST_MAIN`, `CALL`, `IMPL`, buffers, impl iteration).
- **Integration role:** Reproduces x32 hazard where only low 32 bits of a 64-bit register are valid for `size_t`.
- **Risks/study notes:** Relies on ABI/calling details and noinline/noclone call paths; compiler changes may weaken test intent.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-memchr.c`
- **Purpose:** Verifies `memchr`/`wmemchr` implementations consume `size_t` correctly under x32 register semantics.
- **Important symbols/config:** `IMPL(MEMCHR,1)`, `do_memchr(parameter_t,parameter_t)`, `FOR_EACH_IMPL`.
- **Dependencies:** `test-size_t.h`, optional `<wchar.h>`, support test-driver.
- **Integration role:** Per-implementation regression test over glibc string IFUNC variants.
- **Risks/study notes:** Expects search byte absent; false positives if buffer fixtures change.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-memcmp-2.c`
- **Purpose:** Negative-result `memcmp`/`wmemcmp` scenario with x32 `size_t` argument handling.
- **Important symbols/config:** Final element in `buf1` set to `1` to force `<0` result expectation.
- **Dependencies:** same harness/macros as other tests.
- **Integration role:** Complements equality test by checking sign behavior under full-length compare.
- **Risks/study notes:** Assumes data ordering in buffers yields negative result; sensitive to fixture initialization patterns.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-memcmp.c`
- **Purpose:** Equality-path `memcmp`/`wmemcmp` test for x32 size argument correctness.
- **Important symbols/config:** copies `buf2` to `buf1`, expects result `0` across all impls.
- **Dependencies:** test harness and support driver.
- **Integration role:** Baseline no-difference regression case.
- **Risks/study notes:** Does not cover positive-result branch (handled indirectly by `memcmp-2`).

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-memcpy.c`
- **Purpose:** Tests `memcpy` with x32 size passing.
- **Important symbols/config:** calls impl via `CALL`, then verifies destination equals source via `memcmp`.
- **Dependencies:** test harness + libc `memcmp`.
- **Integration role:** Detects truncation/extension errors in byte-count handling.
- **Risks/study notes:** No overlap/edge-case coverage; focused strictly on ABI-size propagation.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-memrchr.c`
- **Purpose:** Intended `memrchr` x32 size test (absent-char should return `NULL`).
- **Important symbols/config:** `TEST_NAME "memrchr"` and wrapper `do_memrchr`.
- **Dependencies:** test harness.
- **Integration role:** Adds reverse-search function to ABI regression matrix.
- **Risks/study notes:** `IMPL (memchr, 1)` appears unusual for a memrchr test; worth verifying whether macro/test framework intentionally maps by `TEST_NAME` or if this is a latent mismatch risk.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-memset.c`
- **Purpose:** Tests `memset`/`wmemset` count handling for x32.
- **Important symbols/config:** sets fill char `0x23`, validates all elements up to `src.len`.
- **Dependencies:** optional `<wchar.h>`, test harness.
- **Integration role:** Guards against count truncation in fill routines.
- **Risks/study notes:** Simple pattern test; no boundary at zero/very large lengths.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-strncasecmp.c`
- **Purpose:** Tests `strncasecmp` size argument correctness.
- **Important symbols/config:** copies `buf2` into `buf1`, expects compare result `0`.
- **Dependencies:** harness + libc string APIs.
- **Integration role:** Extends x32 size_t ABI checks to case-insensitive compare path.
- **Risks/study notes:** Comment typo (`strncaecmp`) is harmless but indicates low-risk doc drift.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-strncat.c`
- **Purpose:** Tests `strncat` with x32 `size_t` semantics.
- **Important symbols/config:** destination length `page_size - 1`, resets `buf1[0]='\0'`, validates prefix with `strncmp`.
- **Dependencies:** harness + string APIs.
- **Integration role:** Covers concatenation path where byte-count is externally provided.
- **Risks/study notes:** Validation checks prefix equality but not final NUL placement/overflow boundaries.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-strncmp.c`
- **Purpose:** Tests `strncmp`/`wcsncmp` with x32-sized length passing.
- **Important symbols/config:** macro-selects narrow/wide variants; uses `STRNCPY` setup then expects zero compare.
- **Dependencies:** harness, optional `<wchar.h>`.
- **Integration role:** Shared template for both narrow and wide compare tests.
- **Risks/study notes:** Only equality case covered in this template.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-strncpy.c`
- **Purpose:** Tests `strncpy` count behavior under x32 ABI.
- **Important symbols/config:** after copy, compares destination/source via `strncmp(dest.len)`.
- **Dependencies:** harness + libc string.
- **Integration role:** Regression guard for copy-count interpretation.
- **Risks/study notes:** Does not explicitly test padding semantics when source shorter than count.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-strnlen.c`
- **Purpose:** Tests `strnlen`/`wcsnlen` maximum-count handling with x32 register-lower-32-bits behavior.
- **Important symbols/config:** `do_strnlen` calls `CALL(&a, a.p, b.len)`, expects returned `size`.
- **Dependencies:** harness, optional `<wchar.h>`.
- **Integration role:** Length-query coverage complements copy/compare/search tests.
- **Risks/study notes:** Error format uses `%x` for `size_t`; diagnostic-only but can truncate print on wider hosts.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-wcsncmp.c`
- **Purpose:** Wide-char instantiation of `tst-size_t-strncmp.c`.
- **Important symbols/config:** `#define WIDE 1` then include template.
- **Dependencies:** template file behavior/macros.
- **Integration role:** Avoids duplication while ensuring wide-char path is tested.
- **Risks/study notes:** Template-coupled; changes in base test affect both narrow and wide variants.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-wcsnlen.c`
- **Purpose:** Wide-char instantiation of `strnlen` size_t ABI test.
- **Important symbols/config:** `#define WIDE 1` include template.
- **Dependencies:** `tst-size_t-strnlen.c`.
- **Integration role:** Ensures wchar length function follows same x32 argument rules.
- **Risks/study notes:** Same template-coupling caveat.

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-wmemchr.c`
- **Purpose:** Wide-char instantiation of `memchr` test.
- **Important symbols/config:** `#define WIDE 1` include template.
- **Dependencies:** `tst-size_t-memchr.c`.
- **Integration role:** Adds wchar memory-search variant into same ABI regression family.
- **Risks/study notes:** Inherits all assumptions from base template (buffer content and absent needle).

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-wmemcmp.c`
- **Purpose:** Wide-char instantiation of equality `memcmp` test.
- **Important symbols/config:** `#define WIDE 1` include template.
- **Dependencies:** `tst-size_t-memcmp.c`.
- **Integration role:** Validates wide memory compare behavior with x32 size passing.
- **Risks/study notes:** Does not cover sign branches (those are in `memcmp-2` template for wide builds if wired).

### `sources/base-system/glibc/sysdeps/x86_64/x32/tst-size_t-wmemset.c`
- **Purpose:** Wide-char instantiation of `memset` count test.
- **Important symbols/config:** `#define WIDE 1` include template.
- **Dependencies:** `tst-size_t-memset.c`.
- **Integration role:** Ensures wchar fill routines obey x32 count ABI.
- **Risks/study notes:** Same boundary limitations as base memset test.

### `sources/base-system/glibc/sysdeps/x86_64/x32/x86-lp_size.h`
- **Purpose:** Encodes LP size for x32 (4 bytes) for assembler and C contexts.
- **Important symbols/config:** `LP_SIZE 4` in assembler, `"4"` string in C preprocessor contexts.
- **Dependencies:** Included by x32 sysdep macros and assembly helpers.
- **Integration role:** Foundational width constant consumed by low-level macro logic (addressing, operand selection).
- **Risks/study notes:** Tiny but ABI-critical; wrong value cascades into widespread mis-sized operations.

