# Research: sources/base-system/glibc/sysdeps/s390/multiarch/dl-symbol-redir-ifunc.h

Source group: `group-003008-5138103e6ff1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/s390/multiarch/8bit-generic.c`
- **Purpose:** S/390 multiarch iconv backend for generic 8-bit charsets, with both C fallback and z13 vectorized fast paths.
- **Important symbols/config:**
  - Build gates: `HAVE_S390_VX_ASM_SUPPORT`, `HAVE_S390_VX_GCC_SUPPORT`.
  - Fallback generation: includes `iconvdata/8bit-generic.c` as `__from_generic_c` / `__to_generic_c`.
  - Vector loops: `__from_generic_vx`, `__to_generic_vx` via `iconv/loop.c`.
  - Runtime dispatch: `s390_libc_ifunc_expr(...)` selects VX only when `HWCAP_S390_VX` and table size `<= 256`.
- **Dependencies:** `ifunc-resolve.h`, `iconv/loop.c`, `iconv/skeleton.c`, translation tables (`to_ucs4`, `to_ucs1`, `from_ucs4`), glibc loop/error macros.
- **Integration role:** Supplies high-throughput conversion loops used by iconv modules on s390; preserves generic behavior with runtime CPU selection.
- **Risks:** Very complex inline asm control flow (`exrl`, vector compares, partial-store paths) is fragile; correctness depends on tight coupling with loop macros and table generation assumptions.
- **Study notes:** Read alongside `iconv/loop.c` and generated 8-bit tables; trace error paths for “hole” mappings and zero-handling in both directions.

## FILE: `sources/base-system/glibc/sysdeps/s390/multiarch/Makefile`
- **Purpose:** s390-specific build integration for iconvdata/iconv subdirs.
- **Important symbols/config:**
  - Overrides `generate-8bit-table` to run both common `gen-8bit.sh` and s390 `gen-8bit.sh`.
  - Adds `gconv_simple` to `sysdep_routines` when `subdir=iconv`.
- **Dependencies:** top-level glibc make macros (`make-target-directory`, `move-if-change`), both gen scripts.
- **Integration role:** Ensures s390 gets extra `to_ucs1` data and builds s390-specific conversion object.
- **Risks:** Script ordering matters; malformed charmap parsing in either script can silently alter conversion tables.
- **Study notes:** Compare generated headers against non-s390 output to verify only expected additions.

## FILE: `sources/base-system/glibc/sysdeps/s390/multiarch/dl-symbol-redir-ifunc.h`
- **Purpose:** Redirects `memset`/`memcmp` symbol names during loader/static init contexts to chosen IFUNC defaults.
- **Important symbols/config:** `MEMSET_DEFAULT`, `MEMCMP_DEFAULT`, `asm("memset = ...")`, `asm("memcmp = ...")`.
- **Dependencies:** `ifunc-memset.h`, `ifunc-memcmp.h`.
- **Integration role:** Avoids dynamic resolver complexity in early runtime by binding to predetermined implementations.
- **Risks:** Typo-sensitive assembler aliasing; wrong default macro would redirect globally at this stage.
- **Study notes:** Validate inclusion scope to ensure redirection only where intended (loader/static paths).

## FILE: `sources/base-system/glibc/sysdeps/s390/multiarch/gconv_simple.c`
- **Purpose:** s390 multiarch implementation of “simple” iconv transforms (ASCII/UCS2/UCS4 endian variants), with vectorized z13 loops plus C fallback.
- **Important symbols/config:**
  - Dispatch helpers: `ICONV_C_NAME`, `ICONV_VX_NAME`, `ICONV_VX_IFUNC`, `ICONV_VX_SINGLE`.
  - Build-time fast default: `HAVE_S390_MIN_Z13_ZARCH_ASM_SUPPORT` can bypass runtime ifunc.
  - Numerous `BODY` macros define vector/C behavior for each transform pair.
- **Dependencies:** `iconv/gconv_simple.c`, `iconv/loop.c`, `iconv/skeleton.c`, `ifunc-resolve.h`, gconv error/status macros.
- **Integration role:** Core conversion engine for common internal/external encodings on s390, selected per CPU features.
- **Risks:** Large macro+asm surface area; subtle edge handling (surrogates, >0x7f, >0x7fffffff, zero handling, ignore-errors paths) can regress easily; comments note known compiler warning sensitivity.
- **Study notes:** Analyze one transform pair at a time (e.g., internal↔ascii), then compare with fallback C logic to confirm semantic parity.

## FILE: `sources/base-system/glibc/sysdeps/s390/multiarch/gen-8bit.sh`
- **Purpose:** Generates `to_ucs1[256]` mapping table for one-byte UCS targets from charmap-like input.
- **Important symbols/config:** `sed` filter/extract, `sort -u`, emits C initializer with indexed assignments.
- **Dependencies:** POSIX shell, `sed`, `sort`; input format containing `<U00..>` and `.x..`.
- **Integration role:** Extends generated tables used by vectorized 8-bit conversion (`tr` instruction path).
- **Risks:** Input-format assumptions are strict; malformed/unexpected charmap lines are dropped silently.
- **Study notes:** Test with representative charmaps and diff output for duplicate/conflicting mappings.

