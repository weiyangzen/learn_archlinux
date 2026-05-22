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
