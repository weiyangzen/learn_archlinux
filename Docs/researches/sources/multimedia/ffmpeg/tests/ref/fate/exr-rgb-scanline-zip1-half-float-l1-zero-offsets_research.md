# Research: sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-zip1-half-float-l1-zero-offsets

Source group: `group-023648-f0bfcac815dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/exif-image-embedded`
- **Purpose:** Golden `ffprobe -show_frames` style reference for an image-with-embedded-EXIF case inside a container that also has audio.
- **Important symbols/config:** First frame is video stream `1` (`263x263`, `yuvj420p`, `TAG:ExifIFD/UserComment=AppleMark`, EXIF side-data size `55`), followed by AAC-like audio frames on stream `0`.
- **Dependencies/integration role:** Validates demux/decode + EXIF extraction + side-data reporting + mixed-stream ordering in FATE.
- **Risks/study notes:** Many `N/A` timestamps on the still-image frame make this sensitive to probe/reporting behavior; audio packet timing sequence is also part of the contract.

### `sources/multimedia/ffmpeg/tests/ref/fate/exif-image-jpg`
- **Purpose:** Reference output for JPEG EXIF parsing and tag surface area.
- **Important symbols/config:** Single video frame (`400x225`, `yuvj422p`) with extensive TIFF/Exif/MakerNote tags and EXIF side-data size `3379`; includes display matrix side-data.
- **Dependencies/integration role:** Exercises JPEG decoder + EXIF/TIFF IFD parser + metadata serialization formatting.
- **Risks/study notes:** MakerNote blobs are vendor-specific/noisy; small parser normalization changes can break this reference.

### `sources/multimedia/ffmpeg/tests/ref/fate/exif-image-tiff`
- **Purpose:** Reference for TIFF decode + EXIF metadata exposure.
- **Important symbols/config:** Single `rgb24` frame (`200x112`), TIFF tags (`StripOffsets`, `RowsPerStrip`, `Software=ImageMagick...`), EXIF side-data size `391`.
- **Dependencies/integration role:** Covers TIFF reader, tag extraction, and side-data emission.
- **Risks/study notes:** TIFF integer/rational formatting and tag naming consistency are brittle points.

### `sources/multimedia/ffmpeg/tests/ref/fate/exif-image-webp`
- **Purpose:** WebP equivalent of the EXIF metadata reference (large Canon EXIF payload).
- **Important symbols/config:** Single frame (`400x225`, `yuv420p`, TV range), same rich EXIF/MakerNote set as JPEG case, EXIF side-data size `3379`.
- **Dependencies/integration role:** Validates WebP container decode path + EXIF chunk parsing + metadata reporting parity.
- **Risks/study notes:** Cross-format parity (JPG vs WebP) is implicitly asserted; differences can indicate parser drift.

