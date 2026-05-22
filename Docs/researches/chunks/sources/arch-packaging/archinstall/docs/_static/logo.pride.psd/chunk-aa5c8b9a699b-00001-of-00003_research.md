# Chunk Research: `sources/arch-packaging/archinstall/docs/_static/logo.pride.psd` (chunk-aa5c8b9a699b-00001-of-00003)

## Scope
- Source file: `sources/arch-packaging/archinstall/docs/_static/logo.pride.psd`
- Byte range analyzed: `0-262144`
- This report only covers structures/data visible in this range.

## High-Level Identification
- File signature: `8BPS` (Adobe Photoshop PSD)
- PSD version: `1`
- Channels (header): `4`
- Canvas: `630 x 630`
- Bit depth: `8`
- Color mode: `3` (RGB)

## Visible PSD Section Layout Within This Chunk
- File header: bytes `0-25`
- Color mode data length field: bytes `26-29` -> length `0`
- Image resources section:
  - Length field at bytes `30-33` -> `28652`
  - Section payload bytes `34-28685`
- Layer and mask info section:
  - Length field at bytes `28686-28689` -> `581144`
  - Section start in file at `28690`
  - Section end in full file expected at `609834` (outside this chunk)

## Visible APIs / Data Schemas / Config-like Structures

### 1) PSD Header Contract (Binary API)
- Magic: `8BPS`
- Big-endian fixed-width integers for dimensions and mode.
- This chunk confirms a standard PSD v1 layout and enables deterministic parsing of subsequent sections.

### 2) Image Resources (`8BIM`) table (fully present in this chunk)
- Resource entry wire format observed:
  - Signature `8BIM`
  - Resource ID (`uint16`)
  - Pascal name (padded to even)
  - Data length (`uint32`)
  - Data blob (padded to even)
- All image resources in this section are fully parseable in this chunk (`32` entries total).

Observed resource IDs and sizes:
- `1028` size `47`
- `1061` size `16`
- `1060` size `15564` (XMP metadata packet)
- `1082` size `229` (print settings-related descriptor data)
- `1083` size `557` (print output options descriptor data)
- `1005` size `16`
- `1062` size `14`
- `1006` size `13`
- `1045` size `30`
- `1077` size `17`
- `1053` size `4`
- `1037` size `4`
- `1049` size `4`
- `1011` size `9`
- `10000` size `10`
- `1013` size `72`
- `1016` size `112`
- `1024` size `2`
- `1026` size `22`
- `1072` size `11`
- `1069` size `6`
- `1032` size `16`
- `1054` size `4`
- `1050` size `841` (slice-related descriptor content)
- `1064` size `12`
- `1039` size `3144` (ICC profile blob; includes `sRGB IEC61966-2.1` strings)
- `1044` size `4`
- `1036` size `6681` (thumbnail/resource binary)
- `1057` size `87`
- `1058` size `306` (EXIF-like payload; contains `Adobe Photoshop 22.4 (Windows)` and timestamp)
- `2000` name `Frame` size `234`
- `3000` name `OriginDataIRB` size `154`

### 3) XMP Metadata (inside resource ID `1060`)
Visible XML/XMP fields include:
- `xmp:CreatorTool`: `Adobe Photoshop CC (Windows)`
- `xmp:CreateDate`: `2020-06-17T18:28:58+02:00`
- `xmp:ModifyDate`: `2021-06-01T22:22:27+02:00`
- `xmp:MetadataDate`: `2021-06-01T22:22:27+02:00`
- `photoshop:ColorMode`: `3`
- `photoshop:ICCProfile`: `sRGB IEC61966-2.1`
- `photoshop:TextLayers` entries indicating layer text content:
  - `Arch Linux`
  - `installer`
- `xmpMM` lineage fields with document/instance IDs and history events (`created`, `saved`).

### 4) Layer Records (metadata portion visible and parseable)
Layer info subsection:
- At `28690+`:
  - `layer_info_len = 569228`
  - `layer_count_raw = -11` (absolute layer count = `11`; negative indicates special alpha semantics in PSD)

