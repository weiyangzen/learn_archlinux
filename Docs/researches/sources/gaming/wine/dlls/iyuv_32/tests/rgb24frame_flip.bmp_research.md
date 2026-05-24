# Research: sources/gaming/wine/dlls/iyuv_32/tests/rgb24frame_flip.bmp

Source group: `group-018931-6fabb1f3f79c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/iyuv_32/tests/Makefile.in`
- **Purpose:** Defines the Wine test module build for `iyuv_32` codec tests.
- **Important symbols/configuration:**
  - `TESTDLL = iyuv_32.dll` binds tests to that DLL test target.
  - `IMPORTS = msvfw32` pulls Video-for-Windows APIs from `msvfw32`.
  - `SOURCES = iyuv_32.c resource.rc` includes test logic and embedded binary fixtures.
- **Dependencies:** Wine test build system + `msvfw32`.
- **Integration role:** Entry point for compiling/linking this test set into Wine’s test harness.
- **Risks:** If `resource.rc`/fixtures are missing or stale, runtime comparisons in tests fail.
- **Study notes:** Small but critical wiring file; confirms tests are resource-driven, not generated at runtime.

### `sources/gaming/wine/dlls/iyuv_32/tests/i420frame.bmp`
- **Purpose:** Golden reference payload for I420/IYUV compression validation.
- **Important symbols/configuration:**
  - BMP signature (`BM`) indicates a BMP container.
  - In test logic, this file is treated as **BMP preview + appended raw I420 bytes**.
- **Dependencies:** Loaded via `FindResourceW(..., RT_RCDATA)` from `resource.rc`.
- **Integration role:** `test_compress()` compares encoder output bytes against appended data from this fixture.
- **Risks:**
  - Binary fixture is opaque and hard to audit manually.
  - Any generation mismatch (tool/version/platform differences) can cause strict byte diff failures.
- **Study notes:** `iyuv_32.c` reads appended expected I420 at `header->length`, not BMP pixel offset.

### `sources/gaming/wine/dlls/iyuv_32/tests/iyuv_32.c`
- **Purpose:** End-to-end conformance tests for Wine’s IYUV/I420 codec behavior (format negotiation, decompress, compress).
- **Important symbols/configuration:**
  - `FOURCC_I420`, `FOURCC_IYUV` identify tested handlers.
  - `struct bmp_header` (packed, 2-byte alignment) used for manual BMP write/read.
  - Core helpers: `write_bitmap_to_file`, `open_temp_file`, `convert_yuv_and_write_bitmap`.
  - Pixel conversion: `convert_yuv_to_bgr32`, `convert_i420_to_bgr32`.
  - Test groups: `test_formats`, `test_decompress`, `test_compress`.
  - `START_TEST(iyuv_32)` runs same suite for both handlers.
- **Dependencies:**
  - Win32: file I/O/resource APIs (`CreateFileW`, `WriteFile`, `FindResourceW`, etc.).
  - VFW codec APIs (`ICLocate`, `ICOpen`, `ICDecompress*`, `ICCompress*`).
  - Wine test framework macros (`ok`, `todo_wine`, `trace`, `winetest_push_context`).
- **Integration role:** Verifies codec interoperability and byte-exact output against embedded fixtures, guarding Wine regression in codec paths.
- **Risks:**
  - `convert_yuv_and_write_bitmap()` loops use `y < width` and `x < height`; harmless for 96x96 but wrong for non-square inputs.
  - Strict byte-diff checks are sensitive to implementation differences.
  - Temporary file writes are debug-oriented and may add environment coupling.
  - One compression query assertion is `todo_wine`, indicating known behavior gap.
- **Study notes:**
  - Decompress path validates RGB24 output against `rgb24frame_flip.bmp`.
  - Compress path validates produced I420 against appended bytes in `i420frame.bmp`.
  - `ICDecompressEx*` explicitly expected unsupported (`ICERR_UNSUPPORTED`), documenting scope.

### `sources/gaming/wine/dlls/iyuv_32/tests/resource.rc`
- **Purpose:** Embeds binary test fixtures as `RCDATA`.
- **Important symbols/configuration:**
  - `rgb24frame_flip.bmp RCDATA rgb24frame_flip.bmp`
  - `i420frame.bmp RCDATA i420frame.bmp`
  - Comments document fixture provenance:
    - RGB frame generated via `ffmpeg` filter pipeline.
    - I420 frame generated from Windows compression test output.
- **Dependencies:** Resource compiler + fixture files present at build time.
- **Integration role:** Makes deterministic binary test vectors available to `iyuv_32.c` without filesystem dependency.
- **Risks:** Fixture provenance depends on external tooling/platform behavior; regeneration may change bytes.
- **Study notes:** `@makedep` lines indicate explicit build dependency tracking for resource updates.

### `sources/gaming/wine/dlls/iyuv_32/tests/rgb24frame_flip.bmp`
- **Purpose:** Golden RGB24 reference frame for decompression verification.
- **Important symbols/configuration:**
  - BMP header appears to describe a `96x96`, 24-bit image (consistent with `test_decompress()` expectations).
- **Dependencies:** Embedded via `resource.rc`, read as `RCDATA`.
- **Integration role:** `test_decompress()` compares codec output buffer against this fixture byte-for-byte (normalized as percent diff).
- **Risks:** Binary-only fixture reduces readability; any accidental edit breaks deterministic comparisons.
- **Study notes:** Filename and RC comments indicate it is vertically transformed (`transpose`) source content used to validate orientation/format handling.