---

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-b44a-half-negative-4x4`
- **Purpose:** EXR decode checksum for tiny RGB test with B44A/half and negative-value coverage.
- **Important symbols/config:** `4x4`, rawvideo, payload `192`, checksum `0x2b0438a0`.
- **Dependencies/integration role:** Targets EXR B44A + half-float conversion edge behavior.
- **Risks/study notes:** Tiny images are sensitive to rounding and sign handling regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-b44-half-float-12x8-l1`
- **Purpose:** Scanline EXR B44 half-float L1 decode reference.
- **Important symbols/config:** `12x8`, size `1152`, hash `0xa25c30dd`.
- **Dependencies/integration role:** EXR scanline+B44 decoder path.
- **Risks/study notes:** Compare with L2 variant to catch layer/channel packing differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-b44-half-float-12x8-l2`
- **Purpose:** Same scenario as L1 but second layer/layout.
- **Important symbols/config:** `12x8`, size `1536`, hash `0xb8d48218`.
- **Dependencies/integration role:** Confirms alternate channel/sample layout handling.
- **Risks/study notes:** Size/hash delta from L1 is expected and important.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-b44-uint32`
- **Purpose:** B44 scanline decode with `uint32` channels.
- **Important symbols/config:** `12x8`, size `576`, hash `0x6b950ce3`.
- **Dependencies/integration role:** Exercises integer path vs float/half path.
- **Risks/study notes:** Bit-depth conversion logic is the likely failure point.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-float-b44`
- **Purpose:** Scanline B44 with float data type reference.
- **Important symbols/config:** `12x8`, size `1152`, hash `0x18e0f4d9`.
- **Dependencies/integration role:** Validates float decode path under B44 compression.
- **Risks/study notes:** Float rounding/stability differences can alter checksum.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-float-piz-48x32`
- **Purpose:** PIZ-compressed float scanline EXR reference.
- **Important symbols/config:** `48x32`, size `18432`, hash `0x479e42a8`.
- **Dependencies/integration role:** Tests PIZ decompressor + float reconstruction.
- **Risks/study notes:** PIZ implementation changes are checksum-sensitive.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-float-zip-dw-large`
- **Purpose:** ZIP scanline float EXR with larger data window.
- **Important symbols/config:** `50x50`, size `30000`, hash `0x947ce379`.
- **Dependencies/integration role:** ZIP decompression + data-window mapping.
- **Risks/study notes:** Data-window offsets and stride math are key risk areas.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-half-b44-12x8`
- **Purpose:** Half-float B44 scanline baseline.
- **Important symbols/config:** `12x8`, `1152`, hash `0xdb43ec2d`.
- **Dependencies/integration role:** Half decode precision under B44 compression.
- **Risks/study notes:** Should be compared against float/uint32 sibling refs.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-half-b44-13x9`
- **Purpose:** Non-even dimensions edge case for B44 half scanline.
- **Important symbols/config:** `13x9`, `1404`, hash `0x108f51a5`.
- **Dependencies/integration role:** Block-edge handling in B44 decode.
- **Risks/study notes:** Odd dimensions often expose block padding bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-half-piz-bw`
- **Purpose:** PIZ half-float scanline, monochrome-like content.
- **Important symbols/config:** `34x27`, `11016`, hash `0xa40e4a99`.
- **Dependencies/integration role:** PIZ path + half conversion.
- **Risks/study notes:** Lower-entropy data can reveal predictor/decoder corner cases.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-half-piz-color`
- **Purpose:** Color counterpart to PIZ half scanline case.
- **Important symbols/config:** `34x40`, `16320`, hash `0xcb1cce31`.
- **Dependencies/integration role:** Confirms color-channel handling under same codec path.
- **Risks/study notes:** Useful paired-study with `...piz-bw`.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-half-piz-dw-large`
- **Purpose:** PIZ half with large data window.
- **Important symbols/config:** `50x50`, `30000`, hash `0xef01f54f`.
- **Dependencies/integration role:** Data-window mapping + PIZ decode.
- **Risks/study notes:** Same checksum appears in related ZIP/PIZ refs; parity is intentional.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-half-piz-dw-t01`
- **Purpose:** Large practical-resolution data-window case.
- **Important symbols/config:** `400x300`, `1440000`, hash `0x28c78688`.
- **Dependencies/integration role:** Stress test for coordinate transforms and buffers.
- **Risks/study notes:** High pixel count increases chance of stride/overflow bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-half-piz-dw-t08`
- **Purpose:** Irregular large dimensions for DW mapping.
- **Important symbols/config:** `501x401`, `2410812`, hash `0x30fd8688`.
- **Dependencies/integration role:** Non-modulo-aligned geometry through PIZ path.
- **Risks/study notes:** Odd sizes are explicit edge-case coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-half-zip-dw-large`
- **Purpose:** ZIP variant of large DW half scanline case.
- **Important symbols/config:** `50x50`, `30000`, hash `0xef01f54f`.
- **Dependencies/integration role:** ZIP decompressor parity vs PIZ for same logical output.
- **Risks/study notes:** Matching checksum with PIZ case is a useful equivalence check.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-half-zip-dw-outside`
- **Purpose:** Data-window/out-of-bounds robustness test.
- **Important symbols/config:** `501x401`, `2410812`, hash `0x00000000`.
- **Dependencies/integration role:** Validates handling of invalid/outside window content.
- **Risks/study notes:** All-zero hash likely intentional sentinel; strong regression signal.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-none-negative-red`
- **Purpose:** Uncompressed scanline with negative red component behavior.
- **Important symbols/config:** `4x4`, `192`, hash `0xc87b5685`.
- **Dependencies/integration role:** Raw EXR path without compression confounders.
- **Risks/study notes:** Useful for verifying signed/float channel preservation.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-pxr24-float-12x8`
- **Purpose:** PXR24 float scanline decode reference.
- **Important symbols/config:** `12x8`, `1152`, hash `0x046e63d0`.
- **Dependencies/integration role:** PXR24 decompressor + float unpacking.
- **Risks/study notes:** PXR24 precision tradeoffs can alter rounding behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-pxr24-float-half-l1`
- **Purpose:** Mixed float/half layer L1 in PXR24.
- **Important symbols/config:** `12x8`, `1152`, hash `0xd9575c2d`.
- **Dependencies/integration role:** Channel-type mixing logic.
- **Risks/study notes:** Compare with L2 variant for layout correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-pxr24-float-half-l2`
- **Purpose:** Mixed float/half layer L2 reference.
- **Important symbols/config:** `12x8`, `1536`, hash `0xff5dd409`.
- **Dependencies/integration role:** Alternative layer packing path.
- **Risks/study notes:** Size increase from L1 indicates expanded channel set.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-pxr24-half-float-l1`
- **Purpose:** Half/float ordering variant, L1.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** Tests channel ordering sensitivity.
- **Risks/study notes:** Cross-check with raw/rle/zip l1 variants sharing this hash.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-pxr24-half-float-l2`
- **Purpose:** Half/float ordering variant, L2.
- **Important symbols/config:** `12x8`, `1536`, hash `0x03fb2399`.
- **Dependencies/integration role:** L2 channel map validation.
- **Risks/study notes:** Distinct from float-half L2; catches swapped interpretation bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-pxr24-half-uint32-13x9`
- **Purpose:** Mixed half+uint32 with odd dimensions and non-1:1 SAR.
- **Important symbols/config:** `13x9`, `sar=9/10`, `702`, hash `0x86132f10`.
- **Dependencies/integration role:** Numeric-type conversion + SAR metadata path.
- **Risks/study notes:** Rare SAR + mixed types make this high-value edge coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-pxr24-uint32`
- **Purpose:** PXR24 uint32 scanline baseline.
- **Important symbols/config:** `12x8`, `576`, hash `0x6b950ce3`.
- **Dependencies/integration role:** Integer PXR24 path.
- **Risks/study notes:** Matches `b44-uint32` hash/size, useful for cross-compression equivalence.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-raw-half-float-l1`
- **Purpose:** Raw (uncompressed) half/float L1 baseline.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** Baseline for comparing compressed decoders.
- **Risks/study notes:** Identical to some compressed refs by design.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-raw-half-float-l2`
- **Purpose:** Raw half/float L2 baseline.
- **Important symbols/config:** `12x8`, `1536`, hash `0xb8d48218`.
- **Dependencies/integration role:** L2 baseline parity check.
- **Risks/study notes:** Shared hash with multiple compressed L2 outputs.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-rle-half-float-l1`
- **Purpose:** RLE compressed half/float L1.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** RLE decompression fidelity.
- **Risks/study notes:** Should match raw/zip/zip1 L1 output.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-rle-half-float-l2`
- **Purpose:** RLE compressed half/float L2.
- **Important symbols/config:** `12x8`, `1536`, hash `0xb8d48218`.
- **Dependencies/integration role:** RLE L2 channel reconstruction.
- **Risks/study notes:** Compression should not alter decoded checksum.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-uint32-piz-dw-large`
- **Purpose:** Large DW PIZ test for uint32 channels.
- **Important symbols/config:** `50x50`, `15000`, hash `0xeeacd171`.
- **Dependencies/integration role:** PIZ + integer channel pipeline.
- **Risks/study notes:** Confirms byte-width assumptions for uint32.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-zip-half-0x0-0xFFFF`
- **Purpose:** Extreme coordinate range (0x0000..0xFFFF) ZIP half test.
- **Important symbols/config:** `256x256`, `786432`, hash `0xee1d1d63`.
- **Dependencies/integration role:** Window offset math and memory addressing.
- **Risks/study notes:** High-value overflow/bounds regression detector.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-zip-half-float-l1`
- **Purpose:** ZIP half/float L1 reference.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** ZIP decode equivalence to raw/rle.
- **Risks/study notes:** Useful triage anchor when only ZIP path fails.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-zip-half-float-l2`
- **Purpose:** ZIP half/float L2 reference.
- **Important symbols/config:** `12x8`, `1536`, hash `0xb8d48218`.
- **Dependencies/integration role:** ZIP L2 path.
- **Risks/study notes:** Shared hash aids compression-agnostic comparison.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-zip1-half-float-l1`
- **Purpose:** ZIP1 half/float L1 reference.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** ZIP1 decompressor path.
- **Risks/study notes:** Must align with ZIP/RAW/RLE L1 checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-zip1-half-float-l1-zero-offsets`
- **Purpose:** ZIP1 L1 with zero chunk offsets edge case.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** Chunk table robustness.
- **Risks/study notes:** Targets defensive parsing around offset tables.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-scanline-zip1-half-float-l2`
- **Purpose:** ZIP1 half/float L2 reference.
- **Important symbols/config:** `12x8`, `1536`, hash `0xb8d48218`.
- **Dependencies/integration role:** ZIP1 L2 decode path.
- **Risks/study notes:** Confirms layer 2 behavior under ZIP1.

---

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-float-raw-12x8`
- **Purpose:** Tiled EXR raw float decode baseline.
- **Important symbols/config:** `12x8`, `1152`, hash `0xea4ae7b7`.
- **Dependencies/integration role:** Tile traversal + raw float decode.
- **Risks/study notes:** Separates tile logic from compression logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-float-raw-150x130`
- **Purpose:** Larger tiled raw float case.
- **Important symbols/config:** `150x130`, `234000`, hash `0xeb8582d5`.
- **Dependencies/integration role:** Tile iteration at scale.
- **Risks/study notes:** Good for spotting tile boundary indexing issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-half-float-b44-12x8-l1`
- **Purpose:** Tiled B44 half-float L1.
- **Important symbols/config:** `12x8`, `1152`, hash `0xa25c30dd`.
- **Dependencies/integration role:** Tile+B44 path.
- **Risks/study notes:** Mirrors scanline counterpart for path parity.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-half-float-b44-12x8-l2`
- **Purpose:** Tiled B44 half-float L2.
- **Important symbols/config:** `12x8`, `1536`, hash `0xb8d48218`.
- **Dependencies/integration role:** Tile L2 channel mapping.
- **Risks/study notes:** Layer-specific tile parsing validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-half-piz-dw-large`
- **Purpose:** Tiled PIZ half with large DW.
- **Important symbols/config:** `50x50`, `30000`, hash `0xef01f54f`.
- **Dependencies/integration role:** Combined tile/window/PIZ path.
- **Risks/study notes:** High combinatorial edge-case density.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-half-raw-12x8`
- **Purpose:** Tiled raw half baseline.
- **Important symbols/config:** `12x8`, `1152`, hash `0x8d572027`.
- **Dependencies/integration role:** Tile logic with no compression.
- **Risks/study notes:** Baseline when compressed tile paths diverge.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-half-zip`
- **Purpose:** Tiled ZIP half with large odd dimensions.
- **Important symbols/config:** `501x401`, `2410812`, hash `0x30fd8688`.
- **Dependencies/integration role:** Tile + ZIP + odd-size DW mapping.
- **Risks/study notes:** Important for window/stride correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-half-zip-dw-outside`
- **Purpose:** Tiled ZIP half with outside-window edge case.
- **Important symbols/config:** `501x401`, `2410812`, hash `0x00000000`.
- **Dependencies/integration role:** Robustness against invalid window coverage.
- **Risks/study notes:** Zero hash likely expected sentinel output.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-pxr24-float-half-l1`
- **Purpose:** Tiled PXR24 mixed float/half L1.
- **Important symbols/config:** `12x8`, `1152`, hash `0xd9575c2d`.
- **Dependencies/integration role:** Tile + PXR24 + mixed types.
- **Risks/study notes:** Cross-check with scanline equivalent.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-pxr24-float-half-l2`
- **Purpose:** Tiled PXR24 mixed float/half L2.
- **Important symbols/config:** `12x8`, `1536`, hash `0xff5dd409`.
- **Dependencies/integration role:** Tile L2 mixed-type path.
- **Risks/study notes:** Layer mismatch bugs show here first.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-pxr24-half-float-l1`
- **Purpose:** Tiled PXR24 half/float order L1.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** Channel-order handling under tile mode.
- **Risks/study notes:** Should match other L1 half/float references.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-pxr24-half-float-l2`
- **Purpose:** Tiled PXR24 half/float order L2.
- **Important symbols/config:** `12x8`, `1536`, hash `0x03fb2399`.
- **Dependencies/integration role:** L2 variant of same ordering path.
- **Risks/study notes:** Distinguishes order-sensitive decoding.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-raw-half-float-l1`
- **Purpose:** Tiled raw half/float L1 baseline.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** Tile-only baseline for L1.
- **Risks/study notes:** Anchors compressed-vs-raw diff analysis.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-raw-half-float-l2`
- **Purpose:** Tiled raw half/float L2 baseline.
- **Important symbols/config:** `12x8`, `1536`, hash `0xb8d48218`.
- **Dependencies/integration role:** Tile-only baseline for L2.
- **Risks/study notes:** Paired with L1 for layer regression detection.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-rle-half-float-l1`
- **Purpose:** Tiled RLE half/float L1.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** Tile + RLE decompression path.
- **Risks/study notes:** Expected equivalence with raw/zip/zip1 L1.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-rle-half-float-l2`
- **Purpose:** Tiled RLE half/float L2.
- **Important symbols/config:** `12x8`, `1536`, hash `0xb8d48218`.
- **Dependencies/integration role:** RLE decode L2 in tile mode.
- **Risks/study notes:** Compression-invariant output contract.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-uint32-piz-dw-large`
- **Purpose:** Tiled PIZ uint32 with large DW.
- **Important symbols/config:** `50x50`, `15000`, hash `0xeeacd171`.
- **Dependencies/integration role:** Integer-channel + tile + PIZ combination.
- **Risks/study notes:** Validates 32-bit channel stride math.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-zip-half-float-l1`
- **Purpose:** Tiled ZIP half/float L1.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** ZIP tile path L1.
- **Risks/study notes:** Cross-path equivalence with raw/rle.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-zip-half-float-l2`
- **Purpose:** Tiled ZIP half/float L2.
- **Important symbols/config:** `12x8`, `1536`, hash `0xb8d48218`.
- **Dependencies/integration role:** ZIP tile path L2.
- **Risks/study notes:** Layer consistency check.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-zip1-half-float-l1`
- **Purpose:** Tiled ZIP1 half/float L1.
- **Important symbols/config:** `12x8`, `1152`, hash `0xf8891b1d`.
- **Dependencies/integration role:** ZIP1 tile decoder.
- **Risks/study notes:** Same output as other L1 compression modes.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgb-tile-zip1-half-float-l2`
- **Purpose:** Tiled ZIP1 half/float L2.
- **Important symbols/config:** `12x8`, `1536`, hash `0xb8d48218`.
- **Dependencies/integration role:** ZIP1 tile decoder L2.
- **Risks/study notes:** Compression mode should be transparent at output.

