### `sources/desktop/kscreen/hdrcalibrator/graz.avif` (chunk 1/6)

**Purpose**
- Binary AVIF image asset (not source code), likely a reference/test image used by KScreen HDR calibrator flow (inferred from path).
- This chunk contains container metadata plus the beginning of compressed image payload.

**Important symbols / configuration seen in chunk**
- ISO BMFF/AVIF boxes present: `ftyp`, `meta`, `hdlr`, `pitm`, `iloc`, `iinf`/`infe`, `iref`, `iprp` (`ipco`/`ipma`), `mdat`.
- Brand/handler hints: `avif`, `mif1`, `miaf`, handler `pict`, and `libavif` string.
- Item entries include:
  - `av01` coded image item (`Color`)
  - `Exif` item
- Image property boxes:
  - `ispe` indicates **3840x2160** dimensions.
  - `pixi` indicates 3 channels (bit-depth bytes present; appears high-bit-depth, likely 10-bit).
  - `av1C` AV1 codec config present.
  - `colr` with `nclx` color signaling present (numeric CICP fields visible).
- Embedded EXIF/TIFF block (`II*`) includes readable strings:
  - Software/version-like string: `25.04.1 25.04.1`
  - Datetime: `2025:05:20 16:14:33`
  - Offset strings: `+02:00`
  - EXIF version marker `0300`

**Dependencies**
- Runtime decode depends on AVIF/AV1-capable image stack (e.g., `libavif`, AV1 decoder, EXIF parser in whichever framework loads it).
- Color output depends on AVIF `nclx` interpretation by decoder/display pipeline.

**Integration role**
- Acts as a static media asset consumed by HDR calibrator UI/logic, not executable logic itself.
- EXIF sidecar-in-container suggests metadata-aware tooling may also read it.

**Risks / caveats**
- Binary artifact: hard to diff/review; corruption can go unnoticed without decode checks.
- Metadata leakage: embedded timestamp/timezone/software tag may expose build/workflow details.
- Color consistency risk: if `nclx` fields are not strongly specified, render may vary across decoders.
- Chunk is partial (1/6), so full payload integrity and full metadata cannot be confirmed from this slice alone.

**Study notes**
- Validate with tooling before conclusions on exact color/bit-depth:
  - `avifdec --info graz.avif` or `avifdump`
  - `exiftool graz.avif`
  - `ffprobe -show_streams -show_frames graz.avif`
- For repo hygiene, treat this file as immutable test/asset input and prefer checksum-based validation in CI if regressions matter.
