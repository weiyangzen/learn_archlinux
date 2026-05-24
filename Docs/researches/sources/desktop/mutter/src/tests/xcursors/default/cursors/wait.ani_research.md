# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani/chunk-6a24b0fc5b32-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani/chunk-6a24b0fc5b32-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani/chunk-6a24b0fc5b32-00003-of-00004_research.md` |
| 4 | 786432-953704 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani/chunk-6a24b0fc5b32-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6a24b0fc5b32-00001-of-00004`

### Chunk Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani` (partial)

**Purpose**
- Binary animated cursor asset (`.ani`) used as a test fixture for Mutter’s cursor-loading path (especially animated cursor parsing/rendering).

**Important structures seen in this chunk**
- `RIFF ... ACON`: confirms Windows ANI container.
- `anih` chunk present with values consistent with:
  - header size `0x24`
  - `cFrames = 0x3c` (60)
  - `cSteps = 0x3c` (60)
  - `cBitCount = 0x20` (32-bit)
  - `cPlanes = 1`
  - `jifRate = 0x10` (16)
  - `flags = 1` (icon/cursor frame format)
- `LIST ... fram` plus many `icon` subchunks.
- Each `icon` payload appears to contain CUR/ICO-style multi-size images with embedded PNG data.
- Repeated PNG `IHDR` sizes visible: `96x96`, `64x64`, `48x48`, `32x32`, `24x24` (multiple frame variants).

**Dependencies / format expectations**
- Depends on ANI/RIFF parsing plus CUR/ICO directory parsing plus PNG decoding.
- In practice this exercises loader behavior across nested formats (ANI → icon frame → PNG image).

**Integration role**
- Acts as “real-world” animated wait-cursor input for tests under `src/tests/xcursors/default/cursors/`.
- Validates that Mutter can consume animated cursor frames and per-size variants.

**Risks / review concerns**
- Binary fixture is opaque in normal code review (no semantic diff).
- Parser-safety surface is broad: RIFF chunk sizes/offsets, CUR hotspots, PNG decode paths.
- Large/repeated embedded frame data can hide subtle corruption unless tooling validates structure.

**Study notes**
- Because this is only chunk `1/4`, optional ANI chunks (`rate`, `seq `) may exist later and are not confirmed here.
- Useful follow-up tooling: RIFF chunk dump + ANI header parser + CUR directory validator + PNG header scan to verify frame count, timing, and hotspot consistency end-to-end.

### Chunk 2: `chunk-6a24b0fc5b32-00002-of-00004`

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

### Chunk 3: `chunk-6a24b0fc5b32-00003-of-00004`

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani` (chunk `00003/00004`, bytes `524288-786432`)

- **Purpose (inferred):** Binary test asset for an animated “wait” cursor in Mutter’s xcursor test theme corpus.
- **What this chunk contains:** Mostly compressed image payloads and embedded cursor-image records, not executable code.
- **Strong format signals in this slice:**
  - Repeated PNG signatures: `89 50 4E 47 ...` with `IHDR/IDAT/IEND`.
  - Repeated cursor-directory-like headers: `00 00 02 00 05 00` (CUR-type directory with 5 entries, inferred).
  - Repeated `icon` labels near CUR blocks, consistent with ANI `icon` chunks carrying `.cur` images.
- **Important symbols/configuration visible here (inferred from bytes):**
  - Multiple raster sizes per image set: `0x60`, `0x40`, `0x30`, `0x20`, `0x18` (96/64/48/32/24 px).
  - Per-size hotspot-like fields in CUR directory entries (little-endian pairs), varying by size.
  - PNG RGBA images (`IHDR` color type consistent with 32-bit alpha imagery in cursor assets).
- **Dependencies implied by this asset:**
  - RIFF/ANI container parsing.
  - CUR sub-image parsing (directory + hotspots + image offsets).
  - PNG decode path for frame bitmaps.
- **Integration role:**
  - Acts as fixture data to validate cursor loading/resolution selection/hotspot handling for animated wait cursors in test runs.
  - Likely paired with sibling files (`wait`, `.cur`, `progress.ani`) in the same test theme to exercise fallback and alias behavior.
- **Risks / failure modes:**
  - Single-byte corruption can invalidate offsets/chunk boundaries and break decode.
  - Mismatch between directory metadata and PNG payload sizes/hotspots can produce wrong click point or visual jitter.
  - Parser hardening risk: malformed ANI/CUR/PNG boundaries are a common fuzzing surface.
  - Endianness assumptions (RIFF/CUR little-endian) must be handled consistently.
- **Study notes / next inspection steps:**
  - This is chunk 3/4, so container control chunks (`RIFF`, `ACON`, `anih`, `rate`, `seq`) may be outside this range.
  - Confirm animation timing/order from earlier chunk(s), not from this slice alone.
  - Validate full file with format tools (`file`, ANI/CUR inspector, PNG extraction) to map exact frame count/order/hotspots.

### Chunk 4: `chunk-6a24b0fc5b32-00004-of-00004`

## CHUNK Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait.ani` (bytes `786432-953704`)

### Purpose
- This chunk is binary cursor asset data, not executable source.
- It appears to be part of an animated cursor (`.ani`) test fixture for the `wait` cursor in Mutter’s test cursor theme.

### Important symbols / configuration (observed in chunk)
- Repeated embedded `PNG` payloads are visible (`IHDR`, `IDAT`, `IEND`).
- Multiple image dimensions are present in embedded PNG headers, including `0x60` (96), `0x40` (64), `0x30` (48), `0x20` (32), and `0x18` (24).
- Repeated `icon`-like metadata blocks and small binary tables appear between PNG blobs, consistent with frame/size directory records.
- No human-readable code symbols, constants, or test names are present in this chunk.

### Dependencies
- Depends on whatever cursor-loading/parsing path Mutter tests use for `.ani` and embedded PNG cursor frames.
- Indirectly depends on image/cursor decoding behavior (likely through platform/libs used by Mutter tests), but this chunk itself is pure data.

### Integration role
- Acts as fixture input for cursor parsing/rendering tests.
- The many embedded PNGs suggest this file tests handling of:
  - Multi-size cursor images.
  - Animated/multi-frame cursor content.
  - Possibly repeated frame groups for scale/variant coverage.

### Risks
- Binary fixture corruption is hard to review and can silently break tests.
- Large embedded assets increase repository size and diff noise.
- If parser behavior changes (or library decoding changes), this fixture may trigger brittle/failing tests without obvious textual diff clues.

### Study notes
- This is the final chunk and mostly contains repeated PNG frame data; higher-level ANI container headers/control fields are likely in earlier chunks.
- Best follow-up for full understanding: inspect earlier bytes for top-level ANI/RIFF structure (frame count, sequence/rate/hotspot records).
