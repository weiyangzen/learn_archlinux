## Chunk `chunk-6a24b0fc5b32-00002-of-00004` (`wait.ani`, bytes 262144–524288)

### Purpose
This chunk is binary payload from an animated cursor asset (`wait.ani`) in Mutter’s test cursor theme.  
In this region, the data is dominated by embedded image frames, not source code.

### Important symbols / format clues
- Repeated `PNG` signatures (`\x89PNG\r\n\x1a\n`) and `IEND` markers show many self-contained PNG images.
- `IHDR` entries in this slice include multiple frame sizes, notably:
  - `0x60x0x60` (96x96)
  - `0x40x0x40` (64x64)
  - `0x30x0x30` (48x48)
  - `0x20x0x20` (32x32)
  - `0x18x0x18` (24x24)
- Repeated `icon...` markers appear between PNG blobs, consistent with ANI/RIFF-style per-frame icon chunks.
- This strongly suggests multi-resolution animated cursor frames packaged in one `.ani`.

### Dependencies
- Depends on cursor/image loaders that can parse ANI/ICO-like frame containers and PNG frame payloads.
- In test context, it depends on Mutter’s cursor-loading path (and likely underlying platform cursor libs) correctly handling this asset layout.

### Integration role
- Located under `src/tests/xcursors/default/cursors/`, so it functions as test fixture data.
- Likely used to validate animated “wait” cursor discovery/loading across frame sizes and scale factors.

### Risks
- Large embedded binary with many frames can increase test I/O and memory pressure.
- Parser robustness risk: malformed frame/chunk handling is a common binary-format failure area.
- If chunk ordering/metadata is strict, partial corruption can silently degrade animation or size fallback behavior.

### Study notes
- This slice confirms frame-image content, but not top-level ANI metadata (`anih`, `rate`, `seq`) because we only see part 2/4.
- To fully characterize timing/order, inspect beginning chunks and RIFF headers from earlier bytes.
- Useful follow-up commands: `file`, `xxd`, `binwalk`, or ANI/ICO parsers to map frame table, timing, and sequence exactly.
