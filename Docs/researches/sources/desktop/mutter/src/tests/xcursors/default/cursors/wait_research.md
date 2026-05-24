# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/wait

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait`
Chunk count: 16

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00001-of-00016_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00002-of-00016_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00003-of-00016_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00004-of-00016_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00005-of-00016_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00006-of-00016_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00007-of-00016_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00008-of-00016_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00009-of-00016_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00010-of-00016_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00011-of-00016_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00012-of-00016_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00013-of-00016_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00014-of-00016_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00015-of-00016_research.md` |
| 16 | 3932160-4146256 | `Docs/researches/chunks/sources/desktop/mutter/src/tests/xcursors/default/cursors/wait/chunk-fae06aa01f67-00016-of-00016_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fae06aa01f67-00001-of-00016`

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (CHUNK `chunk-fae06aa01f67-00001-of-00016`)

- **Purpose**: Binary Xcursor asset for the `wait` cursor in Mutter test data (path under `src/tests/xcursors/default/cursors/` indicates a test theme resource, not executable code).

- **Important symbols/configuration observed from the chunk**:
  - File magic: `Xcur` (X11 cursor file format).
  - Header fields: `header_size=16`, `version=0x00010000`, `ntoc=300`.
  - TOC entry type: `0xFFFD0002` (image chunk type), repeated for all entries.
  - Nominal cursor sizes (`subtype`) present: `24, 32, 48, 64, 96` (each appears 60 times).
  - Image chunk header size: `36`, chunk version `1`.
  - Width/height match nominal size for every parsed entry.
  - Per-size hotspots are fixed:
    - `24x24 -> (11,11)`
    - `32x32 -> (15,14)`
    - `48x48 -> (22,22)`
    - `64x64 -> (30,29)`
    - `96x96 -> (45,42)`
  - Delay is constant: `16` for all 300 frames (animated cursor).

- **Dependencies**:
  - Consumed by software that reads Xcursor format (e.g., Xcursor/libXcursor-compatible loaders in desktop stack/tests).
  - Depends on cursor-name lookup conventions (`wait`) and test cursor theme directory layout.

- **Integration role**:
  - Provides multi-size animated `wait` cursor frames for test scenarios that validate cursor loading, size selection/scaling, hotspot correctness, and animation handling in Mutter’s test environment.

- **Risks / maintenance concerns**:
  - Binary/opaque: hard to review in diffs; accidental corruption is easy to miss.
  - Timing sensitivity: fixed delay `16` may affect animation-behavior tests on slower/virtualized CI.
  - Hotspot regressions if regenerated incorrectly can cause pointer offset bugs.
  - Large artifact (~4.15 MB) increases repo/test-data footprint.

- **Study notes**:
  - Best inspection workflow: `file`, `xxd`, and structured header parsing.
  - For deeper validation, decode all frames and visually verify sequence continuity + hotspot alignment across sizes.

### Chunk 2: `chunk-fae06aa01f67-00002-of-00016`

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (chunk `00002/00016`, bytes `262144-524288`)

- **Purpose**
  - Binary cursor-theme asset for the `wait` cursor used by Mutter tests (not executable source code).
  - This chunk appears to be mid-file image payload plus metadata-like records for animated cursor frames.

- **Important symbols/configuration (observed + inference)**
  - No code symbols/functions; data-only.
  - Repeating structured blocks and palette-like ARGB byte patterns suggest multiple cursor images/frames.
  - Repeated numeric patterns (e.g., `0x20`/`0x30`-like dimensions and hotspot-ish small integers) are consistent with Xcursor image entries (inference).

- **Dependencies**
  - Consumed by Xcursor-compatible loaders (toolkits/compositor test environment), not by compiler/linker.
  - Indirectly depends on cursor theme lookup path used by test harness.

- **Integration role**
  - Serves as a fixture under `src/tests/xcursors/default/cursors/` so tests can resolve a known `wait` cursor appearance/animation.
  - Helps validate cursor loading/rendering behavior in a controlled theme set.

- **Risks**
  - Binary corruption is hard to review in diffs and can silently break cursor loading.
  - Frame metadata mismatch (size/hotspot/delay) could cause visual glitches or wrong click hotspot.
  - Endianness/format mistakes during regeneration can make file unreadable by Xcursor loaders.

