# Research: sources/graphics/mesa/src/asahi/layout/tests/msaa.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/asahi/layout/tests/msaa.txt`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/asahi/layout/tests/msaa.txt/chunk-bfafa9c3849f-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/asahi/layout/tests/msaa.txt/chunk-bfafa9c3849f-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/asahi/layout/tests/msaa.txt/chunk-bfafa9c3849f-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/asahi/layout/tests/msaa.txt/chunk-bfafa9c3849f-00004-of-00005_research.md` |
| 5 | 1048576-1075716 | `Docs/researches/chunks/sources/graphics/mesa/src/asahi/layout/tests/msaa.txt/chunk-bfafa9c3849f-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bfafa9c3849f-00001-of-00005`

## CHUNK: `sources/graphics/mesa/src/asahi/layout/tests/msaa.txt` (bytes 0-262144)

### Purpose
This chunk is a generated golden-data table for Asahi texture layout validation under MSAA.  
Each row is one expected layout case consumed by `Generated.MSAA` in [test-generated.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/asahi/layout/tests/test-generated.cpp).

### Important symbols / configuration
Row schema (from `struct msaatest`):
`{ format, width, height, depth, levels, samples, is_compressed, meta_offset, size }`

In this chunk:
- `format`: only `PIPE_FORMAT_R16G16B16A16_UNORM`
- `levels`: only `1`
- `samples`: `2` or `4`
- `depth`: `1` or `2`
- `is_compressed`: `0` and `1`
- `width` uses boundary-heavy values (`...31,32,33...`, up to `513`)
- `height` uses boundary-heavy values (`...1023,1024,1025...`, up to `4097`)
- `size` observed range: `0x80` to `0x8180000`
- `meta_offset` is present and varied for compressed cases

### Dependencies
- Included directly into `msaatests[]` via `#include "msaa.txt"` in [test-generated.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/asahi/layout/tests/test-generated.cpp).
- Interpreted by `ail_make_miptree()` (from `layout.h`) during the `Generated.MSAA` gtest.
- Compared against `layout.size_B`, and for compressed cases also `layout.metadata_offset_B`.

### Integration role
This table is the expected-output oracle for driver layout math. It stress-tests page/tile boundary behavior and MSAA size/metadata computations with many near-threshold dimensions.

### Risks
- Very large hand-maintained/generated text table: hard to review and easy to break with formatting mistakes.
- Any schema mismatch with `msaatest` would silently invalidate many checks.
- Partial/chunked processing can see truncated rows (this chunk ends mid-file), so tooling must parse full-file boundaries.
- Coverage in this chunk is narrow in format/levels (single format, level 1 only), so full file likely carries additional coverage not visible here.

### Study notes
- Decode rows using `msaatest` field order from [test-generated.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/asahi/layout/tests/test-generated.cpp) before reasoning about values.
- Focus first on how `size` and `meta_offset` change across `(width,height)` boundary triplets (`N-1, N, N+1`) and sample count (`2` vs `4`).
- Treat `is_compressed=1` rows as metadata-bearing cases; these are key for `metadata_offset_B` validation.

### Chunk 2: `chunk-bfafa9c3849f-00002-of-00005`

## CHUNK: `sources/graphics/mesa/src/asahi/layout/tests/msaa.txt` (bytes 262144–524288)

### Purpose
This chunk is a large generated fixture table for **MSAA layout regression tests** in Asahi Mesa.  
Each row is consumed by `tests/test-generated.cpp` (`msaatest`) and validates `ail_make_miptree()` output for:
- total allocation size (`size_B`)
- compression metadata start (`metadata_offset_B`, only when compressed flag is true)

### Row schema in this chunk
From `test-generated.cpp`, rows map to:
`{ format, width, height, depth, levels, samples, is_compressed, meta_offset, size }`

### Important symbols/configuration reflected here
- `PIPE_FORMAT_R16G16B16A16_UNORM` and `PIPE_FORMAT_R32G32B32A32_FLOAT` dominate this slice.
- `samples` values shown are mainly `2` and `4`.
- `is_compressed` toggles both behavior and expectations:
  - `0`: metadata offset often `0x0` (ignored by test)
  - `1`: explicit `meta_offset` expected and asserted
- Dimensions sweep power-of-two boundaries and near-boundaries (`...1023/1024/1025...`, `...2047/2048/2049...`, etc.), which is critical for tile/padding edge behavior.

### Dependencies and integration role
- Included directly into `static struct msaatest msaatests[]` in `test-generated.cpp`.
- `TEST(Generated, MSAA)` constructs `struct ail_layout` from each row and calls `ail_make_miptree()`.
- This data therefore regression-locks behavior in:
  - `ail_initialize_gpu_tiled`
  - `ail_initialize_compression`
  - page/tile alignment logic in `layout.c/layout.h`.