## FILE: `sources/base-system/glibc/sysdeps/s390/multiarch/ifunc-impl-list.c`
- **Purpose:** Enumerates available IFUNC implementations for many libc routines on s390 based on CPU features.
- **Important symbols/config:**
  - Entry point: `__libc_ifunc_impl_list`.
  - Uses `IFUNC_IMPL` / `IFUNC_IMPL_ADD` with `dl_hwcap` and `stfle_bits`.
  - Covers memory, string, and wide-char families with z900/z10/z196/z13/arch13 variants.
- **Dependencies:** `cpu-features.h`, many `ifunc-*.h` headers, `ifunc-impl-list.h`.
- **Integration role:** Supplies resolver-visible implementation lists for diagnostics/introspection and selection infrastructure.
- **Risks:** As shown, function ends with `return 0;` despite building entries via `i`; verify whether this is intentional in full source context or a partial/snipped artifact.
- **Study notes:** Cross-check macro definitions of `IFUNC_IMPL` to understand how `i` is decremented/returned semantics are expected.

## FILE: `sources/base-system/glibc/sysdeps/s390/multiarch/ifunc-resolve.h`
- **Purpose:** Shared s390 macro layer to define IFUNC resolvers using glibc CPU feature state.
- **Important symbols/config:**
  - `s390_libc_ifunc_expr_init` loads `features` and overrides `hwcap` from `dl_s390_cpu_features`.
  - `s390_libc_ifunc_expr_stfle_init` exposes `stfle_filtered`.
  - `s390_libc_ifunc_expr(...)` wraps `__ifunc(...)`.
- **Dependencies:** `cpu-features.h`, `ldsodefs.h`, `sys/auxv.h`, `unistd.h`.
- **Integration role:** Standardizes resolver boilerplate across s390 multiarch files.
- **Risks:** Central macro changes affect many resolvers; incorrect hwcap source would mis-dispatch globally.
- **Study notes:** Track all call sites using this macro to map architecture capability policy.

## FILE: `sources/base-system/glibc/sysdeps/s390/multiarch/utf16-utf32-z9.c`
- **Purpose:** Multiarch wrapper for UTF-16↔UTF-32 conversion loops on s390.
- **Important symbols/config:**
  - Includes base implementation `sysdeps/s390/utf16-utf32-z9.c`.
  - Renames exported loops to `__from_utf16_loop` / `__to_utf16_loop`.
  - IFUNC selection prefers `*_VX_CU` (with `HWCAP_S390_VXE`) then `*_VX` (`HWCAP_S390_VX`) then default.
- **Dependencies:** base z9 converter, `ifunc-resolve.h`, `iconv/skeleton.c`.
- **Integration role:** Connects core converter logic to runtime CPU dispatch and symbol naming used by iconv.
- **Risks:** Capability-order mistakes could choose suboptimal/unsupported loop.
- **Study notes:** Compare selection policy with utf8 wrappers to understand CU/VX precedence differences.

## FILE: `sources/base-system/glibc/sysdeps/s390/multiarch/utf8-utf16-z9.c`
- **Purpose:** Multiarch wrapper for UTF-8↔UTF-16 conversion on s390.
- **Important symbols/config:**
  - Includes `sysdeps/s390/utf8-utf16-z9.c`.
  - IFUNC for FROM: prefer `FROM_LOOP_VX`, else `FROM_LOOP_CU` if `HWCAP_S390_ETF3EH`, else default.
  - IFUNC for TO: prefer `TO_LOOP_VX_CU` (`VXE`), else `TO_LOOP_VX`, else default.
- **Dependencies:** base converter, `ifunc-resolve.h`, `iconv/skeleton.c`.
- **Integration role:** Runtime tuning of UTF-8/UTF-16 conversions without duplicating algorithm source.
- **Risks:** Divergent FROM/TO capability ladders require careful maintenance.
- **Study notes:** Confirm semantics of `HAVE_FROM_CU` vs `HAVE_TO_VX_CU` in base file.

## FILE: `sources/base-system/glibc/sysdeps/s390/multiarch/utf8-utf32-z9.c`
- **Purpose:** Multiarch wrapper for UTF-8↔UTF-32 conversion on s390.
- **Important symbols/config:** Same dispatch pattern as UTF8-UTF16 wrapper: FROM prefers VX then CU then default; TO prefers VX_CU then VX then default.
- **Dependencies:** `sysdeps/s390/utf8-utf32-z9.c`, `ifunc-resolve.h`, `iconv/skeleton.c`.
- **Integration role:** Exposes CPU-optimized UTF-8/UTF-32 loops under stable symbol names.
- **Risks:** Shared policy with sibling wrappers means macro/capability changes can ripple across multiple converters.
- **Study notes:** Useful as a template for understanding how glibc layers “algorithm source” + “multiarch resolver glue.”