- **Study notes**
  - Treat this as generated/binary artifact; avoid manual hex edits.
  - For inspection/regeneration: use `file`, `hexdump`, `xcur2png`, `xcursorgen` (or equivalent) and verify hotspot + animation timing.
  - Compare against neighboring chunks/files to confirm full frame set and dimension variants (e.g., likely 32px/48px entries).

### Chunk 3: `chunk-fae06aa01f67-00003-of-00016`

## Chunk `chunk-fae06aa01f67-00003-of-00016` (`sources/desktop/mutter/src/tests/xcursors/default/cursors/wait`)
### Purpose
This chunk is binary asset data for the `wait` cursor in Mutter test fixtures, not source code. It appears to contain cursor image/frame payloads (likely Xcursor image records for an animated busy/wait pointer).

### Important symbols/configuration seen in chunk
- Repeating little-endian integer blocks and long pixel-like runs indicate structured image records plus ARGB bitmap data.
- A recurring sequence includes `0x30 0x00 0x00 0x00` twice (likely `48x48` dimensions) and `0x16 0x00 0x00 0x00` twice (likely hotspot near center).
- Another recurring field `0x10 0x00 0x00 0x00` plausibly matches per-frame delay metadata.
- Strong repetition suggests multiple frames and/or size variants for the same cursor.

### Dependencies
- Consumed by cursor-loading logic (Xcursor-compatible readers in compositor/toolkit stack).
- Indirectly tied to Mutter test paths that validate cursor themes/assets rather than runtime code behavior.

### Integration role
- Serves as test fixture input under `src/tests/xcursors/default/cursors/`.
- Enables deterministic checks for cursor discovery/loading/rendering in tests that exercise theme assets.

### Risks
- Binary fixtures are opaque in review; corruption can be hard to spot without specialized tools.
- Partial/chunk-only inspection cannot verify full file integrity, frame count, or header magic.
- If hotspot/delay fields are wrong, cursor feel/interaction may regress subtly while basic load still succeeds.

### Study notes
- To fully verify, inspect the complete file with an Xcursor parser (`xcursorgen`/`xcursor-viewer`/custom parser) and extract per-frame metadata (size, hotspot, delay).
- Compare against expected test semantics (is `wait` static vs animated, expected hotspot location, expected nominal size).

### Chunk 4: `chunk-fae06aa01f67-00004-of-00016`

## CHUNK Notes: `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (bytes `786432-1048576`)

**Purpose**
- This chunk is binary cursor asset data (not source code), likely part of an Xcursor-format animated `wait` cursor used by Mutter tests for default cursor-theme behavior.

**Important observed structure / configuration**
- Repeating little-endian integer patterns strongly suggest repeated image-frame records.
- Visible parameter-like tuples include:
  - `0x30 x 0x30` (48x48) with hotspot around `0x16,0x16` (22,22), delay-like field `0x10`.
  - `0x40 x 0x40` (64x64) with hotspot around `0x1e,0x1d` (30,29), delay-like field `0x10`.
- Large repeated pixel blocks and grayscale-like ramps indicate many frames at one or more sizes (typical for animated “wait” cursors with multiple DPIs).

**Dependencies**
- Consumed by cursor-loading code in stack layers that parse Xcursor assets (theme loader/compositor/input cursor path).
- Not directly executable; validity depends on binary format expectations of Xcursor consumers.

**Integration role**
- Test fixture asset under Mutter’s cursor test data tree.
- Used to verify behavior for default `wait` cursor lookup/rendering/animation timing rather than algorithmic logic.

**Risks / fragility**
- Binary fixture is opaque in code review; accidental corruption is easy and hard to diff meaningfully.
- Hotspot/delay mismatches can cause subtle visual regressions (misaligned click point, wrong animation speed).
- Cross-size frame consistency (48 vs 64) can drift if regenerated incorrectly.

**Study notes**
- To fully validate, inspect with `xcursorgen`/`Xcursor` tooling or a parser that prints frame metadata (size, hotspot, delay, frame count).
- For future maintainability, keep a generated manifest (frame count + per-frame metadata hash) alongside binary fixtures.

