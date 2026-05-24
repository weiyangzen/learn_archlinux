# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/progress.ani

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress.ani`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/progress.ani/chunk-5e25d2a0805a-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/progress.ani/chunk-5e25d2a0805a-00002-of-00003_research.md` |
| 3 | 524288-777108 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/progress.ani/chunk-5e25d2a0805a-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5e25d2a0805a-00001-of-00003`

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress.ani` (CHUNK `chunk-5e25d2a0805a-00001-of-00003`)

**Purpose**
- Binary test asset for an animated “progress” cursor in Mutter’s `xcursors` test data.
- Used to exercise cursor theme loading/rendering paths, not application logic.

**Important symbols / configuration observed in chunk**
- `RIFF` container with `ACON` type: standard Windows animated cursor format.
- `anih` chunk present: animation header metadata (frame/timing/info fields).
- `LIST` + `fram` chunk present: frame list container.
- Multiple `icon` entries include embedded `PNG` images.
- PNG `IHDR` sizes seen repeatedly: `0x60`, `0x40`, `0x30`, `0x20`, `0x18` (96/64/48/32/24 px), suggesting multi-resolution frame assets.

**Dependencies**
- Depends on consumers that can parse ANI/RIFF + embedded icon/PNG payloads.
- In this repo context, consumed by Mutter test/runtime cursor loading stack (and potentially Xcursor/themed cursor fallback behavior).

**Integration role**
- Sits under test fixture path (`src/tests/.../xcursors/default/cursors`), so it is a golden input asset for cursor behavior validation.
- Likely paired with other cursor files in the same theme fixture to validate scaling and animation handling.

**Risks / fragility**
- Binary assets are easy to corrupt in accidental edits/line-ending conversions.
- Parser-sensitive structure (RIFF chunk sizes, frame ordering, ANI header fields): small corruption can break loading silently.
- Embedded PNG multiplicity increases size and maintenance burden.
- If tests assert exact bytes/checksums, any re-encoding of PNG frames can cause regressions.

**Study notes**
- Treat as opaque fixture unless intentionally regenerating cursor assets.
- For deeper validation, inspect with RIFF/ANI tools (`xxd`, `icotool`, custom RIFF parser) to confirm:
  - frame count/order,
  - per-frame hotspot/metadata,
  - timing fields from `anih`/related chunks,
  - consistency of all embedded PNG resolutions.
- If modifying, preserve deterministic encoding and record checksums to avoid flaky fixture diffs.

### Chunk 2: `chunk-5e25d2a0805a-00002-of-00003`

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

### Chunk 3: `chunk-5e25d2a0805a-00003-of-00003`

## CHUNK Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/progress.ani` (`chunk-5e25d2a0805a-00003-of-00003`)

- **Purpose:** Binary test asset for the `progress` animated cursor in Mutter’s `xcursors/default` test theme.
- **Chunk scope:** This tail chunk (`524288–777108`) is mostly frame payload, not high-level headers.

- **Important symbols/configuration observed:**
- `progress.ani` is a **RIFF animated cursor** (`ACON`) file.
- Repeated `icon` blocks are present in this range (many frame records).
- Each `icon` block contains an embedded cursor-image bundle with PNG subimages (`IHDR`/`IDAT`/`IEND` sequences).
- A sampled `icon` header near the end shows `type=2` and `count=5` (CUR-style directory), with entries for sizes consistent with `96x96`, `64x64`, `48x48`, `32x32`, `24x24`.
- Directory fields appear to include per-size hotspot/offset metadata (CUR-style layout), followed by PNG data.

- **Dependencies:**
- Consumer must support **ANI (RIFF/ACON)** parsing.
- Frame decoding depends on **CUR/ICO-style icon directory** parsing and **PNG** decoding.
- Used by Mutter cursor-loading tests via the default test cursor theme.

- **Integration role:**
- Serves as fixture data to validate animated cursor handling (name `progress`) in test runs.
- Coexists with other cursor fixtures (`.cur`, aliases) under the same theme tree.

- **Risks / maintenance concerns:**
- Opaque binary: hard to review in diffs; easy to corrupt offsets/hotspots accidentally.
- Parser sensitivity: malformed `icon` directory or PNG boundaries can silently break cursor loading paths.
- Asset size/repetition: many embedded frame blocks increase repository weight and test artifact churn.

- **Study notes:**
- This chunk begins inside compressed image bytes, then transitions into repeated `icon`+PNG frame records.
- Fast inspection commands for future work: `file`, `strings`, `grep -abo` (PNG/icon offsets), `xxd` at targeted offsets.
- If edits are needed, prefer regeneration from a source animation/toolchain rather than manual hex edits.
