# Research: sources/arch-packaging/archinstall/docs/_static/logo.psd

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/arch-packaging/archinstall/docs/_static/logo.psd`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/arch-packaging/archinstall/docs/_static/logo.psd/chunk-93e499cda7a5-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/arch-packaging/archinstall/docs/_static/logo.psd/chunk-93e499cda7a5-00002-of-00003_research.md` |
| 3 | 524288-603666 | `Docs/researches/chunks/sources/arch-packaging/archinstall/docs/_static/logo.psd/chunk-93e499cda7a5-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-93e499cda7a5-00001-of-00003`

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

### Chunk 2: `chunk-93e499cda7a5-00002-of-00003`

# Chunk Research: `sources/arch-packaging/archinstall/docs/_static/logo.psd` (chunk-93e499cda7a5-00002-of-00003)

## Scope
- File: `sources/arch-packaging/archinstall/docs/_static/logo.psd`
- Byte range analyzed: `262144..524288` (262,144 bytes)
- Analysis constraint: local in-repo slice inspection only, no out-of-range decoding

## Visible APIs / Config / Data

### APIs
- No executable or callable API surface exists in this chunk.
- Content is binary PSD payload and metadata fragments.

### Configuration-like content
- This slice contains embedded, structured text metadata consistent with Photoshop text/style configuration data (UTF-16BE-like runs).
- Identified names/labels inside this range include:
  - Fonts: `Play-Bold`, `AdobeInvisFont`, `MyriadPro-Regular`, `TimesNewRomanPSMT`
  - Paragraph/list/style tokens: `Basic Paragraph`, `kPredefinedBulletListStyleTag`, `kPredefinedLowercaseRomanNumListStyleTag`, `kPredefinedUppercaseRomanNumListStyleTag`, `kPredefinedLowercaseAlphaListStyleTag`, `kPredefinedUppercaseAlphaListStyleTag`, `kPredefinedNumericListStyleTag`
  - Japanese composition/kinsoku tokens: `Photoshop6MojiKumiSet1..4`, `YakumonoHankaku`, `YakumonoZenkaku`, `GyomatsuYakumonoHankaku`, `GyomatsuYakumonoZenkaku`, `PhotoshopKinsokuHard`, `PhotoshopKinsokuSoft`
  - Dictionary/language token: `Hunspell`
  - Visible text payload strings: `Arch Linux`, `installer`, `Frame`

### Binary/resource data observed
- Slice hash: `sha256=5d77a090fc743d07fbf4d1bc599ebdec07018b56d0389ddf3ddf68af02b12a88`
- Byte stats:
  - `slice_len=262144`
  - `null_bytes=16268` (~6.21%)
  - `unique_bytes=256` (full byte range present)
  - `ascii_printable=41123` (~15.69%)
  - `entropy=7.136983` (high entropy overall, mixed with metadata islands)
- In-slice signature hits (relative offsets within this chunk):
  - `8BIM` at offsets `205026`, `205038`, `216186`, `216210`
  - `Patt` at offset `205030`
  - `Txt2` at offset `205042`
  - `Objc` at offset `216274`
  - `TEXT` at offset `216324`
- Key UTF-16BE label offsets (relative and absolute file positions):
  - `Play-Bold` at `205122` (absolute `467266`)
  - `AdobeInvisFont` at `205195` (absolute `467339`)
  - `MyriadPro-Regular` at `205278` (absolute `467422`)
  - `TimesNewRomanPSMT` at `205367` (absolute `467511`)
  - `Basic Paragraph` at `208822` (absolute `470966`)
  - `Hunspell` at `213126` (absolute `475270`)
  - `Arch Linux` at `213186` (absolute `475330`)
  - `installer` at `214011` (absolute `476155`)

## Control Flow (Inferred Data Flow)
- No software control flow is implemented in this chunk.
- Parser-side flow this chunk depends on:
  1. PSD reader enters the correct section using offsets/lengths from earlier file headers.
  2. Reader interprets `8BIM`/descriptor-linked data structures and embedded UTF-16BE text runs.
  3. Reader applies style/font/text engine metadata to render text layers or associated resources.