### Chunk 5: `chunk-fae06aa01f67-00005-of-00016`

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (chunk `chunk-fae06aa01f67-00005-of-00016`)

- **Purpose (inferred):** Binary cursor-theme asset for the `wait` cursor used by Mutter test data. This chunk appears to be frame/pixel payload rather than code.
- **Observed structure:** Repeating blocks of little-endian integers and grayscale-like byte runs suggest animated image records at multiple sizes.
- **Important symbols/config-like fields (inferred from recurring header-like bytes):** Repeated sequences include values consistent with image chunk metadata such as `width=64`, `height=64`, `xhot=30`, `yhot=29`, `delay=16` (likely animation timing/hotspot for a 64x64 frame).
- **Data characteristics:** Strong repetition and radial/intensity ramps imply anti-aliased spinner/wait artwork across many frames; likely ARGB pixel data.
- **Dependencies:** Not source-code dependencies; consumed by cursor loaders/toolkits (Xcursor-compatible consumers) during Mutter test execution.
- **Integration role:** Provides deterministic cursor visuals for tests under `src/tests/xcursors/default/cursors/`; helps validate cursor loading/rendering/animation behavior.
- **Risks:**  
  - Binary asset is hard to review in diffs and easy to corrupt silently.  
  - Hotspot/timing metadata mistakes can cause behavioral regressions without compile errors.  
  - Large repeated payload increases repository weight and can hide accidental duplication.
- **Study notes:**  
  - Treat this as generated/binary format; inspect with cursor tools (e.g., dump headers/frames) rather than raw text.  
  - Verify frame count, per-frame delay, and hotspot consistency across all chunks before editing/replacing.  
  - If changes are needed, regenerate from source images/tooling and compare decoded metadata, not raw bytes.

### Chunk 6: `chunk-fae06aa01f67-00006-of-00016`

### Chunk Notes: `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (bytes `1310720-1572864`)

- **Purpose (inferred from path + bytes)**  
  Binary test asset for the `wait` cursor in Mutter’s test cursor theme (`tests/xcursors/default`). This chunk is image/frame payload data, not source code.

- **Important symbols / configuration visible in chunk**  
  Repeating binary structure strongly matches Xcursor image blocks:
  - Repeated header-like sequence includes values consistent with:
    - image type tag (`0xfffd0002`, little-endian form appears as `02 00 fd ff`)
    - subtype/size around `0x40` (64)
    - version `1`
    - `width=64`, `height=64`
    - hotspot around `x=30`, `y=29`
    - frame delay around `16`
  - Large repeating ARGB-like pixel runs and smooth numeric ramps suggest anti-aliased grayscale cursor frames.
  - Repetition of similar blocks indicates likely animated cursor frames (typical for “wait/spinner” cursors).

- **Dependencies**  
  Depends on Xcursor file format compatibility in the test stack (Mutter test loaders and related cursor parsing/rendering code). No code-level symbols appear in this chunk itself.

- **Integration role**  
  Acts as fixture data to validate cursor loading/rendering behavior in tests. Ensures deterministic cursor assets are available without external theme dependencies.

- **Risks / maintenance concerns**  
  - Opaque binary blob: hard to review in diffs, easy to corrupt unnoticed.
  - Format-specific assumptions (endianness, frame metadata) can break tests if tooling rewrites incorrectly.
  - Large duplicated patterns increase repo size and make partial corruption hard to detect manually.

- **Study notes**  
  - Treat as generated/binary artifact, not hand-edited content.
  - If deeper analysis is needed, parse with Xcursor-aware tools (`xcursorgen`, `xcur2png`, hexdump parser) to confirm exact frame count, hotspots, and delays.
  - For validation, compare decoded frame metadata before/after any asset update rather than raw byte diff alone.

### Chunk 7: `chunk-fae06aa01f67-00007-of-00016`

### CHUNK: `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (bytes `1572864-1835008`)

- **Purpose**: This is binary cursor asset data (not source code), likely part of an animated `wait` cursor used by Mutter’s xcursor-related tests.
- **Important symbols/configuration observed**:
  - No code symbols/functions in this chunk.
  - Repeating little-endian integer patterns and repeated frame-like blocks suggest structured image records.
  - A recurring header-like sequence appears to encode frame metadata (values consistent with `64x64` image size, hotspot near `30,29`, and frame delay-like value around `16`), but this is inferred from raw bytes.
