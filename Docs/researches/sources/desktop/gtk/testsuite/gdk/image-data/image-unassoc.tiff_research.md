# Research: sources/desktop/gtk/testsuite/gdk/image-data/image-unassoc.tiff

Source group: `group-010742-3349eb62ba30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gdk/image-data/image-cmyk.jpeg`
- Purpose: CMYK JPEG fixture for loader/conversion tests (especially CMYK/YCCK-to-display RGB handling).
- Important symbols/configuration: JPEG `APP14 Adobe` segment, `ICC_PROFILE`, Exif/XMP blocks, SOF with 4 components (`C`,`M`,`Y`,`K`), and 32×32 geometry.
- Dependencies: JPEG decoder path (typically libjpeg/libjpeg-turbo behavior), color conversion logic, ICC interpretation.
- Integration role: Negative/edge-case input for GDK image decoding versus normal RGB JPEG fixtures.
- Risks: CMYK handling differs across decoders; ICC/Adobe marker precedence can shift colors; metadata-heavy binary is hard to diff-review.
- Study notes: Compare decoded pixels against `image.jpeg`/`image-gray.jpeg` and verify CMYK conversion consistency across platforms.

### `sources/desktop/gtk/testsuite/gdk/image-data/image-float.tiff`
- Purpose: Floating-point TIFF fixture to exercise non-8-bit decode and float sample handling.
- Important symbols/configuration: Little-endian TIFF (`II*`), 32×32, `SamplesPerPixel=4`, `BitsPerSample` appears 32-bit/channel, `SampleFormat` indicates float, `ExtraSamples=1` (associated/premultiplied alpha), plus XMP/ICC.
- Dependencies: TIFF reader with float support, alpha semantics (premultiplied), endianness-safe parsing.
- Integration role: Coverage for high-precision pixel paths and compositing correctness in tests.
- Risks: Silent quantization to 8-bit; mishandled premultiplied alpha; reader differences for float TIFF tags.
- Study notes: Validate channel type/alpha mode in decoded buffers, not just visual output.

### `sources/desktop/gtk/testsuite/gdk/image-data/image-gray.jpeg`
- Purpose: Grayscale JPEG fixture for 1-channel JPEG decode behavior.
- Important symbols/configuration: Exif/XMP/ICC metadata, SOF with single component, 32×32.
- Dependencies: JPEG grayscale decode path and any gray-to-RGB expansion logic in GDK.
- Integration role: Baseline grayscale case paired with RGB/CMYK JPEG fixtures.
- Risks: Incorrect channel expansion, unintended color-management transforms on gray data.
- Study notes: Check whether decoded output stays luminance-correct when converted to internal RGBA textures.

### `sources/desktop/gtk/testsuite/gdk/image-data/image-gray.png`
- Purpose: Grayscale PNG fixture with alpha, likely to test higher-depth grayscale+alpha decode.
- Important symbols/configuration: PNG `IHDR` 32×32, bit depth `16`, color type `4` (gray+alpha), plus iCCP/XMP/Exif-profile chunks.
- Dependencies: PNG/zlib path, 16-bit sample handling, gray+alpha expansion/compositing.
- Integration role: Exercises non-RGB PNG input and bit-depth conversion pipeline.
- Risks: 16→8 bit truncation differences, gamma/profile-driven mismatch in pixel-exact assertions.
- Study notes: Verify exact conversion rules (rounding, scaling) used by test expectations.

### `sources/desktop/gtk/testsuite/gdk/image-data/image-palette.png`
- Purpose: Indexed-color PNG fixture for palette expansion code paths.
- Important symbols/configuration: `IHDR` 32×32, bit depth `8`, color type `3` (indexed), large `PLTE` table, plus iCCP/XMP metadata.
- Dependencies: PNG palette decode, index→RGB mapping, optional transparency handling for indexed images.
- Integration role: Ensures indexed PNGs decode identically to truecolor equivalents in test outputs.
- Risks: Palette interpretation differences, transparency edge cases, metadata noise obscuring meaningful diffs.
- Study notes: Compare decoded RGB(A) against expected canonical rendering, not raw indexed bytes.

### `sources/desktop/gtk/testsuite/gdk/image-data/image-unassoc.tiff`
- Purpose: TIFF fixture for unassociated (straight) alpha semantics.
- Important symbols/configuration: Little-endian TIFF, 32×32, 4 samples/pixel, likely 8-bit channels, `ExtraSamples=2` (unassociated alpha), XMP/ICC present.
- Dependencies: TIFF `ExtraSamples` parsing and straight-alpha compositing path.
- Integration role: Complements `image-float.tiff` by testing alpha-association semantics explicitly.
- Risks: Premultiplied vs straight-alpha confusion can cause halos/fringing and test drift.
- Study notes: Confirm loader preserves straight alpha and only premultiplies where the pipeline explicitly requires it.

### `sources/desktop/gtk/testsuite/gdk/image-data/image.jpeg`
- Purpose: Standard RGB JPEG baseline fixture for common decode path.
- Important symbols/configuration: JFIF + Exif + XMP + ICC metadata, 32×32 image, 3-component JPEG coding.
- Dependencies: Core JPEG decode and color conversion to internal RGBA.
- Integration role: Control sample used to compare behavior against gray/CMYK JPEG variants.
- Risks: ICC/profile handling differences across platforms; metadata-only edits can mask content changes.
- Study notes: Use as “known-good” reference when validating JPEG regressions in other fixtures.

### `sources/desktop/gtk/testsuite/gdk/image-data/image.png`
- Purpose: Standard RGBA PNG baseline fixture.
- Important symbols/configuration: `IHDR` 32×32, bit depth `8`, color type `6` (RGBA), compressed `IDAT`, `IEND`.
- Dependencies: PNG/zlib decode, alpha channel handling.
- Integration role: Baseline PNG path paired with gray/palette PNG fixtures for format-matrix coverage.
- Risks: Subtle differences from ancillary chunk handling (color profile/gamma, if present) may affect strict pixel tests.
- Study notes: Treat this as the primary PNG control when isolating palette/gray PNG regressions.

