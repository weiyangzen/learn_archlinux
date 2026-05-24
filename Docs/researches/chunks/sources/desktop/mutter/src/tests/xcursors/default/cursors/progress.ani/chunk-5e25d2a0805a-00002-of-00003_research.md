## CHUNK Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress.ani` (bytes `262144-524288`)

### Purpose
This chunk is binary asset content from an animated cursor (`.ani`) test fixture.  
The visible signatures show embedded raster frame data, not source code logic.

### Important symbols / configuration seen in-chunk
- Repeated PNG markers: `PNG`, `IHDR`, `IDAT`, `IEND`.
- Multiple frame dimensions appear via IHDR bytes, including likely:
  - `0x60x0x60` (96×96)
  - `0x40x0x40` (64×64)
  - `0x30x0x30` (48×48)
  - `0x20x0x20` (32×32)
  - `0x18x0x18` (24×24)
- `icon...`-like binary labels appear between PNG blocks (likely per-frame/icon subrecords inside ANI/ICO-style payload).
- No human-readable test parameters or code symbols in this slice.

### Dependencies
- Consumer must support ANI container parsing plus PNG frame decoding.
- Rendering path depends on alpha-capable RGBA cursor composition.
- Tooling for inspection: binary/hex parser, ANI/ICO parser, PNG validator.

### Integration role
- Acts as fixture input for cursor-loading tests in Mutter’s `xcursors/default/cursors` test data path.
- Validates whether cursor pipeline handles multi-frame, multi-resolution animated cursor assets.

### Risks / edge cases
- Corruption risk: binary truncation or frame-table mismatch can break parser behavior.
- Potential parser stress:
  - many embedded PNG frames
  - mixed resolutions
  - alpha-heavy payload
- If test assumptions require specific hotspot or frame timing metadata, those fields are not visible in this chunk and must be verified from file header/other chunks.

### Study notes
- Next useful step is full-file structural parsing (RIFF/ACON + frame directory + rate/sequence chunks) to confirm:
  - frame count
  - frame order
  - timing
  - hotspot metadata
- This chunk alone confirms dense embedded PNG frame data and likely multi-size cursor variants, but not animation metadata semantics.