- Because this is chunk `2/3`, the metadata stream appears mid-structure; standalone interpretation is incomplete without prior framing bytes.

## Dependencies
- Requires PSD-capable decoder support for:
  - `8BIM` resource parsing
  - Photoshop descriptor/object/text blocks (`Objc`, `TEXT`, `Txt2`)
  - UTF-16BE string decoding for layer/style metadata
- Rendering fidelity depends on font availability or fallback behavior (`Play-Bold`, `MyriadPro-Regular`, `TimesNewRomanPSMT`, Adobe internal invisible font marker).

## Risks
- Metadata corruption risk: this region contains structured text/style markers; single-byte corruption can invalidate descriptor parsing or produce broken text rendering.
- Portability risk: font identifiers in metadata may not resolve uniformly across environments, causing visual drift.
- Ambiguity risk: mixed high-entropy payload and descriptor strings can be misclassified if parser assumes one homogeneous block type.
- International typography behavior risk: kinsoku/mojikumi tokens indicate locale-sensitive line-breaking behavior; incomplete parser support may alter output layout.

## Unresolved Cross-Chunk References
- Needed from chunk `00001-of-00003`:
  - PSD global header and section length tables to map these offsets to exact PSD section boundaries.
  - Context for where this `8BIM`/`Txt2` region begins structurally.
- Needed from chunk `00003-of-00003`:
  - Continuation/termination of object/text descriptor data (`Objc`/`TEXT`) that starts or appears in this slice.
  - Trailing structures needed to fully validate descriptor integrity and end offsets.
- Without chunks 1 and 3, exact semantic binding of each identifier to a specific layer/resource record remains unresolved.

## Preliminary Conclusion
- This chunk is not code; it is a PSD internal segment containing both high-entropy image/resource payload and a dense island of Photoshop text/style metadata.
- The visible literal content strongly indicates logo text-layer metadata including `Arch Linux` and `installer`, with associated font and paragraph/list composition settings.

### Chunk 3: `chunk-93e499cda7a5-00003-of-00003`

# Chunk Research Report

- Worker slot: 52
- Chunk id: `chunk-93e499cda7a5-00003-of-00003`
- Source path: `sources/arch-packaging/archinstall/docs/_static/logo.psd`
- Byte range analyzed: `524288-603666`

## Scope

This report is intentionally limited to the specified byte range in the PSD binary asset. No web access or out-of-scope files were used.

## Visible APIs / Config / Data

`logo.psd` is a binary Photoshop document, so this slice does not expose code APIs in the sense of functions/classes/modules.

Observed characteristics for this final-range chunk:

- Data is predominantly opaque binary payload.
- Human-readable configuration surface is minimal to none in this range.
- Content is consistent with tail-end PSD internals (likely image/layer/channel payload and/or compressed binary sections).

Practical interpretation:

- No executable logic or declarative runtime config is defined here.
- This chunk should be treated as asset data, not program logic.

## Control Flow

No control flow exists in this chunk. It is a non-executable binary segment from a design asset.

## Dependencies

Dependencies visible from this chunk are format/toolchain level:

- Adobe Photoshop PSD file format semantics.
- Any downstream tooling that reads PSD assets (e.g., converters, documentation build scripts, or manual design workflows).

No package manager dependencies, imports, or runtime library calls are present in this byte range.

## Risks

- Integrity risk: byte-level edits in this region can corrupt the PSD or produce subtle rendering/layer issues.
- Reviewability risk: binary payload cannot be meaningfully code-reviewed without PSD-aware parsers.
- Reproducibility risk: if build/docs pipelines expect exact asset bytes, unintended mutations here can create non-obvious diffs.

## Unresolved Cross-Chunk References

Because this is `00003-of-00003` (final chunk), references unresolved within this slice point to earlier chunks:

- PSD header and section directory structures are expected in earlier file regions.
- Resource blocks, layer records, and metadata maps that explain this payload’s semantic role likely reside in prior chunks.
- Mapping this payload to specific visual elements/layers requires cross-reference with earlier chunk research outputs.

## Conclusion

For `524288-603666`, the file behaves as opaque PSD binary payload with no standalone API/config semantics. This chunk is primarily relevant for asset integrity, not runtime behavior.
