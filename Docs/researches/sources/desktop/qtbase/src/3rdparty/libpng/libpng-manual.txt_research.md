# Research: sources/desktop/qtbase/src/3rdparty/libpng/libpng-manual.txt

Source group: `group-014004-76e2d328e6ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/qtbase/src/3rdparty/libpng/libpng-manual.txt`

**Purpose**
- Upstream `libpng` operator/developer manual bundled with Qt’s vendored `3rdparty/libpng`.
- Describes API usage, configuration, extension points, and migration notes across many libpng versions (up to 1.6.58, April 2026).
- Acts as normative guidance for consumers of this vendored library, not runtime logic itself.

**Important symbols / configuration surface**
- Core structs/API lifecycle: `png_struct`, `png_info`, `png_create_*`, `png_destroy_*`, `setjmp/longjmp` error flow.
- Read/write APIs: `png_read_info`, `png_read_image`, `png_read_end`, `png_write_info`, `png_write_image`, `png_write_end`.
- High-level one-shot APIs: `png_read_png`, `png_write_png`.
- Simplified API (1.6+): `png_image_*`, `PNG_FORMAT_*`, `PNG_IMAGE_*`.
- Transform and color handling APIs: `png_set_gamma`, `png_set_alpha_mode`, `png_set_background`, `png_set_expand_*`, `png_set_scale_16`, `png_set_rgb_to_gray`, `png_set_interlace_handling`.
- Security/resource controls: `png_set_user_limits`, `png_set_chunk_cache_max`, `png_set_chunk_malloc_max`.
- Unknown/custom chunks: `png_set_keep_unknown_chunks`, `png_set_read_user_chunk_fn`, `png_set_unknown_chunks`.
- Build/config macros: `PNG_feature_SUPPORTED`, `PNG_NO_feature`, `pnglibconf.h`, `PNG_USER_CONFIG`, `DFA_XTRA`, `PNG_NO_SETJMP`, `PNG_PREFIX`, `PNG_RELEASE_BUILD`.

**Dependencies**
- Hard dependency on zlib for IDAT compression/decompression (`#include <zlib.h>` needed by applications that use zlib-facing settings).
- Tied to generated/static `pnglibconf.h` feature matrix and `png.h` declarations.
- References helper sources (`example.c`, `pngtest.c`, `pngvalid.c`, `contrib/*`) as behavioral examples.

**Integration role in this repository**
- Documentation anchor for Qt’s bundled libpng behavior and compile-time options.
- Useful for auditing Qt-side usage of libpng APIs/macros and for validating compatibility when updating vendored libpng.
- Provides version-change history that helps explain behavioral differences seen across distro/toolchain builds.

**Risks / footguns highlighted by this manual**
- Error handling model is non-local (`longjmp`); misuse can leak resources or corrupt control flow.
- API behavior is feature-gated; calling APIs without checking `PNG_*_SUPPORTED` can break portability.
- Gamma/alpha/background sequencing is subtle; wrong call order can produce visibly incorrect rendering.
- Unknown-chunk behavior has version-sensitive defaults (notably future 1.7 callback/default interactions).
- Large-image/chunk handling is security-sensitive; defaults may reject inputs unless limits are adjusted intentionally.
- Pre/post `png_read_update_info()` state changes are strict; late transform setup is an error in newer libpng.
- Simplified API intentionally drops capability (no interlace writing, limited ancillary support), so misuse can cause data loss.

**Study notes**
- Treat this file as a “contract + migration log”; verify real compile-time behavior against local `pnglibconf.h` and `png.h`.
- For code-path validation, cross-read `example.c`, `pngtest.c`, and `pngvalid.c` in the same vendored tree.
- If debugging rendering mismatches, prioritize: gamma/alpha mode setup, transform ordering, and chunk limit settings.
- If planning upgrades, mine sections VIII–XII first (API removals/deprecations and changed defaults).

