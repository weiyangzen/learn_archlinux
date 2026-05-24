# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/YCbCr_cmyk.png

Source group: `group-016959-bf646e748a7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `16bpp.bmp`
- **Purpose**: BMP decode benchmark fixture for `QImageReader` (`readImage`, scaling, clipping paths).
- **Important symbols/config**: Windows 3.x BMP, `320x240`, `16bpp`, uncompressed (`bits offset 54`, file size `153654`).
- **Dependencies**: Qt BMP handler via `QImageReader` with forced format `"bmp"`.
- **Integration role**: Explicitly listed in `tst_bench_qimagereader.cpp` image table.
- **Risks**: 16-bit BMP parsing is sensitive to bitfield/rgb555-vs-rgb565 handling and row alignment performance.
- **Study notes**: Useful to compare decode throughput and correctness against other BMP variants in the same set (`4bpp-rle.bmp`, `negativeheight.bmp`).

## `4bpp-rle.bmp`
- **Purpose**: Exercises compressed indexed-BMP decode path.
- **Important symbols/config**: Windows 3.x BMP, `640x480`, `4bpp`, compression type `2` (RLE4), `16` important colors, image payload `23544`.
- **Dependencies**: Qt BMP handler RLE4 implementation.
- **Integration role**: Explicitly benchmarked in `tst_bench_qimagereader.cpp`.
- **Risks**: RLE state-machine bugs (run/escape handling, end-of-line/end-of-bitmap markers) can cause correctness or perf regressions.
- **Study notes**: Key fixture for nontrivial BMP control-flow cost versus raw BMP decode.

## `REUSE.toml`
- **Purpose**: License metadata for reuse compliance.
- **Important symbols/config**: `version = 1`; annotation applies to `black.xpm`; SPDX: copyright TU Braunschweig, license `GPL-3.0-only`.
- **Dependencies**: REUSE/SPDX tooling in repo workflows.
- **Integration role**: Compliance metadata, not runtime benchmark input.
- **Risks**: Scope is narrow (`black.xpm` only); other assets may rely on separate provenance paths.
- **Study notes**: Confirms historical third-party origin for `black.xpm`.

## `YCbCr_cmyk.jpg`
- **Purpose**: JPEG fixture targeting CMYK/Adobe-style decode path.
- **Important symbols/config**: Baseline JPEG, `75x50`, `4 components`; contains Photoshop/Adobe markers in payload.
- **Dependencies**: Qt JPEG support (`QTEST_HAVE_JPEG`, `QT_FEATURE_jpeg`).
- **Integration role**: Explicitly listed in JPEG benchmark set.
- **Risks**: CMYK and transform interpretation are common incompatibility points across decoders.
- **Study notes**: Pair with `YCbCr_rgb.jpg` to isolate color-space conversion overhead/behavior.

## `YCbCr_cmyk.png`
- **Purpose**: PNG counterpart fixture likely used for visual/reference comparison with CMYK JPEG case.
- **Important symbols/config**: PNG `75x50`, `8-bit RGB`, non-interlaced.
- **Dependencies**: Qt PNG handler.
- **Integration role**: Present in corpus but **not referenced** by `tst_bench_qimagereader.cpp` image list.
- **Risks**: Potential stale/orphan benchmark asset if no active consumer.
- **Study notes**: Good candidate for cross-format equivalence checks in non-benchmark tests.

## `YCbCr_rgb.jpg`
- **Purpose**: JPEG fixture for standard 3-component YCbCr/RGB path.
- **Important symbols/config**: Baseline JFIF JPEG, `75x50`, `3 components`, includes LEAD comment segment.
- **Dependencies**: Qt JPEG support (`QTEST_HAVE_JPEG`).
- **Integration role**: Explicitly benchmarked.
- **Risks**: Less edge-casey than CMYK but still sensitive to IDCT/color-conversion perf regressions.
- **Study notes**: Acts as baseline JPEG datapoint against CMYK variant.

## `away.png`
- **Purpose**: Small RGBA PNG asset (likely icon-style fixture).
- **Important symbols/config**: PNG `16x16`, `8-bit RGBA`, non-interlaced.
- **Dependencies**: Qt PNG handler.
- **Integration role**: In this benchmark directory but **not listed** in current benchmark image table.
- **Risks**: Unused fixture drift; tiny images can hide scaling/clip edge behavior if not exercised.
- **Study notes**: Useful for low-resolution/alpha decode microbench if added later.

## `bat1.gif`
- **Purpose**: GIF fixture (animated/legacy palette-style test corpus member).
- **Important symbols/config**: GIF89a, `32x32`.
- **Dependencies**: Qt GIF feature/plugin (`QTEST_HAVE_GIF`, `QT_FEATURE_gif`).
- **Integration role**: Not directly used in `tst_bench_qimagereader.cpp` (that file uses `earth.gif`/`trolltech.gif` instead).
- **Risks**: Dormant fixture may miss regressions unless covered elsewhere.
- **Study notes**: Can be used to probe GIF palette/LZW behavior if benchmark matrix expands.

## `bat2.gif`
- **Purpose**: Second GIF variant, likely paired with `bat1.gif` for regression diversity.
- **Important symbols/config**: GIF89a, `32x32`.
- **Dependencies**: Qt GIF feature/plugin.
- **Integration role**: Present but not used by this benchmark’s image list.
- **Risks**: Same as `bat1.gif`; potential orphan for this specific benchmark target.
- **Study notes**: Pairwise diff with `bat1.gif` can expose decoder sensitivity to palette/code-stream variation.

## `beavis.jpg`
- **Purpose**: Large JPEG fixture for throughput-heavy decode benchmarking.
- **Important symbols/config**: Baseline JFIF JPEG, `350x350`, `1 component` (grayscale).
- **Dependencies**: Qt JPEG support (`QTEST_HAVE_JPEG`).
- **Integration role**: Explicitly benchmarked.
- **Risks**: Grayscale path differs from 3/4-component JPEGs; can mask or expose separate SIMD/conversion behavior.
- **Study notes**: Valuable contrast versus small 75x50 JPEGs for size-scaling effects.

## `black.png`
- **Purpose**: RGBA PNG fixture; likely baseline solid/simple-content image.
- **Important symbols/config**: PNG `48x48`, `8-bit RGBA`.
- **Dependencies**: Qt PNG handler.
- **Integration role**: In directory but not referenced by this benchmark source.
- **Risks**: If intended as a canonical reference image, non-use in benchmark reduces coverage of simple-alpha PNG path.
- **Study notes**: Has naming/licensing linkage with `black.xpm` (see `REUSE.toml` annotation target).

## `black.xpm`
- **Purpose**: Textual XPM image (DDD logo) fixture; human-readable parser path coverage.
- **Important symbols/config**: Static C-array XPM (`48x48`, `8 colors`, `1 char/pixel`) with explicit color table and pixel map.
- **Dependencies**: Qt XPM reader path (`QImageReader` format `"xpm"` when used).
- **Integration role**: Present in folder; **not in current benchmark list** (benchmark uses `marble.xpm`).
- **Risks**: Parser regressions in symbolic color/legacy XPM handling may go unbenchmarked here.
- **Study notes**: Carries explicit historical metadata and is the file referenced in `REUSE.toml` SPDX annotation.