---

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgba-multiscanline-half-b44`
- **Purpose:** RGBA multiscanline EXR decode reference with B44 half.
- **Important symbols/config:** `935x251`, `3754960`, hash `0xb8d01312`.
- **Dependencies/integration role:** Multiscanline container mode + RGBA channel handling.
- **Risks/study notes:** Large, nontrivial geometry increases decoder-path coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgba-scanline-float-half-b44-12x8-l1`
- **Purpose:** RGBA scanline mixed float/half B44 L1.
- **Important symbols/config:** `12x8`, `sar=9/10`, `1536`, hash `0xd5802c0c`.
- **Dependencies/integration role:** RGBA + B44 + mixed types + SAR propagation.
- **Risks/study notes:** Non-1:1 SAR is intentional metadata check.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgba-scanline-float-half-b44-12x8-l2`
- **Purpose:** L2 counterpart of previous case.
- **Important symbols/config:** `12x8`, `sar=9/10`, `1536`, hash `0x08f93871`.
- **Dependencies/integration role:** Layer/channel variant verification.
- **Risks/study notes:** Same size but different checksum distinguishes layer semantics.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgba-scanline-float-half-b44-13x9-l1`
- **Purpose:** Odd-dimension RGBA B44 L1 case.
- **Important symbols/config:** `13x9`, `sar=9/10`, `1872`, hash `0xe9968f61`.
- **Dependencies/integration role:** Block edge handling with RGBA.
- **Risks/study notes:** Odd dimension + mixed type combination is high-risk area.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgba-scanline-float-half-b44-13x9-l2`
- **Purpose:** L2 variant of odd-dimension RGBA B44.
- **Important symbols/config:** `13x9`, `1872`, hash `0x0cc9b33e`.
- **Dependencies/integration role:** L2 decoding path.
- **Risks/study notes:** Distinct hash from L1 ensures channel mapping correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgba-scanline-float-half-b44a-12x8-l1`
- **Purpose:** B44A variant, RGBA mixed type L1.
- **Important symbols/config:** `12x8`, `1536`, hash `0x4dec255f`.
- **Dependencies/integration role:** B44A-specific decompression behavior.
- **Risks/study notes:** B44 vs B44A differences are subtle but intentional.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgba-scanline-float-half-b44a-12x8-l2`
- **Purpose:** B44A L2 companion.
- **Important symbols/config:** `12x8`, `1536`, hash `0x08f93871`.
- **Dependencies/integration role:** Layer decoding under B44A.
- **Risks/study notes:** Hash sharing with some B44 L2 cases indicates expected output parity.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgba-scanline-float-half-b44a-13x9-l1`
- **Purpose:** B44A odd-dimension L1 test.
- **Important symbols/config:** `13x9`, `1872`, hash `0x84b88e40`.
- **Dependencies/integration role:** B44A block edge behavior.
- **Risks/study notes:** Different from B44 L1 hash, catching codec-specific behavior changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgba-scanline-float-half-b44a-13x9-l2`
- **Purpose:** B44A odd-dimension L2.
- **Important symbols/config:** `13x9`, `1872`, hash `0x0cc9b33e`.
- **Dependencies/integration role:** L2 B44A layer path.
- **Risks/study notes:** Cross-compares with B44 L2 for equivalence.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-rgba-zip16-16x32-flag4`
- **Purpose:** ZIP16 RGBA edge-case with specific flag behavior.
- **Important symbols/config:** `16x32`, `8192`, hash `0x508ccf49`.
- **Dependencies/integration role:** ZIP16 decompression path and flag handling.
- **Risks/study notes:** Flag-dependent paths are easy to regress silently.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-slice-pxr24`
- **Purpose:** EXR slice decoding path using PXR24 compression.
- **Important symbols/config:** `800x800`, `7680000`, hash `0xd261d30c`.
- **Dependencies/integration role:** Slice/channel addressing + PXR24 decode.
- **Risks/study notes:** Large frame + slicing stresses memory/layout code.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-slice-raw`
- **Purpose:** Slice-mode raw baseline.
- **Important symbols/config:** `587x675`, `6339600`, hash `0xeffa4255`.
- **Dependencies/integration role:** Baseline for slice-mode compressed variants.
- **Risks/study notes:** Used to validate compression transparency.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-slice-rle`
- **Purpose:** Slice-mode RLE variant.
- **Important symbols/config:** Same geometry/output as raw, hash `0xeffa4255`.
- **Dependencies/integration role:** RLE path parity with raw.
- **Risks/study notes:** Any delta from raw hash implies decompression issue.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-slice-zip1`
- **Purpose:** Slice-mode ZIP1 variant.
- **Important symbols/config:** `587x675`, hash `0xeffa4255`.
- **Dependencies/integration role:** ZIP1 parity under slice mode.
- **Risks/study notes:** Compression-invariant expected output.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-slice-zip16`
- **Purpose:** Slice-mode ZIP16 variant.
- **Important symbols/config:** `587x675`, hash `0xeffa4255`.
- **Dependencies/integration role:** ZIP16 parity under slice mode.
- **Risks/study notes:** Confirms consistent slice reconstruction across ZIP modes.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-y-scanline-zip-half-12x8`
- **Purpose:** Single-channel Y EXR scanline ZIP half.
- **Important symbols/config:** `12x8`, `384`, hash `0xb9c5ba92`.
- **Dependencies/integration role:** Grayscale channel decode path.
- **Risks/study notes:** Channel count assumptions are tested here.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-y-tile-zip-half-12x8`
- **Purpose:** Tiled counterpart of Y scanline ZIP half case.
- **Important symbols/config:** `12x8`, `384`, hash `0xb9c5ba92`.
- **Dependencies/integration role:** Tile vs scanline parity for single-channel data.
- **Risks/study notes:** Equal hash confirms container mode transparency.

### `sources/multimedia/ffmpeg/tests/ref/fate/exr-ya-scanline-zip-half-12x8`
- **Purpose:** Two-channel YA scanline ZIP half test.
- **Important symbols/config:** `12x8`, `1536`, hash `0xa33f5f69`.
- **Dependencies/integration role:** Multi-channel non-RGB decode path.
- **Risks/study notes:** Alpha channel handling is the key risk area.

---

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-attached_pics`
- **Purpose:** Verifies mux/demux of attached-picture video stream plus audio stream.
- **Important symbols/config:** Stream `0` video frame (`200x200`) appears once; stream `1` long PCM packet sequence with checksums.
- **Dependencies/integration role:** Exercises disposition/attached_pic behavior and mixed-stream packet ordering.
- **Risks/study notes:** Timestamp continuity and stream interleaving are sensitive.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-bsf-input`
- **Purpose:** Bitstream filter input-state transition reference (HEVC extradata changes).
- **Important symbols/config:** Alternating packet sizes/checksums with `S=1, New Extradata` toggling between 109/110-byte blobs.
- **Dependencies/integration role:** Validates BSF ability to emit packets and updated extradata events.
- **Risks/study notes:** Extradata update semantics are subtle and easy to regress.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-bsf-remove-e`
- **Purpose:** Reference for BSF option removing timestamp info (`-e` scenario).
- **Important symbols/config:** AVI output digest/size listed; many packet PTS are `INT64_MIN` sentinel.
- **Dependencies/integration role:** Confirms timestamp stripping behavior after BSF/remux.
- **Risks/study notes:** Sentinel timestamps must remain stable for this test.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-bsf-remove-k`
- **Purpose:** Reference for BSF behavior preserving key timing (`-k` scenario).
- **Important symbols/config:** Includes stable extradata declaration and normal monotonic PTS.
- **Dependencies/integration role:** Contrasts with remove-e/remove-r outcomes.
- **Risks/study notes:** Small header or extradata drift changes file md5/size quickly.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-bsf-remove-r`
- **Purpose:** Reference for remove-r mode; appears equivalent to remove-e in this fixture.
- **Important symbols/config:** Same md5/size/payload pattern as `remove-e`.
- **Dependencies/integration role:** Verifies option alias/equivalent behavior.
- **Risks/study notes:** If options diverge semantically in code, this test will expose it.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-error-rate-fail`
- **Purpose:** Empty expected output for an error-rate failure path.
- **Important symbols/config:** No payload lines.
- **Dependencies/integration role:** Asserts command should fail/produce no checksumable stream output.
- **Risks/study notes:** Harness-side pass/fail handling matters more than content.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-error-rate-pass`
- **Purpose:** Empty expected output for error-rate pass/control case.
- **Important symbols/config:** No payload lines.
- **Dependencies/integration role:** Companion to `...fail` in CLI behavior tests.
- **Risks/study notes:** Distinguish by exit status/test harness logic, not file content.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-filter-in-eof`
- **Purpose:** Validates filtergraph behavior at EOF (frame repetition/termination semantics).
- **Important symbols/config:** 50 rawvideo frames (`352x288`), repeating checksum pattern after frame 24.
- **Dependencies/integration role:** Tests input EOF handling and filter buffering.
- **Risks/study notes:** Off-by-one EOF behavior or flush policy changes will alter sequence.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-filter_colorkey`
- **Purpose:** Checks `colorkey` filter deterministic output.
- **Important symbols/config:** 10 frames at `720x576` with per-frame checksums.
- **Dependencies/integration role:** Validates pixel-level filter result and alpha/key processing.
- **Risks/study notes:** Colorspace or rounding changes produce checksum drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-filter_complex`
- **Purpose:** Basic `-filter_complex` graph routing output check.
- **Important symbols/config:** 5 identical frames (`320x240`) with same checksum.
- **Dependencies/integration role:** Confirms graph wiring rather than transformation complexity.
- **Risks/study notes:** Any unintended stateful filter behavior would break identical hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-filter_complex_audio`
- **Purpose:** Audio `-filter_complex` reference with skip-samples side-data.
- **Important symbols/config:** AC3 mono packets; final packet has `S=1, Skip Samples`.
- **Dependencies/integration role:** Exercises audio graph timing and encoder delay accounting.
- **Risks/study notes:** Skip-sample side-data formatting is a key stability point.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-fix_sub_duration`
- **Purpose:** Subtitle duration-fix behavior reference (SRT-like text timing splits).
- **Important symbols/config:** Fragmented cues with incrementally extended text and end times.
- **Dependencies/integration role:** Validates subtitle packetization and duration correction logic.
- **Risks/study notes:** Millisecond-level boundary changes are expected failure source.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-fix_sub_duration_heartbeat`
- **Purpose:** Variant of subtitle duration fix using heartbeat behavior.
- **Important symbols/config:** Adds intermediate cue split (`00:00:02,002 --> 00:00:03,103`) versus non-heartbeat version.
- **Dependencies/integration role:** Tests heartbeat-triggered subtitle flush cadence.
- **Risks/study notes:** Timing segmentation differences are intentional and fragile.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-heif-merge`
- **Purpose:** HEIF image merge output reference.
- **Important symbols/config:** Single rawvideo frame `2560x1440`, checksum `0x3bf5d001`.
- **Dependencies/integration role:** Validates HEIF item composition/merge pipeline.
- **Risks/study notes:** Geometry or mapping errors are immediately visible via checksum.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-heif-merge-filtergraph`
- **Purpose:** HEIF merge while routed through filtergraph.
- **Important symbols/config:** Single frame `1280x720`, checksum `0x0f97ebd5`.
- **Dependencies/integration role:** Confirms filtergraph integration with HEIF merge result.
- **Risks/study notes:** Scaling/filter insertion differences can alter output.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-heif-merge-mapped`
- **Purpose:** HEIF merge with explicit stream mapping.
- **Important symbols/config:** Same as base merge (`2560x1440`, `0x3bf5d001`).
- **Dependencies/integration role:** Verifies mapping logic doesn’t alter result.
- **Risks/study notes:** Regression indicates mapping side effects.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-input-r`
- **Purpose:** Tests `-r` input rate interpretation.
- **Important symbols/config:** `tb=1/27`, 7 frames `720x480`, `sar=8/9`.
- **Dependencies/integration role:** Timestamp generation from forced input framerate.
- **Risks/study notes:** PTS increments and count are primary assertions.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-lavfi`
- **Purpose:** Lavfi source pipeline baseline.
- **Important symbols/config:** 5 identical `320x240` frames, checksum constant.
- **Dependencies/integration role:** Ensures lavfi source/filter output determinism.
- **Risks/study notes:** Random seed/stateful generator changes would break reference.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-loopback-decoding`
- **Purpose:** Loopback encode/decode pipeline integrity check.
- **Important symbols/config:** Output file md5/size plus 50 frame checksums at `704x288`.
- **Dependencies/integration role:** End-to-end transcode/decode verification in NUT container.
- **Risks/study notes:** Catches cumulative timing/pixel drift across full loopback chain.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-setts-bsf`
- **Purpose:** Tests `setts` bitstream filter timestamp rewriting.
- **Important symbols/config:** APNG stream with `tb=1/100000`, uniform `duration=2000` steps.
- **Dependencies/integration role:** BSF timestamp rewrite and packet metadata propagation.
- **Risks/study notes:** Timebase arithmetic errors show quickly.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-spec-disposition`
- **Purpose:** Disposition/stream-specifier behavior in MPEG-TS context.
- **Important symbols/config:** AC3 stereo packets carry `MPEGTS Stream ID` side-data.
- **Dependencies/integration role:** Validates disposition selection and stream-id mapping.
- **Risks/study notes:** Side-data fields are easy to drop during refactors.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-streamloop-copy`
- **Purpose:** `-stream_loop` with stream copy timing/order reference.
- **Important symbols/config:** H264 packet-level MD5 table with repeated GOP sequence and DTS/PTS reordering.
- **Dependencies/integration role:** Ensures looping preserves bitstream and timestamp semantics.
- **Risks/study notes:** B-frame reordering and negative DTS handling are critical.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffmpeg-streamloop-transcode-av`
- **Purpose:** `-stream_loop` with A/V transcode output reference.
- **Important symbols/config:** Video `tb=125/2997` + audio `tb=1/48000`; interleaved packet timeline and many silent (`0x00000000`) audio hashes.
- **Dependencies/integration role:** Validates A/V sync and loop boundaries during transcode.
- **Risks/study notes:** Non-uniform audio PTS steps near loop edges are sensitive.

