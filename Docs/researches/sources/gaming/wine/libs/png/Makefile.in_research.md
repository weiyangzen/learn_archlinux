# Research: sources/gaming/wine/libs/png/Makefile.in

Source group: `group-020181-45094ec6b53b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/png/AUTHORS`
- **Purpose:** Canonical contributor/rights-holder list for libpng, including individuals and organizations; used for copyright attribution.
- **Important symbols/config:** No code symbols. Contains named org contributors (Apple, Arm, Google, Loongson, Samsung, SpacemiT) and notes that some `projects/`, `scripts/`, `tests/`, `ci/`, `contrib/` content has different copyright/license owners.
- **Dependencies:** Tied to license/compliance process, not build/runtime.
- **Integration role:** Legal metadata for downstream redistribution (Wine vendored libpng copy).
- **Risks:** Treating this file as exhaustive license scope is unsafe; it explicitly says some directories/files use other licenses.
- **Study notes:** Cross-check with `LICENSE` and any `ci/`/`contrib/` sub-licenses before redistribution.

## FILE: `sources/gaming/wine/libs/png/LICENSE`
- **Purpose:** Full libpng license text, including current **PNG Reference Library License v2** and historical v1 terms.
- **Important symbols/config:** Current copyright range includes 1995–2026 and modern maintainers; core conditions are attribution preservation, marking altered versions, and no warranty.
- **Dependencies:** Governs all linked source use; references exceptions for some generated/config/contrib files under other OSS licenses.
- **Integration role:** Primary legal basis for shipping/modifying this vendored libpng in Wine.
- **Risks:** Compliance drift if redistributors remove/alter notices or fail to track non-libpng-license files.
- **Study notes:** For audits, separate “main libpng code” vs “other-license files” mentioned in text.

## FILE: `sources/gaming/wine/libs/png/Makefile.in`
- **Purpose:** Build manifest for the local static libpng target in this tree.
- **Important symbols/config:**
  - `STATICLIB = libpng.a`
  - `EXTRAINCL = $(ZLIB_PE_CFLAGS)` (zlib include/flags dependency)
  - `EXTRADEFS = -DPNG_ARM_NEON_OPT=0` (explicitly disables ARM NEON optimization path)
  - `SOURCES` lists core libpng compilation units (`png.c`, `pngread.c`, `pngwrite.c`, transform/util/error/mem/io files).
- **Dependencies:** Requires zlib flags and all listed source files.
- **Integration role:** Defines how Wine builds its bundled libpng archive.
- **Risks:** For ARM targets, forced `PNG_ARM_NEON_OPT=0` may trade speed for compatibility/consistency; missing zlib flags will break compile/link.
- **Study notes:** Use this file as the authoritative source list when mapping symbol ownership across modules.

## FILE: `sources/gaming/wine/libs/png/png.c`
- **Purpose:** Central “general-purpose” libpng implementation unit: structure creation/destruction, CRC/zlib glue, version checks, chunk-policy helpers, color/gamma math, ICC validation, and simplified API cleanup.
- **Important symbols/config:**
  - **Version guard:** `typedef png_libpng_version_1_6_56 ...` enforces header/source version match at compile time.
  - **Chunk definition sanity checks:** macro-based compile-time checks on `PNG_KNOWN_CHUNKS`.
  - **Core public APIs:** `png_set_sig_bytes`, `png_sig_cmp`, `png_create_info_struct`, `png_destroy_info_struct`, `png_get_io_ptr`, `png_init_io`, version/copyright getters, `png_access_version_number`.
  - **Allocation/zlib glue:** `png_zalloc`, `png_zfree`, `png_reset_crc`, `png_calculate_crc`, `png_zstream_error`.
  - **Struct lifecycle:** `png_create_png_struct` performs limits init, custom allocator wiring, error handler setup, version compatibility check.
  - **Chunk handling:** `png_handle_as_unknown`, `png_chunk_unknown_handling`.
  - **Validation:** `png_check_IHDR` enforces dimensions/depth/color/interlace/compression/filter constraints and user limits.
  - **Color/ICC/gamma blocks (feature-gated):**
    - fixed-point color conversions `png_xy_from_XYZ`, `png_XYZ_from_xy`
    - ICC profile checks `png_icc_check_length/header/tag_table`
    - gamma arithmetic/table builders `png_muldiv`, `png_reciprocal`, `png_build_gamma_table`, `png_destroy_gamma_table`
    - sRGB lookup tables (`png_sRGB_table`, `png_sRGB_base`, `png_sRGB_delta`)
  - **Feature gating:** heavy use of `#ifdef PNG_*_SUPPORTED` for read/write/stdio/colorspace/floating-point/etc.
- **Dependencies:** `pngpriv.h` internal definitions; zlib (`crc32`, `inflateReset`, zstream types/codes); C runtime (`memcmp`, `memset`, optional stdio/math).
- **Integration role:** Shared foundational logic consumed by read/write paths (`pngread.c`, `pngwrite.c`, transform/util modules); governs safety checks and numeric behavior across the library.
- **Risks:**
  - Macro/ifdef complexity can hide dead paths or config-specific regressions.
  - Numeric edge handling is delicate (fixed-point overflow/rounding paths, gamma table construction).
  - Memory ownership is stateful (`free_me` masks, partial frees, error longjmp interactions).
  - ICC/profile checks mix warnings vs hard errors; policy differences can affect interoperability/security posture.
- **Study notes:**
  - Map code by feature blocks first (`READ`, `WRITE`, `COLORSPACE`, `READ_iCCP`, `READ_GAMMA`) before line-by-line study.
  - Track `png_ptr` fields mutated here (`flags`, `options`, `crc`, `sig_bytes`, gamma tables, chunk lists) since many downstream behaviors depend on them.
  - For debugging build-specific issues, start from compile flags/macros in `pngpriv.h` + `Makefile.in` and resolve which branches in `png.c` are active.