- **Dependencies**:
  - Consumed by Xcursor parsing/loading logic in test runtime (via Mutter test stack), not directly compiled as code.
  - Depends on cursor-file format compatibility (Xcursor format readers/tools).
- **Integration role**:
  - Test fixture data for validating cursor theme loading/animation behavior.
  - Ensures deterministic cursor rendering/animation inputs during tests.
- **Risks**:
  - Binary blob is hard to review in diffs; accidental corruption is easy to miss.
  - Format-level regressions (endianness/metadata/frame timing/hotspot mismatch) can break tests subtly.
  - Large binary fixtures increase repo weight and slow some tooling.
- **Study notes**:
  - Treat this as opaque fixture unless specifically regenerating cursor assets.
  - For inspection, decode with cursor tooling (`xcursorgen`/`xcur2png`/custom parser) instead of raw text view.
  - If changed, verify frame count, dimensions, hotspot, and delay consistency against expected `wait` animation behavior.

### Chunk 8: `chunk-fae06aa01f67-00008-of-00016`

## CHUNK Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait`

- **Type/Purpose:** This chunk is binary cursor image data (not source code), likely part of the `wait` (busy/spinner) X cursor asset used by Mutter’s test cursor theme fixtures.
- **What is visible:** Repeated numeric/byte gradients and repeated blocks suggest multiple raster frames and/or multiple size variants for the same cursor.
- **Important symbols/configuration (inferred from bytes):** No code symbols are present. The recurring header-like sequences include values that look like cursor metadata (for example possible width/height values like `0x40` and `0x60`, plus hotspot/delay-like fields), but this cannot be confirmed from this chunk alone.
- **Dependencies:** Loaded by Xcursor/cursor-theme handling paths during tests; depends on binary cursor parsing support rather than compiler/toolchain code paths.
- **Integration role:** Acts as a fixture asset in `src/tests/xcursors/default/cursors/`, providing deterministic visual/input data for cursor-related behavior and regression tests.
- **Risks:**
  - Binary fixtures are opaque in code review and easy to corrupt accidentally.
  - Small byte changes can break parsing or change visual output with little textual diff signal.
  - If metadata fields (size/hotspot/delay) are malformed, tests may fail in non-obvious ways.
- **Study notes:**
  - Treat as generated/binary artifact; avoid manual editing.
  - For deeper inspection, use binary-aware tools (`file`, `xxd`, Xcursor utilities such as `xcursorgen`/cursor extractors) and compare rendered frames rather than raw bytes.
  - Validate both parseability and rendered hotspot/alignment when updating this asset.

### Chunk 9: `chunk-fae06aa01f67-00009-of-00016`

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (chunk `fae06aa01f67-00009-of-00016`)

- **Purpose:** This is a binary cursor asset (not code) for the `wait` cursor in Mutter’s test xcursor theme. In tests, it likely acts as fixture data for cursor lookup/loading/render behavior.
- **Important symbols/configuration:** No source symbols are present in this chunk. The bytes show repeated little-endian integer patterns and repeated pixel-like blocks, consistent with structured cursor image/frame records (likely multiple sizes and/or animation frames). Because this is a mid-file chunk, magic/header fields and full table-of-contents are not visible here.
- **Dependencies:** Indirectly depends on whatever loader Mutter uses for Xcursor-format files (typically libXcursor/X11 cursor parsing paths). Test code depends on file-path/name conventions (`.../cursors/wait`).
- **Integration role:** Provides deterministic binary input to the test suite for validating cursor theme resolution and possibly animated/spinning wait-cursor handling.
- **Risks:**  
  - Binary fixture is opaque in review; corruption is hard to detect by eye.  
  - Partial-chunk inspection cannot confirm structural integrity (header, frame count, offsets).  
  - Large/repetitive payload may hide accidental duplication or truncation issues.
- **Study notes:**  
  - Confirm format by inspecting file start for cursor magic and chunk directory.  
  - Cross-check against Mutter test code that reads this fixture to verify expected sizes/frame delays/hotspots.  
  - If needed, decode with an Xcursor-aware tool to inspect actual frame images and timing.

