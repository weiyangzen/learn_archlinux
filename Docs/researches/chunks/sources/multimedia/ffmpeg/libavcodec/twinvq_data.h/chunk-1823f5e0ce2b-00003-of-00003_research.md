## `sources/multimedia/ffmpeg/libavcodec/twinvq_data.h` (chunk 3/3)

### Purpose
This chunk is the tail of TwinVQ decoder static data tables. It contains large, compile-time codebooks and lookup masks used by libavcodec’s TwinVQ path, plus final table wiring (`tabs[]`) that maps mode/index values to bitmask tables.

### Important symbols/configuration
- Large signed integer codebook arrays (continuations and full blocks), including:
  - `.fcb22l_2`, `.fcb22m_2`, `.fcb22s_2`
  - `.fcb44l`, `.fcb44m`, `.fcb44s`
  - `.shape08`, `.shape11`, `.shape16`, `.shape22_1`, `.shape22_2`, `.shape44`
- `lsp22_2`:
  - `float` table with many 16-value groups, then trailing correction-like values and constants.
  - Likely used for LSP/LPC spectral parameter reconstruction in a specific TwinVQ mode.
- Binary pattern tables:
  - `tab7` (35 columns), `tab8` (5), `tab9` (45), `tab10` (25), `tab11` (55), `tab12` (15)
  - Each row is a fixed 0/1 pattern.
- Dispatch table:
  - `tabs[]` entries `{ size, tab_ptr }` mapping IDs to one of the tab* matrices (or `{0, NULL}` for index 0).

### Dependencies
- Uses fixed-width integer types (`uint8_t`) and C aggregate initializers.
- Depends on surrounding declarations in this header (the designated `.fcb...`/`.shape...` fields imply a struct initialized earlier in the file).
- Consumed by TwinVQ decoder logic in libavcodec (outside this chunk).

### Integration role
- This file is data-only; no runtime logic here.
- Decoder code uses these constants for deterministic reconstruction/quantization behavior.
- `tabs[]` provides an indirection layer so decoder logic can select a bit-pattern table by index instead of hardcoding each table.

### Risks
- High fragility: any accidental value change can silently degrade decode quality.
- Index safety: consumers must strictly validate indices and row/column bounds for `tabs[]` and `tab*`.
- Maintenance risk: numeric blobs are difficult to review; regression impact is hard to localize without bit-exact tests.
- Size/cache impact: large static tables increase binary/data footprint.

### Study notes
- Treat this header as reference codec data, not algorithm code.
- To understand semantics, trace where `tabs[]` and `lsp22_2` are read in TwinVQ decode functions.
- For validation work, prioritize bit-exact decode tests and checksums on these tables before/after edits.
