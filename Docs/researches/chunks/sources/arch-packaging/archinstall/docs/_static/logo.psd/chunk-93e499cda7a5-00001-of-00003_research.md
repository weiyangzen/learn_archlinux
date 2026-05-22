# Chunk Research: `sources/arch-packaging/archinstall/docs/_static/logo.psd` (chunk-93e499cda7a5-00001-of-00003)

## Scope
- File: `sources/arch-packaging/archinstall/docs/_static/logo.psd`
- Byte range analyzed: `0..262144` (262,144 bytes)
- Method: local byte-slice parsing only, constrained to this chunk

## Visible APIs / Config / Data

### APIs
- No callable software API surface exists in this chunk.
- Content is binary Adobe Photoshop (PSD) document structure and payload.

### PSD container/data structures visible in-range
- File signature/header is present and parseable:
  - Signature: `8BPS`
  - Version: `1`
  - Channels: `4`
  - Dimensions: `630 x 630`
  - Depth: `8` bits/channel
  - Color mode: `3` (RGB)
- Color mode data section length: `0`.

### Image Resources section (fully present in this chunk)
- Image resources section length: `27,556` bytes (`start=34`, `end=27,590`).
- Parsed `8BIM` resource IDs visible in this chunk:
  - `1005`, `1006`, `1011`, `1013`, `1016`, `1024`, `1026`, `1028`, `1032`, `1036`, `1037`, `1039`, `1044`, `1045`, `1049`, `1050`, `1053`, `1054`, `1057`, `1058`, `1060`, `1061`, `1062`, `1064`, `1069`, `1072`, `1077`, `1082`, `1083`, `2000`, `3000`, `10000`.
- High-value identifiable blocks:
  - Resource `1060` (XMP metadata), size `15,561`.
  - Resource `1039` (ICC profile), size `3,144`; profile signature indicates `sRGB`/`acsp`.
  - Resource `1064` (pixel aspect ratio), version `2`, aspect ratio `1.0`.
  - Resource `1058` contains EXIF-like TIFF header (`MM 00 2A ...`), size `302`.
  - Resource `2000` has name `Frame`.
  - Resource `3000` has name `OriginDataIRB`.

### Human-readable metadata visible in-range
- XMP shows tool and timestamps (all extracted from resource `1060`):
  - Creator tool: `Adobe Photoshop CC (Windows)`
  - Create date: `2020-06-17T18:28:58+02:00`
  - Modify date: `2020-06-28T18:32:39+02:00`
  - Metadata date: `2020-06-28T18:32:39+02:00`
  - Photoshop color mode metadata: `3`
  - ICC profile name string: `sRGB IEC61966-2.1`

### Layer and Mask section (begins in this chunk)
- Layer/mask section length field present at offset `27,590` with value `450,896`; this section extends far beyond this chunk.
- Layer info subsection length: `439,568`.
- Layer count field value: `-9` (absolute count `9`; negative indicates merged alpha semantics in PSD conventions).
- All 9 layer records and their extra-data blocks are parseable in this chunk; layer channel pixel payload begins after records.

Layer records parsed (names and notable addl keys):
1. `Background` (`0,0,630,630`), addl keys include `luni`, `lnsr`, `lyid`, `clbl`, `infx`, `knko`, `lspf`, `lclr`, `shmd`, `fxrp`.
2. `colorPallette` (`0,0,545,618`), similar addl key set.
3. `Layer 4` (`51,51,580,580`), similar addl key set.
4. `Layer 2` (`66,99,565,533`), similar addl key set.
5. `Layer 5` (`272,122,343,509`), similar addl key set.
6. `Arch Linux` (`282,121,338,510`), includes large `TySh` text engine block (`len=8852`) plus standard keys.
7. `installer` (`411,239,439,393`), includes large `TySh` block (`len=9096`) plus standard keys.
8. `Layer 6` (`78,130,445,497`), standard keys.
9. `Frame` (`52,85,580,546`), standard keys.

### In-chunk channel payload boundaries
- Channel image data stream starts at offset `48,940`.
- Compression marker for all channel entries visible at starts in this chunk is `1` (RLE).
- First channel payload that spills out of this chunk:
  - `layer5 ch1` range `259,678..262,460` (chunk ends at `262,144`).
- Fully contained channel payloads in this chunk:
  - Layer 0 (RGB, 3 channels)
  - Layer 1 (alpha + RGB, 4 channels)
  - Layer 2 (alpha + RGB, 4 channels)
  - Layer 3 (alpha + RGB, 4 channels)
  - Layer 4 (alpha + RGB, 4 channels)
  - Layer 5 alpha + channel 0

## Control Flow (Data Flow) Inferred
- No executable program control flow is present; this is data flow for PSD parsers.
- Parse order observable from this chunk:
  1. PSD header -> dimensional/color context.
  2. Color mode data section (empty).
  3. Image resources (`8BIM`) consumed using Pascal name + padded size framing.
  4. Layer/mask section length and layer-info length.
  5. Layer records decoded (rect, channel table, blend info, extra blocks).
  6. Channel payload stream interpreted via per-channel length descriptors and per-channel compression mode (`RLE`).
- This chunk contains both structural metadata and the beginning of compressed channel pixel data.

## Dependencies
- Depends on a PSD parser that supports:
  - PSD v1 header semantics.
  - `8BIM` resource decoding and known resource IDs (or safe unknown-ID skipping).
  - Layer extra-data key parsing (`TySh`, `luni`, `lyid`, `shmd`, etc.).
  - RLE channel payload decoding using row-length tables.
- External consumer dependencies (outside chunk itself): rendering pipeline/fonts for text layers (`TySh` blocks), ICC-aware color management, EXIF/XMP metadata readers.

## Risks
- Binary parsing fragility risk:
  - Off-by-one/padding mistakes in Pascal string/resource alignment or even-byte padding will desynchronize downstream parsing.
- Partial-data risk for this chunk:
  - Channel payload stream is truncated mid-channel in this range; attempting standalone decode from this chunk alone yields incomplete pixel reconstruction.
- Metadata trust risk:
  - XMP/EXIF timestamps and editor/tool strings are user-editable and should not be treated as authoritative provenance.
- Naming quality risk:
  - Layer name `colorPallette` appears misspelled; any tooling depending on exact names should avoid brittle string matching.

## Unresolved Cross-Chunk References
- Required from chunk `00002-of-00003`:
  - Continuation of layer channel payload beginning at `layer5 ch1`.
  - Remaining channel data for layers 5-8.
  - Whether/where the layer-info channel stream ends relative to the chunk boundary.
- Required from chunk `00003-of-00003`:
  - Remainder of layer/mask section after layer-info channel payload.
  - Global layer mask info completion and additional layer info trailers if present.
  - Final image data section header and composite image payload boundaries.

## Concrete Evidence Snapshot
- File size: `603,666` bytes.
- Chunk size analyzed: `262,144` bytes.
- Key offsets in this chunk:
  - Header: `0..25`
  - Color mode length field: `26..29`
  - Image resources section: `34..27,590`
  - Layer/mask length field: at `27,590`
  - Layer records region ends at `48,940`
  - Channel payload starts: `48,940`
  - First cross-chunk payload split: channel `layer5 ch1`, end `262,460` (> chunk end `262,144`)

## Preliminary Conclusion for This Chunk
- This first chunk is structurally rich: it fully contains PSD header + image resources + full layer record descriptors, and then transitions into RLE-compressed per-layer channel payload.
- Accurate full-file interpretation remains cross-chunk dependent from the first payload split onward.