---

### `sources/multimedia/ffmpeg/tests/ref/fate/ffprobe_compact`
- **Purpose:** Canonical ffprobe `compact` writer output reference.
- **Important symbols/config:** `packet|...`, `frame|...`, `stream|...`, `format|...` lines with escaped/special-tag coverage.
- **Dependencies/integration role:** Validates compact formatter + field ordering + escaping.
- **Risks/study notes:** Tag escaping (`CSV/XML/JSON chars`, Unicode) is high-risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffprobe_csv`
- **Purpose:** Canonical ffprobe `csv` writer output reference.
- **Important symbols/config:** Comma-separated rows for packet/frame/stream/format with quoted special fields.
- **Dependencies/integration role:** Tests CSV serializer and quoting rules.
- **Risks/study notes:** Quote-escaping and delimiter handling are brittle.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffprobe_default`
- **Purpose:** Default ffprobe sectioned text output reference.
- **Important symbols/config:** `[PACKET]`, `[FRAME]`, `[STREAM]`, `[FORMAT]` blocks with tags/dispositions.
- **Dependencies/integration role:** Baseline for human-readable writer.
- **Risks/study notes:** Field ordering and presence are contractually important for FATE.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffprobe_flat`
- **Purpose:** ffprobe `flat` writer reference.
- **Important symbols/config:** Dotted keys (`packets_and_frames.packet.0...`) with quoted values.
- **Dependencies/integration role:** Validates flattening algorithm and key naming.
- **Risks/study notes:** Namespace/key-path stability is the key risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffprobe_ini`
- **Purpose:** ffprobe INI writer reference.
- **Important symbols/config:** INI sections with escaped `:` and `=` in values.
- **Dependencies/integration role:** Tests INI-specific escaping and section structure.
- **Risks/study notes:** Escaping regressions break parser interoperability.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffprobe_json`
- **Purpose:** ffprobe JSON writer reference.
- **Important symbols/config:** Structured `packets_and_frames`, `streams`, `format` with nested `tags` and `disposition`.
- **Dependencies/integration role:** Verifies JSON schema/field selection and serialization.
- **Risks/study notes:** Optional-field omission rules and numeric-vs-string typing can drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffprobe_xml`
- **Purpose:** ffprobe XML writer reference.
- **Important symbols/config:** `<ffprobe>` tree with attributes, nested `<tags>`, XML escaping.
- **Dependencies/integration role:** Validates XML formatting and entity escaping.
- **Risks/study notes:** Escaping of `&`, `<`, quotes is critical.