Per-layer records parsed (names from Pascal names; additional keys from tagged blocks):
1. `Background` (id `lyid=1`), rect `(0,0)-(630,630)`, 3 channels, blend `norm`
2. `colorPallette` (`lyid=4`), rect `(0,0)-(545,618)`, 4 channels
3. `Layer 4` (`lyid=9`), rect `(51,51)-(580,580)`, 4 channels
4. `Layer 2` (`lyid=5`), rect `(66,99)-(565,533)`, 4 channels
5. `Layer 7` (`lyid=25`), rect `(-35,-79)-(662,678)`, 5 channels
6. `Layer 8` (`lyid=26`), rect `(0,0)-(0,0)`, 4 channels
7. `Layer 5` (`lyid=15`), rect `(272,122)-(343,509)`, 4 channels
8. `Arch Linux` (`lyid=7`), rect `(282,121)-(338,510)`, 4 channels, has `TySh`
9. `installer` (`lyid=20`), rect `(413,200)-(457,433)`, 4 channels, has `TySh`, `lfx2`, `lrFX`
10. `Layer 6` (`lyid=21`), rect `(78,130)-(445,497)`, 4 channels, has `lfx2`, `lrFX`
11. `Frame` (`lyid=3`), rect `(52,85)-(580,546)`, 4 channels

Frequently observed per-layer additional info keys:
- `luni` (Unicode layer name)
- `lnsr`
- `lyid` (layer ID)
- `clbl`
- `infx`
- `knko`
- `lspf`
- `lclr`
- `shmd`
- `fxrp`
- plus layer-specific keys: `TySh`, `lfx2`, `lrFX`, `lmgm`, `lyvr`

## Control Flow / Parsing Flow (as observed)
1. Parse fixed PSD header.
2. Skip color mode section (length is zero here).
3. Parse image resources length and iterate `8BIM` resource records until exact section end (`28686`).
4. Enter layer/mask section using declared length (`581144`), then:
   - Parse nested `layer_info_len`.
   - Parse signed `layer_count` and all 11 layer records + metadata blocks.
   - Compute start of layer channel pixel data at offset `62634`.
5. Begin consuming channel image data streams per record/channel using declared per-channel lengths.
6. Parsing becomes chunk-incomplete during channel data (stream extends beyond byte `262144`).

## Dependencies
- Format dependency: Adobe PSD binary specification semantics (`8BPS`, `8BIM`, layer/tagged block keys).
- Embedded color dependency: ICC profile payload indicates sRGB (`sRGB IEC61966-2.1`).
- Producer/toolchain dependency inferred from metadata:
  - Adobe Photoshop CC / Adobe Photoshop 22.4 (Windows).

## Risks / Notable Findings
- Binary format risk: any parser assuming all layer/mask data is present in this chunk will fail; this section spans far beyond the current range.
- Trust/metadata risk: XMP/EXIF strings (tool versions, timestamps, IDs) are embedded and may leak provenance details if redistributed.
- Layer complexity risk: text layers (`TySh`) and effect descriptors (`lfx2`/`lrFX`) increase compatibility requirements for non-Adobe renderers.
- Naming inconsistency: visible layer name `colorPallette` appears misspelled; this may matter for automation that matches by exact layer name.

## Unresolved Cross-Chunk References
These structures start in this chunk but continue outside it and must be resolved by later chunks:
- Layer/mask section continuation:
  - Section declared end: `609834` (outside chunk end `262144`).
- Layer channel image data:
  - Starts at `62634`.
  - Estimated channel data end (from record lengths): `597922`.
  - First truncated channel in this chunk:
    - Layer `Layer 7`, channel `cid=0`, stream at `261230`, length `27402`, only `914` bytes visible in this chunk.
  - Next channel begins at `288632` (fully outside this chunk).
- Post-layer-info structures not visible yet:
  - Global layer mask info block and document-level tagged blocks (located after `layer_info_end=597922`) are not reachable in this chunk.
- Final flattened image data section (after full layer/mask section) is not visible in this chunk.

## Chunk-Local Conclusion
- This chunk contains complete PSD header + complete image resources table + complete layer record metadata.
- Pixel/channel payloads and trailing PSD sections are only partially present and require subsequent chunk reports for full-file reconstruction.
