# Chunk Research: `sources/arch-packaging/packages/systemd/splash-arch.bmp` (chunk-ea9ff73702df-00002-of-00002)

## Scope
- File: `sources/arch-packaging/packages/systemd/splash-arch.bmp`
- Byte range analyzed: `262144..378226` (116,082 bytes)
- Method: strict local byte-slice inspection only for this range, with minimal BMP structural context derived from same file for localization.

## Visible APIs / Config / Data

### APIs
- No executable or callable API surface is present in this chunk.
- This chunk is binary raster payload from a BMP image asset.

### Configuration-like structures
- No textual configuration blocks, key/value maps, or scriptable directives are present in this slice.
- The chunk contains no visible ASCII metadata fields that resemble user-editable configuration.
- Short printable runs (for example `MMMzMMM`, `MMMyNNN`) appear as incidental byte patterns inside pixel data, not semantic strings.

### Data structures observed in-slice
- This slice is inside BMP pixel-array bytes (not header tables).
- BMP-level structural facts used for placement:
  - Signature: `BM`
  - File size: `378226` bytes (declared and actual match)
  - Pixel offset: `138`
  - DIB size: `124` (BITMAPV5HEADER class)
  - Dimensions: `566 x 167`
  - Bit depth: `32`
  - Compression mode: `3` (`BI_BITFIELDS`)
  - Image payload size: `378088` bytes
- Chunk localization relative to pixel payload:
  - Pixel-relative start: `262006`
  - Pixel-relative end: `378088` (exact end of pixel array)
  - Covered rows (stride `2264`): rows `115..166` (52 rows, trailing segment of image)
- Byte distribution indicates mostly fully transparent/black padding with sparse non-zero color content:
  - `zero_count=109961` of `116082` bytes (`94.73%` zeros)
  - `unique_bytes=158`
  - Entropy: `0.46449` bits/byte (very low, highly sparse)
- Non-zero structure is bursty rather than uniform:
  - `101` non-zero runs, `6121` non-zero bytes total
  - Run lengths: min `1`, max `171`, avg `60.6`
  - First non-zero byte in chunk at relative offset `878`; last at `114153`, followed by zero tail.

## Control Flow (Data Flow) Inferred
- No executable control flow exists in this asset chunk.
- Consumer-side decode/render flow implied by this slice:
  1. BMP loader reads header fields and determines 32-bit bitfield pixel format.
  2. Loader maps file offsets into row stride (`2264` bytes per row).
  3. This chunk contributes the final 52 image rows (with sparse visible data and large zero regions).
  4. Rendering/compositing logic interprets non-zero channel bytes; zeros dominate end-of-image area.
- The chunk terminates exactly at file end, so this is the terminal payload segment for the image.

## Dependencies
- Runtime dependency is any BMP decoder supporting:
  - `BI_BITFIELDS` compression mode (`compression=3`)
  - 32-bit pixel interpretation with channel masks (defined in header region outside this chunk)
  - Bottom-up row ordering semantics if positive height (`167`)
- This chunk depends on upstream header bytes (outside range) for exact channel-mask semantics and alpha interpretation.

## Risks
- Decoding risk: incorrect handling of `BI_BITFIELDS` or channel masks in consumers can produce color/alpha shifts even though bytes are valid.
- Rendering risk: sparse non-zero runs near tail rows may be misread as corruption by naive validators expecting higher entropy image data.
- Asset integrity risk: because this is the terminal pixel segment, truncation or off-by-one reads at EOF would directly affect visible lower/upper edge content (depending on row orientation).

## Unresolved Cross-Chunk References
- Since this is `00002-of-00002`, there is no later chunk. Remaining unresolved items depend on chunk `00001-of-00002`:
  - Exact bitfield channel masks and color-space metadata definitions from header region.
  - Confirmation of row orientation usage by consuming code path (BMP positive height implies bottom-up, but final visual mapping requires consumer behavior).
  - Any package-level references that explain intended usage context of this splash image.

## Concrete Evidence Snapshot
- Range: `[262144, 378226)`
- Slice length: `116082`
- First 64 bytes: all `00`
- Last 64 bytes: all `00`
- Top byte frequencies:
  - `0x00`: `109961`
  - `0xFF`: `1300`
  - `0x17`: `1203`
  - `0xD1`: `1200`
  - `0x93`: `1189`
- Row sample (within covered range):
  - Row `115` segment bytes in chunk: `618`, non-zero `0`
  - Row `116` segment: `2264`, non-zero `259`
  - Row `117` segment: `2264`, non-zero `260`
  - Row `164` segment: `2264`, non-zero `12`
  - Row `165` segment: `2264`, non-zero `8`
  - Row `166` segment: `2264`, non-zero `4`

## Preliminary Conclusion for This Chunk
- This chunk is the final raster-payload segment of `splash-arch.bmp`, dominated by zeros with structured islands of non-zero pixel-channel bytes.
- No APIs or textual configuration are present in-range.
- Full semantic interpretation (exact channel meaning and intended visual composition details) requires header/mask data from chunk `00001-of-00002`.