### Observed invariants/patterns in this chunk
- Size scaling is generally monotonic with width/height and doubles predictably with sample count increase (`2 -> 4`) for same other params.
- Boundary-crossing widths/heights (`N`, `N+1`) often produce noticeable jumps, consistent with POT/tile alignment logic.
- For compressed cases, `meta_offset` tracks post-color-buffer placement and grows in step with main surface allocation.
- For uncompressed entries, meta fields remain present but operationally irrelevant in assertions.

### Risks / maintenance concerns
- Extremely large static oracle: easy to silently desync if layout rules evolve but fixture regeneration is incomplete.
- Text fixture format has no self-describing header; column-order mistakes are catastrophic and hard to spot by eye.
- Boundary-heavy data is good for coverage but difficult to manually audit; accidental truncation/reordering is a realistic risk.
- This chunk only verifies **size and metadata offset**; it does **not** verify per-level offsets/strides for MSAA here.

### Study notes
- Treat this file as generated ground truth from hardware traces (per comments in test harness), not hand-maintained logic.
- When debugging MSAA regressions:
  1. Reproduce failing row in `TEST(Generated, MSAA)`.
  2. Compare computed `size_B`/`metadata_offset_B` against this table.
  3. Inspect `ail_get_block_size_B`, POT transitions, and compression allocation path in `layout.c`.
- Pay special attention to transitions at 16/32/64/128... and ±1 around powers of two, since this chunk heavily targets those cliffs.

### Chunk 3: `chunk-bfafa9c3849f-00003-of-00005`

### Chunk Notes: `sources/graphics/mesa/src/asahi/layout/tests/msaa.txt` (chunk-bfafa9c3849f-00003-of-00005)

**Purpose**
- This chunk is part of a generated MSAA golden-data table used by Asahi layout tests.
- Each row encodes expected layout outcomes for one texture configuration, so `ail_make_miptree()` results can be regression-checked.

**Important symbols / configuration (confirmed from test harness)**
- Row schema matches `struct msaatest` in `test-generated.cpp`:
  - `format, width, height, depth, levels, samples, is_compressed, meta_offset, size`
- In test execution:
  - `width/height/depth/levels/samples/format/is_compressed` are fed into `ail_layout`.
  - Expected `size_B` is always checked.
  - Expected `metadata_offset_B` is checked only when `is_compressed == true`.

**What this chunk specifically covers**
- Large sweep of `PIPE_FORMAT_R32G32B32A32_FLOAT` cases across many boundary dimensions (`...7,8,9,15,16,17,...,4095,4096,4097`) with `samples` 2/4 and `depth` 1/2.
- Later transitions into `PIPE_FORMAT_R8G8B8A8_UNORM` and continues similar boundary sweeps.
- Strong emphasis on power-of-two and `N±1` values, indicating deliberate stress of tile/page/compression thresholds.

**Observed patterns (from this chunk only)**
- `meta_offset` is `0x0` when `is_compressed == 0`; nonzero when `is_compressed == 1`.
- `size` scales predictably with MSAA/depth combinations (e.g., 4x vs 2x, depth 2 vs 1 roughly doubling in many regions).
- Clear step changes at boundary sizes (`8/16/32/.../4096/4097`), implying layout mode/packing transitions.
- For many compressed rows, `meta_offset < size` and both align to coarse granularities, consistent with a metadata region living inside total allocation.

**Dependencies and integration role**
- Primary consumer: `sources/graphics/mesa/src/asahi/layout/tests/test-generated.cpp` (`TEST(Generated, MSAA)`).
- Indirect dependency: Asahi layout engine (`layout.h` / `ail_make_miptree`) that computes `size_B` and `metadata_offset_B`.
- Repository role: golden oracle data for regression detection when layout/compression logic changes.

**Risks / maintenance concerns**
- High brittleness: small allocator/tile/compression policy changes can invalidate many rows.
- Low readability/manual auditability due to table size and density.
- Chunk is partial; local anomalies are hard to classify without neighboring chunks or generator context.
- `is_compressed` here is a layout/compression-mode flag in this test context, not necessarily file-format block compression; misreading this can cause wrong analysis.

**Study notes**
- For debugging failures, pivot on boundary rows (`N`, `N+1`) where transitions occur.
- Compare paired rows (`samples=2` vs `4`, `depth=1` vs `2`) to isolate scaling bugs vs threshold bugs.
- Use `meta_offset==0` vs nonzero splits to quickly separate compressed-path vs uncompressed-path regressions in `ail_make_miptree()`.

### Chunk 4: `chunk-bfafa9c3849f-00004-of-00005`