### Chunk 10: `chunk-fae06aa01f67-00010-of-00016`

### CHUNK: `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (bytes `2359296-2621440`)

- **Purpose**
  - This chunk is binary cursor payload data, not source code.
  - It appears to be part of the `wait` cursor test fixture used by Mutter’s `tests/xcursors/default` theme.

- **Important symbols / configuration (observed in-chunk)**
  - Repeating little-endian integer patterns and dense pixel-like blocks indicate serialized image frames.
  - Repeated header-like sequence includes:
    - `0x24` (36) likely per-image header length
    - type `0x00000002` (likely image chunk type)
    - nominal size `0x60` (96)
    - width/height `0x60 x 0x60`
    - hotspot `x=45 (0x2d), y=42 (0x2a)`
    - frame delay `16` (likely ms)
  - Long repeating value ramps and grayscale-like byte clusters suggest anti-aliased spinner/wait animation frames.

- **Dependencies**
  - Consumed by Xcursor-compatible loaders (indirectly via Mutter test infrastructure).
  - Depends on Xcursor binary format correctness (endianness, chunk layout, frame metadata).

- **Integration role**
  - Acts as a golden fixture for cursor-theme behavior in tests (loading/parsing/rendering of `wait` cursor assets).
  - Helps validate cursor decoding and possibly animation timing/hotspot handling.

- **Risks**
  - Binary fixture corruption is hard to review in diffs and can silently break tests.
  - Hotspot/timing mistakes can cause subtle behavioral regressions.
  - Large embedded binary data increases repo size and slows diff/review workflows.

- **Study notes**
  - This is a **mid-file chunk**, so global file header/magic is not visible here.
  - To fully verify interpretation, inspect from file start and decode with an Xcursor parser or hexdump script.
  - If test failures involve `wait`, first check frame metadata consistency (size, hotspot, delay) across all image chunks.

### Chunk 11: `chunk-fae06aa01f67-00011-of-00016`

## Chunk `chunk-fae06aa01f67-00011-of-00016` (`sources/desktop/mutter/src/tests/xcursors/default/cursors/wait`, bytes `2621440-2883584`)

- **Purpose (inferred):** Binary cursor-theme asset for the `wait` pointer used by Mutter test data (`tests/xcursors/default/...`), likely to validate cursor loading/rendering behavior rather than application logic.
- **Important symbols/configuration visible in chunk:**
  - No source symbols/functions (this is raw binary data).
  - Repeating structured blocks strongly match Xcursor image records:
    - recurring 36-byte-like header pattern (`0x24`),
    - probable image type marker (`0xfffd0002` in little-endian layout),
    - repeated nominal size/geometry values around `0x60` (`96x96`),
    - hotspot-like fields around `45`/`42`,
    - frame delay-like field around `16` ms.
  - Long runs of 32-bit pixel-like values and mirrored intensity ramps suggest grayscale ARGB cursor frames for animation.
- **Dependencies:** Consumed by Xcursor-compatible loaders in the graphics stack (Mutter/Clutter test path), not compiled as code.
- **Integration role:** Repository fixture under test assets; feeds automated tests that exercise cursor theme resolution/decoding and animated cursor handling.
- **Risks:**
  - Binary fixtures are hard to review in diffs; silent corruption is easy to miss.
  - If frame timing/hotspot fields are malformed, tests may become flaky or fail only on specific backends.
  - Large repeated binary content increases repo size and clone/test I/O cost.
- **Study notes:**
  - Treat this file as an opaque artifact unless regenerating with the exact cursor toolchain.
  - For deeper validation, parse with an Xcursor reader to enumerate frame count, size, hotspot, and delays, then compare against expected `wait` animation semantics.
  - Cross-check neighboring chunks for complete file header/table metadata before asserting exact field meaning.

### Chunk 12: `chunk-fae06aa01f67-00012-of-00016`

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (chunk `00012/00016`, bytes `2883584-3145728`)

