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
