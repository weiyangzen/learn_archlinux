# Chunk Research: `sources/arch-packaging/packages/systemd/splash-arch.bmp` (chunk `00001-of-00002`)

## Scope
- Source path: `sources/arch-packaging/packages/systemd/splash-arch.bmp`
- Byte range analyzed: `0-262144`
- Chunk length: `262,144` bytes
- Full file size (from filesystem and BMP header): `378,226` bytes
- This report covers only this chunk.

## File Type and High-Level Role
- The chunk begins with `BM` and parses as a valid BMP image file header plus DIB header.
- This is binary image asset data (not executable code). It is likely used as a splash/background image in packaging context (path under `packages/systemd`).

## Visible Data Structures / “APIs” in This Chunk
Although there is no source-code API here, BMP header fields form a structured binary interface expected by consumers.

### BMP File Header (14 bytes)
- Signature: `BM`
- File size from header: `378226` (matches actual file size)
- Reserved1/Reserved2: `0` / `0`
- Pixel array offset: `138`

### DIB Header: `BITMAPV5HEADER` (124 bytes)
- DIB header size: `124`
- Width: `566` px
- Height: `167` px (positive => bottom-up row storage)
- Planes: `1`
- Bits per pixel: `32`
- Compression: `3` (`BI_BITFIELDS`)
- Image size: `378088` bytes
- Resolution: `3543 x 3543` pixels/meter
- Colors used / important: `0` / `0`

### Channel Bit Masks (present in this chunk)
- Red mask: `0xFF000000`
- Green mask: `0x00FF0000`
- Blue mask: `0x0000FF00`
- Alpha mask: `0x000000FF`

Interpretation:
- Bytes are laid out as BGRA in file order, with alpha in the low byte according to masks.
- Consumers that ignore masks and assume default 32-bit BMP ordering may misinterpret channels.

### Color Space / V5 fields
- `cs_type`: `1934772034` (`LCS_sRGB`)
- CIEXYZ endpoints: all zeros
- Gamma (R/G/B): `0/0/0`
- Rendering intent: `2` (`LCS_GM_GRAPHICS`)
- ICC profile data offset/size: `0/0` (no embedded profile)
- V5 reserved: `0`

## Pixel Data Coverage in This Chunk
- Pixel data starts at byte offset `138`, so this chunk includes:
  - Complete headers
  - First `262006` bytes of pixel array (`262144 - 138`)
- Calculated row stride: `2264` bytes (`566 px * 4 bytes`)
- Full rows contained in this chunk: `115`
- Total rows in image: `167`
- Therefore this chunk contains bottom `115` stored rows; top `52` rows are outside this chunk.

Row mapping note (because BMP is bottom-up with positive height):
- Stored rows covered: index `0..114` in file order (visual bottom upward).
- Missing rows in next chunk: stored row index `115..166`.

## Observed Data Characteristics (Chunk-local)
- Channel ranges in available pixel bytes:
  - `B/G/R`: span `0..255`
  - `A`: span `0..128` (no `255` observed in this chunk)
- Tail of this chunk ends with many zero bytes, consistent with fully transparent/black pixels in included region.

## Control Flow (Data Consumer Perspective)
No executable control flow is present in the file itself. Typical loader flow implied by this chunk:
1. Validate `BM` signature.
2. Read file header and DIB (`BITMAPV5HEADER`).
3. Apply `BI_BITFIELDS` masks to decode channel values.
4. Read pixel array from offset `138`.
5. Interpret rows as bottom-up because height is positive.

## Dependencies
- Format dependency: any consumer must support BMP with `BITMAPV5HEADER` + `BI_BITFIELDS` + alpha mask.
- Color management dependency: optional interpretation of `LCS_sRGB` + rendering intent.
- No software-library dependencies are encoded in this chunk itself.

## Risks / Compatibility Notes
- `BI_BITFIELDS` mask order is explicit and nontrivial; naive decoders may swap channel interpretation.
- Alpha only reaches `128` in analyzed data; rendering may appear semi-transparent depending on compositor and blending path.
- Bottom-up row order can be mishandled by simplistic decoders expecting top-down layout.
- Partial-chunk analysis cannot validate visual integrity of top `52` rows.

## Unresolved Cross-Chunk References
Items requiring chunk `00002-of-00002` for completion:
- Remaining pixel data bytes: `262144..378225`.
- Final `52` rows of image content.
- Full-image alpha/color distribution confirmation.
- Any EOF padding/integrity checks beyond this chunk.

## Constraints Compliance
- Analysis restricted to specified byte range (`0-262144`) for source interpretation.
- Output written only to chunk report path under `Docs/researches/chunks/...`.
- No merged per-file report created.