- **Purpose (inferred):** Binary asset data for the `wait` cursor in Mutter’s test cursor theme (`xcursors/default`), not source code.
- **What this chunk contains:** Mostly non-text binary with highly repetitive numeric/raster-like patterns and repeated blocks; consistent with encoded cursor image frames and/or multiple size variants.
- **Important symbols/configuration:** No readable identifiers, constants, or textual config keys are present in this chunk. Any metadata is binary-encoded.
- **Dependencies:** Likely consumed through Xcursor loading paths (theme/cursor parsing) used by Mutter test infrastructure; exact parser calls are not visible in this chunk.
- **Integration role:** Test fixture input for cursor rendering/lookup behavior; this file is part of expected runtime data rather than executable logic.
- **Risks:**  
  - Binary corruption is hard to review in diffs.  
  - Format/endian mismatches can silently break cursor loading.  
  - Accidental recompression/re-encoding may change behavior without obvious textual diffs.
- **Study notes:**  
  - Treat as opaque fixture unless regenerating from a known-good toolchain.  
  - For deeper analysis, inspect with binary/Xcursor tooling (`xxd`, `file`, Xcursor-specific dump/conversion tools) to extract frame count, sizes, hotspots, and timing metadata.

### Chunk 13: `chunk-fae06aa01f67-00013-of-00016`

### File: `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (chunk `00013/00016`)

- **Purpose (inferred):** This is binary cursor asset data for the `wait` cursor used by Mutter test fixtures, not executable source code.
- **What this chunk shows:** Repeated little-endian integer patterns and dense byte blocks consistent with image/cursor frame payloads (likely multiple sizes and/or animation frames).  
- **Important observed constants/patterns:**
  - Repeating small integer ramps (`1..0x5B`-like sequences) that look like mask/gradient tables.
  - Repeated structured block starting with bytes resembling a frame/image record header, including values like `0x60` (`96`) and hotspot-like pairs (`0x2D`, `0x2A`) plus a delay-like `0x10`.
  - Large zero-padded regions between structured blocks.
- **Dependencies / format coupling:**
  - Consumed by Xcursor-compatible loaders (through Mutter test paths).
  - Any parser assumptions are format-dependent; likely tied to Xcursor file structure expectations.
- **Integration role in repo:** Test data input for cursor rendering/handling paths (size selection, hotspot, animation timing, decoding robustness).
- **Risks:**
  - Manual edits can silently corrupt binary structure and break tests at runtime.
  - Chunk-local analysis cannot validate full-file header/table integrity.
  - Binary fixtures are hard to diff/review; accidental churn is easy.
- **Study notes / next checks:**
  - Inspect file start (outside this chunk) to confirm magic/header and TOC.
  - Use tooling (`file`, `hexdump`, `xcursorgen`/Xcursor parsers) to enumerate frame count, dimensions, hotspot, and delay metadata.
  - If test failures involve this asset, regenerate from canonical source rather than patching bytes directly.

### Chunk 14: `chunk-fae06aa01f67-00014-of-00016`

### CHUNK `chunk-fae06aa01f67-00014-of-00016`  
**Source:** `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait`

- **Purpose**
  - This chunk is binary cursor-theme data for the `wait` cursor used by Mutter test assets.
  - It appears to store image-frame payloads (not source code), likely including animated spinner frames.

- **Important symbols / configuration observed in chunk**
  - Repeating binary header-like pattern includes values consistent with Xcursor image metadata:
    - `0x60` / `0x60` (likely width/height = `96x96`)
    - `0x2d` / `0x2a` (likely hotspot `x=45`, `y=42`)
    - `0x10` (likely frame delay, e.g. 16 ms)
  - The repeated block shape suggests many frames and/or repeated size variants.
  - Pixel data shows long ARGB-like ramps and repeated antialiased rings/gradients, consistent with a spinning “wait” indicator.

- **Dependencies**
  - Consumed by Xcursor-compatible loaders (typically via `libXcursor`/X11 cursor infrastructure).
  - In Mutter, this lives under test cursor fixtures, so tests that exercise cursor loading/theming depend on this asset being valid.

- **Integration role**
  - Acts as fixture input for desktop/cursor tests, enabling deterministic cursor rendering/animation behavior in test scenarios.
  - Not executable logic; integration is data-driven via cursor-loading code paths.