### `sources/multimedia/ffmpeg/tests/ref/fate/ffprobe_xsd`
- **Purpose:** ffprobe XML output with schema namespace/XSD location.
- **Important symbols/config:** Namespaced root `ffprobe:ffprobe` + `xsi:schemaLocation`.
- **Dependencies/integration role:** Confirms XSD-compliant output mode.
- **Risks/study notes:** Namespace prefixes/attributes must remain exact.

---

### `sources/multimedia/ffmpeg/tests/ref/fate/fic-avi`
- **Purpose:** Frame checksum reference for FIC AVI decode path.
- **Important symbols/config:** `1360x768`, `tb=1/60`, long sequence with repeated hashes over run-length stretches.
- **Dependencies/integration role:** Exercises FIC decoder and AVI demux with temporal consistency.
- **Risks/study notes:** Repetition pattern is meaningful; frame duplication/drop changes stand out.

### `sources/multimedia/ffmpeg/tests/ref/fate/fic-avi-skip_cursor`
- **Purpose:** FIC AVI decode with cursor-skipping behavior.
- **Important symbols/config:** Same geometry/timing as `fic-avi` but different checksum sequence.
- **Dependencies/integration role:** Validates optional cursor-plane suppression logic.
- **Risks/study notes:** Differential against `fic-avi` is the key assertion.

