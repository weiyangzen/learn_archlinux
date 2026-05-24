# Research: sources/arch-packaging/archinstall/docs/_static/logo.pride.psd

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/arch-packaging/archinstall/docs/_static/logo.pride.psd`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/arch-packaging/archinstall/docs/_static/logo.pride.psd/chunk-aa5c8b9a699b-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/arch-packaging/archinstall/docs/_static/logo.pride.psd/chunk-aa5c8b9a699b-00002-of-00003_research.md` |
| 3 | 524288-759002 | `Docs/researches/chunks/sources/arch-packaging/archinstall/docs/_static/logo.pride.psd/chunk-aa5c8b9a699b-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-aa5c8b9a699b-00001-of-00003`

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

### Chunk 2: `chunk-aa5c8b9a699b-00002-of-00003`

# Chunk Research: `sources/arch-packaging/archinstall/docs/_static/logo.pride.psd` (chunk-aa5c8b9a699b-00002-of-00003)

## Scope
- File: `sources/arch-packaging/archinstall/docs/_static/logo.pride.psd`
- Byte range analyzed: `262144..524288` (262,144 bytes)
- Method: local byte-slice inspection only (no out-of-range parsing)

## Visible APIs / Config / Data

### APIs
- No callable API surface is present in this chunk.
- This is binary asset payload (PSD internals), not source code.

### Configuration-like structures
- No explicit key/value config blocks, JSON/XML property lists, or textual parameter blocks were found in this range.
- Signature scan in this slice found no `8BPS` header marker, no `8BIM` resource blocks, and no recognizable XMP/ICC/Exif text markers.

### Data structures observed in-slice
- The slice contains full-byte-range binary (`unique_bytes=256`) and relatively high entropy in most windows, consistent with compressed/packed image channel data rather than metadata.
- A strong recurring binary motif appears repeatedly:
  - 8-byte sequence `e1 ff 01 8b 2d de 33 02` observed 827 times.
  - Adjacent motif family includes `ff 01 8b 2d de 33 02 34`, `01 8b 2d de 33 02 34 21`, etc.
- Repetition spacing in early occurrences is near-fixed (~28-29 bytes between hits), suggesting block/row-oriented encoded payload segments.
- Leading bytes in this chunk show many 16-bit-like values with high byte often zero (example start: `00 2f 00 2c 00 29 ...`), but this pattern does not persist uniformly across the entire slice.

## Control Flow (Data Flow) Inferred
- No executable control flow exists in this asset chunk.
- Inferred decoder flow dependency (external to chunk):
  1. PSD parser determines current section from earlier file headers/section lengths.
  2. Parser applies section-specific decode strategy (likely image/channel payload decode).
  3. This chunk contributes a middle segment of that payload stream.
- Entropy transitions indicate multiple subregions in this slice (possible boundaries between encoded blocks/rows/channels), but exact boundaries require context from neighboring bytes and official PSD structural offsets.

## Dependencies
- Primary dependency is a PSD reader implementation that already knows:
  - Document header values (dimensions, channels, depth, color mode).
  - Layer/mask info boundaries.
  - Image data compression mode and row-length tables (if RLE).
- This chunk alone does not include enough framing metadata to decode independently.

## Risks
- Misclassification risk: without chunk 1 header bytes and section-length tables, assigning this slice to a specific PSD section (composite image vs layer channel blocks) remains probabilistic.
- Parser robustness risk: repeated dense patterns and mixed-entropy regions can expose edge-case bugs in decoders that assume uniform block sizes.
- Integrity risk: because this range appears to be payload-heavy, single-byte corruption here can materially alter rendered output without obvious textual indicators.

## Unresolved Cross-Chunk References
- Needed from chunk `00001-of-00003`:
  - PSD header (`8BPS`) and version.
  - Color mode data length.
  - Image resources length (`8BIM` blocks) and boundaries.
  - Layer and mask info total length and internal channel descriptors.
  - Compression mode marker before relevant image data blocks.
- Needed from chunk `00003-of-00003`:
  - Continuation/termination of this repeating payload motif.
  - Any trailing section markers that disambiguate whether this slice belongs to layer channels or final composite image data.

## Concrete Evidence Snapshot
- Slice length: `262144`
- Zero-byte ratio: `7.316%`
- 4KB-window entropy examples:
  - Early: `4.87, 5.13, 6.58, 6.63`
  - Mid/late variability includes drops/rises (e.g. around offsets `61440`, `69632`, `196608`, `245760` within this slice)
- Top repeated n-grams:
  - `e1ff018b2dde3302` (`827`)
  - `ff018b2dde330234` (`552`)
  - `018b2dde33023421` (`550`)

## Preliminary Conclusion for This Chunk
- This byte range is predominantly encoded image payload with strong repetitive binary structure and minimal to no self-describing metadata.
- Definitive semantic labeling of the payload segment requires structural offsets from the first chunk and trailing boundaries from the third chunk.

### Chunk 3: `chunk-aa5c8b9a699b-00003-of-00003`

# Chunk Research: `sources/arch-packaging/archinstall/docs/_static/logo.pride.psd` (chunk-aa5c8b9a699b-00003-of-00003)