- **Risks**
  - Binary, opaque, and large: hard to review in diffs; accidental corruption is easy to miss.
  - Partial chunk view means semantic validation (frame count, full TOC/chunk consistency) cannot be confirmed here.
  - If metadata (size/hotspot/delay) is malformed, runtime cursor behavior in tests can silently degrade.

- **Study notes**
  - Treat this file as a compiled asset format, not hand-editable source.
  - For deeper verification, parse whole file with an Xcursor parser/dumper and confirm:
    - frame count,
    - per-frame dimensions/hotspot/delay,
    - animation timing expectations for `wait`.

### Chunk 15: `chunk-fae06aa01f67-00015-of-00016`

### CHUNK `chunk-fae06aa01f67-00015-of-00016`  
**Source:** `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (partial binary view, bytes `3670016-3932160`)

- **Purpose (inferred):** This is binary cursor-theme asset data for the `wait` cursor used by Mutter test fixtures, not executable/source code.
- **Observed structure:** The chunk is dominated by repeating low integer ramps (`01..08` etc.), long zero runs, and dense high-byte pixel-like blocks, consistent with raster cursor frame payloads.
- **Important symbols/config (inferred from visible header-like bytes):**
  - Repeating marker pattern like ``$ 00 00 00 02 00 FD FF`` suggests Xcursor *image chunk* type `0xFFFD0002` (little-endian).
  - Repeated `0x60` values suggest nominal size / width / height around `96x96`.
  - Repeated values `0x2d`, `0x2a`, `0x10` plausibly hotspot and frame delay fields (e.g., `xhot=45`, `yhot=42`, `delay=16`), matching animated wait-cursor metadata layout.
- **Dependencies:** Expected to be consumed by Xcursor-compatible loaders in the desktop stack (Mutter test runtime), likely via theme lookup and cursor decoding.
- **Integration role:** Acts as a golden binary test asset to validate cursor loading/animation behavior (size, hotspot, delay, frame ordering).
- **Risks:**
  - Binary corruption is hard to review manually and may only fail at runtime.
  - Endianness/metadata mismatches can shift hotspot or timing silently.
  - Large binary fixtures can cause noisy diffs and repository bloat.
- **Study notes:**
  - Validate with `file`, `xxd`, and Xcursor-specific tools (`xcursorgen`, cursor extract/inspect utilities).
  - For future research, inspect nearby chunks for TOC/frame index continuity and verify frame delay/hotspot consistency across all embedded images.

### Chunk 16: `chunk-fae06aa01f67-00016-of-00016`

## `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (chunk `00016/00016`)

- **Purpose**
  - This chunk is from a **binary cursor asset**, not source code. Based on path/name, it is the test theme’s `wait` cursor (likely animated) used by Mutter cursor-loading/tests.

- **Important symbols / configuration visible in this chunk**
  - No code symbols, enums, or identifiers are present.
  - The byte stream shows highly repetitive structured blocks with small integer ramps (`1,2,3...`) and repeating intensity bands, consistent with:
    - per-frame pixel/alpha data
    - repeated frame metadata in a cursor container format (likely Xcursor)
  - Near-tail repeated header-like binary signatures appear, suggesting repeated image/frame records rather than free-form blob data.

- **Dependencies**
  - Consumed by cursor/theme loading logic (outside this file) that expects valid cursor-container binary format.
  - Practical external dependency is Xcursor-compatible parsing behavior in the test/runtime stack.

- **Integration role**
  - Acts as a fixture/resource in `src/tests/xcursors/default/cursors/`.
  - Lets tests (or test environment) resolve the `wait` cursor from a known default theme path, validating cursor lookup/decoding/animation behavior.

- **Risks**
  - Binary assets are hard to review in diffs; corruption can be subtle.
  - If frame metadata (size/hotspot/delay) is malformed, failures may appear only at runtime.
  - Large binary fixture size increases repo/test artifact weight.
  - Provenance/licensing and regeneration path are not visible from this chunk.

- **Study notes**
  - Treat as opaque fixture unless you have tooling; inspect with Xcursor-aware tools (`xcursorgen`/`xcursor-viewer`/custom parser) to confirm frame count, dimensions, hotspot, and delay.
  - For future maintainability, pair this asset with documented generation source (script + original images) if available elsewhere in repo.