### `sources/graphics/mesa/src/asahi/layout/tests/msaa.txt` (CHUNK `chunk-bfafa9c3849f-00004-of-00005`)

- **Purpose**: This chunk is a large golden-data table for Asahi/Mesa MSAA layout validation, enumerating expected memory-layout outputs for many parameter combinations.
- **Visible structure**: Rows are C-style initializers with 9 fields, e.g.  
  `{ PIPE_FORMAT_R8G8B8A8_UNORM, a, b, c, d, e, f, g, h },`
- **Key symbol**: `PIPE_FORMAT_R8G8B8A8_UNORM` appears throughout this chunk, so this segment is focused on one format’s layout behavior across many geometry/sample configurations.
- **Parameter sweep pattern**:
  - Repeated values like `8, 9, 15, 16, 17, ... 4097` suggest boundary-focused test points (`2^n-1`, `2^n`, `2^n+1`).
  - Another axis repeatedly toggles `... , 2` vs `... , 4`, consistent with MSAA sample-count coverage.
  - One field is mostly `0/1`, likely a mode/flag (e.g., compression/tile-path switch), flipping at specific thresholds.
  - Last two hex fields (`g`, `h`) look like expected offsets/sizes/strides; they increase nonlinearly at alignment boundaries.
- **Important configuration behavior in this chunk**:
  - Frequent discontinuities at sizes like `65`, `129`, `257`, `513`, etc., indicating alignment/page/tile step changes.
  - Clear “threshold effects” where neighboring inputs (e.g., `64`→`65`) produce disproportionate hex-output jumps.
- **Dependencies**:
  - Consumed by an Asahi layout test harness/parser in Mesa tests (not shown in this chunk).
  - Depends on Gallium `PIPE_FORMAT_*` enums and whatever test utility maps each field to layout inputs/expected outputs.
- **Integration role**:
  - Acts as regression oracle: layout code changes are checked against this table to catch ABI/tiling/packing regressions.
  - Especially useful for edge-case validation near power-of-two boundaries.
- **Risks**:
  - High risk of silent data-entry/merge mistakes due to file size and repetitive numeric patterns.
  - Hard to review manually; subtle wrong hex values are easy to miss.
  - If layout algorithm intentionally changes, this dataset can become stale and fail broadly.
  - This chunk is partial (starts/ends mid-sequence), so field semantics cannot be fully confirmed from snippet alone.
- **Study notes / next verification steps**:
  - Locate the parser/consumer to label each column definitively.
  - Correlate `0/1` flag transitions with code paths in layout computation.
  - Spot-check boundary rows (`N-1/N/N+1`) to understand each discontinuity rule.
  - Consider generated-table provenance (script/tool) to reduce manual-maintenance risk.

### Chunk 5: `chunk-bfafa9c3849f-00005-of-00005`

## `sources/graphics/mesa/src/asahi/layout/tests/msaa.txt` (chunk `...00005-of-00005`)

### Purpose
This chunk is a dense expected-results table for Asahi/MSAA layout validation, focused on large texture extents and boundary values. It appears to encode reference outputs for `PIPE_FORMAT_R8G8B8A8_UNORM` across many dimension/sample combinations.

### Important symbols/configuration
- Repeated format symbol: `PIPE_FORMAT_R8G8B8A8_UNORM`.
- Tuple shape is consistent and likely parameterized as:
  `format, dimA, dimB, dimC, dimD, samples, flag, hexA, hexB`
  (exact field names are not visible in this chunk).
- Strong boundary testing around powers of two and `+1` cases:
  `31/32/33`, `63/64/65`, …, `4095/4096/4097`.
- MSAA coverage in this slice is mainly `2x` and `4x`.
- Final hex fields scale predictably and often double with sample count, suggesting size/offset/extent-style layout outputs.

### Dependencies
- Gallium/Mesa format enum namespace (`PIPE_FORMAT_*`).
- A test harness/parser that reads this text and compares generated layout outputs against these constants.
- Asahi layout code under test (not shown here) must produce byte-exact matches.

### Integration role
This acts as a regression oracle for layout math in extreme-size and edge-alignment scenarios. It guards against subtle breakage in tiling/stride/address calculations when dimensions cross hardware-friendly boundaries.

### Risks
- High brittleness: many magic constants with no inline semantics.
- Easy to introduce silent mistakes when editing rows manually.
- Boundary-heavy values near large hex totals increase overflow/rounding risk in generator code.
- Without column labels in-file, maintenance and review accuracy are harder.

### Study notes
- Read this chunk as pattern families, not individual rows: each dimension triplet (`N-1, N, N+1`) is tested across the same MSAA variants.
- Confirm monotonicity and doubling behavior in trailing hex values when moving `2x -> 4x`.
- Cross-reference earlier chunks or generator code to map exact column meanings before modifying expectations.