## Scope
- File: `sources/arch-packaging/archinstall/docs/_static/logo.pride.psd`
- Byte range analyzed: `524288..759002` (234,714 bytes)
- Method: local byte-slice inspection only, constrained to this exact range

## Visible APIs / Config / Data

### APIs
- No executable or callable API surface exists in this chunk.
- Content is PSD binary asset data and embedded PSD resource payloads.

### Configuration-like / structured data found in-range
- Multiple `8BIM` image resource signatures are present at:
  - Relative `73654` / absolute `597942`
  - Relative `73666` / absolute `597954`
  - Relative `84870` / absolute `609158`
  - Relative `84894` / absolute `609182`
  - Relative `85030` / absolute `609318`
- Resource-like identifiers visible near those markers:
  - `Patt` (pattern resource)
  - `Txt2` (text-engine data related resource)
  - `FMsk` (filter mask related resource)
  - `pths` (paths resource)
  - `cinf` (component/compositor info style resource name)
- Descriptor/class-style textual keys are visible in this range, including:
  - `pathsDataClass`, `pathListVlLs`, `pathInfoClass`
  - `pathUnicodeName`, `TEXT`, and value `Frame`
  - `Vrsn`, `major`, `minor`, `fix`, `psVersion`, `description`
- Text-engine-like serialized dictionary fragments appear with keys such as:
  - `/CoolTypeFont`
  - `/SimplePaint`, `/SimpleBlender`, `/SimpleCustomFeature`
  - Numeric style parameters and arrays (for example RGBA-like arrays such as `[ 1.0 0.0 0.0 0.0 ]`)

### Raw data characteristics
- Slice length: `234714`
- Zero bytes: `13955` (`~5.95%`)
- Non-zero bytes: `220759`
- `strings_count` (printable runs >= 6 chars): `1308`
- The beginning and ending portions of this chunk are mostly dense binary/raster-like payload.
- Last 1024 bytes are dominated by repeating 16-bit values (`8100`, `8b00`), suggesting a highly regular encoded tail segment rather than metadata.

## Control Flow (Data Flow) Inferred
- No software control flow is defined here; this is data consumed by a PSD decoder.
- Inferred parser flow for this range:
  1. Decoder enters this range already inside a payload section (continuation from previous chunk).
  2. Parser encounters a metadata/resource island with repeated `8BIM` blocks and descriptor records.
  3. Parser resumes/continues binary payload decoding after resource segments.
  4. Decoder reaches a strongly repetitive tail (likely row/channel-end encoded content).
- This chunk likely straddles at least two logical PSD subsections (payload + image resources + payload), but precise boundaries require offsets from earlier bytes.

## Dependencies
- Correct interpretation depends on PSD structural metadata outside this chunk:
  - Header (`8BPS`) and version
  - Section lengths (color mode data, image resources, layer/mask info)
  - Compression mode and per-row byte counts where applicable
- Semantic meaning of descriptor keys (`Txt2`, style dictionaries, path descriptors) depends on Adobe descriptor parsing logic implemented in PSD libraries.

## Risks
- Boundary ambiguity risk: this chunk contains mixed content (binary payload and `8BIM` resources), so naïve tools may mis-segment sections.
- Rendering fidelity risk: style/text/path descriptors (`Txt2`, `paths`, paint/blender keys) can materially alter visual output if partially parsed or ignored.
- Corruption sensitivity: repetitive tail data suggests tightly encoded channel/row data; localized corruption may cause broad visual artifacts.
- Parser compatibility risk: custom/legacy descriptor keys (for example `SimpleCustomFeature`) may not be fully supported by non-Adobe parsers.

## Unresolved Cross-Chunk References
- Needed from chunk `00001-of-00003`:
  - Global PSD section table/boundary context to place these `8BIM` occurrences in the official resource/layer hierarchy.
  - Compression and channel metadata required to interpret the binary regions before and after the `8BIM` island.
- Needed from chunk `00002-of-00003`:
  - Transition evidence showing where binary payload preceding this chunk starts/stops by section.
  - Whether motif/payload patterns in chunk 2 align continuously into this chunk's opening region.
- Needed from bytes beyond this chunk's end (if any):
  - Confirmation of whether the repetitive tail terminates a channel, layer block, or composite image data stream.

## Concrete Evidence Snapshot
- Found signatures in range:
  - `8BIM` x5
  - `8B64`, `XML`, `xmpmeta`, `ICC_PROFILE`, `Photoshop`, `PNG`, `jpeg` not found in this slice
- Nearby textual evidence excerpts (non-exhaustive):
  - `8BIMPatt`
  - `8BIMTxt2`
  - `8BIMFMsk`
  - `8BIMpths`
  - `pathUnicodeNameTEXT.....F.r.a.m.e`
  - `Vrsn ... major ... minor ... fix ... psVersion ... description`
- Tail 2-byte frequency (last 1024 bytes, top values):
  - `8100` (233)
  - `8b00` (61)
  - `0081` (24)
  - `008b` (8)

## Preliminary Conclusion for This Chunk
- This final chunk contains a mixed zone: high-density raster/encoded payload, an internal metadata/resource cluster with multiple `8BIM` blocks (including pattern/text/path-related descriptors), and a highly regular repetitive binary tail.
- Definitive structural placement of these subregions requires cross-chunk section boundaries from earlier bytes; this chunk alone does not provide complete standalone framing.