### `sources/multimedia/ffmpeg/tests/ref/fate/fifo`
- **Purpose:** Unit-style reference for FIFO data structure behavior.
- **Important symbols/config:** Ordered integer outputs across multiple push/pop scenarios.
- **Dependencies/integration role:** Verifies core FIFO operations and iteration integrity.
- **Risks/study notes:** Off-by-one and wraparound handling are primary concerns.

### `sources/multimedia/ffmpeg/tests/ref/fate/fifo-muxer-tst`
- **Purpose:** FIFO muxer behavior under normal/recovery/overflow modes.
- **Important symbols/config:** `flush count`, `pts seen`, and explicit `ok` status lines for scenarios.
- **Dependencies/integration role:** Tests muxer queueing/backpressure/recovery logic.
- **Risks/study notes:** PTS loss/reordering under overflow is the main risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/film-cvid`
- **Purpose:** Film container + Cinepak (`cvid`) decode reference.
- **Important symbols/config:** `320x224`, `tb=1/30`, duration steps of `2`, long per-frame checksum sequence.
- **Dependencies/integration role:** Validates demux + cvid decode correctness over long sample.
- **Risks/study notes:** Long-run stability catches drift that short fixtures miss.

### `sources/multimedia/ffmpeg/tests/ref/fate/film_grain_params`
- **Purpose:** Text reference for film-grain side-data API unit tests.
- **Important symbols/config:** Covers `alloc`, `create_side_data`, `select`; explicit pass/fail lines and chosen constraints (range/pri/trc/space, width/height, bit-depth, color).
- **Dependencies/integration role:** Exercises libavutil film-grain parameter selection logic independent of codec decode.
- **Risks/study notes:** Selection precedence rules are subtle; this file documents expected decision matrix.

---

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-2xbr`
- **Purpose:** `2xBR` upscaler filter output reference.
- **Important symbols/config:** Output `382x574`, two frame checksums.
- **Dependencies/integration role:** Validates scale algorithm implementation.
- **Risks/study notes:** Pixel-neighborhood math changes immediately alter hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-3xbr`
- **Purpose:** `3xBR` filter output reference.
- **Important symbols/config:** Output `573x861`, two frame checksums.
- **Dependencies/integration role:** Confirms 3x scaling kernel behavior.
- **Risks/study notes:** Dimension multiplication and edge handling are key checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-4xbr`
- **Purpose:** `4xBR` filter output reference.
- **Important symbols/config:** Output `764x1148`, two frame checksums.
- **Dependencies/integration role:** Largest BR scaling mode in this set.
- **Risks/study notes:** Higher scale magnifies small kernel regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-acrossfade`
- **Purpose:** Audio `acrossfade` filter reference across long timeline.
- **Important symbols/config:** Stereo PCM packets, includes large transition packet (`duration=88200`) and post-transition continuation.
- **Dependencies/integration role:** Validates crossfade envelope, overlap alignment, and packetization.
- **Risks/study notes:** Boundary samples and transition chunk sizes are fragile.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-adelay`
- **Purpose:** Audio `adelay` filter reference.
- **Important symbols/config:** Stereo PCM with repeated tail patterns and shortened final packets.
- **Dependencies/integration role:** Ensures channel delay insertion and timeline shift correctness.
- **Risks/study notes:** Delay alignment/off-by-one at end-of-stream is common failure mode.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-aecho`
- **Purpose:** Audio `aecho` filter reference.
- **Important symbols/config:** Stereo PCM checksums with repeated delayed-echo signature in later packets.
- **Dependencies/integration role:** Validates feedback/delay/mix behavior.
- **Risks/study notes:** Floating-point accumulation and clipping policy can change output hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-aemphasis-50fm`
- **Purpose:** Audio emphasis/de-emphasis filter mode `50fm` reference.
- **Important symbols/config:** Stereo PCM frame sequence with deterministic checksums.
- **Dependencies/integration role:** Verifies specific emphasis curve implementation.
- **Risks/study notes:** Coefficient precision and filter state init are sensitive.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-aemphasis-75kf`
- **Purpose:** Audio emphasis filter mode `75kf` reference.
- **Important symbols/config:** Same structure as `50fm` but different checksum profile.
- **Dependencies/integration role:** Confirms alternate emphasis curve path.
- **Risks/study notes:** Distinguishing between preset tables is the main check.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-afade-esin`
- **Purpose:** `afade` with `esin` curve reference.
- **Important symbols/config:** PCM packet sequence with fade-shaped checksum evolution.
- **Dependencies/integration role:** Validates curve implementation and fade window timing.
- **Risks/study notes:** Curve math/normalization changes break reference.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-afade-exp`
- **Purpose:** `afade` with exponential curve reference.
- **Important symbols/config:** Early packets are all-zero checksums, then ramped nonzero sequence.
- **Dependencies/integration role:** Confirms exponential fade-in/out behavior.
- **Risks/study notes:** Initial silence length and transition onset are key assertions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-afade-hsin`
- **Purpose:** `afade` with half-sine curve reference.
- **Important symbols/config:** Stereo PCM sequence with distinct checksum trajectory from `esin/exp`.
- **Dependencies/integration role:** Ensures half-sine curve path is correct.
- **Risks/study notes:** Small trigonometric/rounding changes are detectable here.

