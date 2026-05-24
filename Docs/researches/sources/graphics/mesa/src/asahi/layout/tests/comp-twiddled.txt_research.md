# Research: sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt/chunk-1b8cc1911d11-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt/chunk-1b8cc1911d11-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt/chunk-1b8cc1911d11-00003-of-00004_research.md` |
| 4 | 786432-812011 | `Docs/researches/chunks/sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt/chunk-1b8cc1911d11-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1b8cc1911d11-00001-of-00004`

## `sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt` (chunk `chunk-1b8cc1911d11-00001-of-00004`)

### Purpose
This chunk is a large golden-data table for Asahi layout tests, listing expected numeric outcomes for many texture/surface configurations under a “twiddled” (tiled/swizzled) layout path.

### Important symbols and configuration seen
- Repeated tuple shape:
  - `{ PIPE_FORMAT_..., <dim1>, <dim2>, <p4>, <p5>, <hex_expected> }`
- Formats present in this chunk:
  - `PIPE_FORMAT_R16G16B16A16_UNORM`
  - `PIPE_FORMAT_R8G8B8A8_UNORM`
- Dimensions sweep broadly (roughly `16..256`, usually step `8`).
- The last field is expected output in hex (`0x...`), increasing nonlinearly with size/params.
- Parameters `p4/p5` vary (examples: `(1,1)`, `(1,5..9)`, `(2,1)`, … `(8,1)`), indicating coverage across additional layout-affecting axes (likely levels/layers/samples-like knobs, but exact semantics are not visible in this chunk alone).

### Dependencies
- Depends on Gallium/Mesa pipe format enums (`PIPE_FORMAT_*`).
- Consumed by the Asahi layout test harness/parser for comparison against computed layout results.

### Integration role
- Acts as a reference oracle: the test framework computes layout metadata and compares against these expected hex values.
- Provides high combinational coverage for regression detection when layout math, tiling rules, or format handling changes.

### Risks and maintenance concerns
- Very high-volume static data is hard to review manually; accidental edit noise is likely.
- If hand-edited, a single shifted/mistyped hex value can produce opaque failures.
- Without adjacent generator/docs, tuple field semantics are easy to misinterpret.
- Chunk is partial (1/4) and ends mid-sequence, so full invariants/pattern boundaries are not all visible here.

### Study notes
- Treat this file as generated/golden test data rather than hand-authored logic.
- To understand semantics of tuple fields, inspect:
  - the parser/consumer in Asahi layout tests,
  - any generator script for `comp-twiddled.txt`,
  - neighboring fixtures (for other layout modes) to map field meaning by contrast.
- Useful quick check pattern from this chunk: same dimensions with different `p4/p5` produce distinct expected hex outputs, confirming those parameters materially affect computed layout size/offset.

### Chunk 2: `chunk-1b8cc1911d11-00002-of-00004`

### `sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt` (chunk `chunk-1b8cc1911d11-00002-of-00004`)

- **Purpose**: This chunk is a large golden-data table for twiddled layout tests. Each row maps a format + dimension/config tuple to a hex expected value (likely computed layout metadata such as offset/size/stride-related result).

- **Important symbols/configuration**:
  - Formats present heavily in this chunk: `PIPE_FORMAT_R8G8B8A8_UNORM`, `PIPE_FORMAT_R8G8_UNORM`, `PIPE_FORMAT_R8_UNORM`, `PIPE_FORMAT_S8_UINT`.
  - Row shape is consistently 6 fields: `{ format, x, y, p4, p5, 0x... }`.
  - `x/y` include many boundary-focused values: exact powers of two and `±1` cases (`31/32/33`, `63/64/65`, …, `4095/4096/4097`).
  - `p5` grows like a level/exponent class (`5..13`), and `p4` varies (often `1..4` or `1..2`) depending on format block.

- **Dependencies**:
  - Depends on Gallium format enums (`PIPE_FORMAT_*` naming).
  - Consumed by Asahi layout test infrastructure (path indicates `layout/tests`; this file is data, not logic).

- **Integration role**:
  - Acts as regression oracle for layout/addressing behavior across many formats and edge dimensions.
  - Guards correctness around twiddled-layout boundary transitions and NPOT-to-POT rounding behavior.

- **Risks / quality concerns**:
  - Extremely large hand-maintained table is error-prone and hard to review.
  - Duplicate-looking rows appear (e.g., repeated tuples around `256x256` in earlier part), which may be intentional but are easy to desync.
  - Meaning of columns is implicit; without schema comments/parsing code, misinterpretation risk is high.

- **Study notes**:
  - Verify semantics of columns `p4/p5` in the parser/generator before editing.
  - Check monotonic and boundary-jump behavior of final hex values per format block.
  - Compare scaling across formats (`R8` vs `R8G8` vs `R8G8B8A8`) to confirm expected byte/block proportionality.
  - Prefer regenerating from source-of-truth generator rather than manual edits.

### Chunk 3: `chunk-1b8cc1911d11-00003-of-00004`

### `sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt` (chunk `00003/00004`)

- **Purpose**
  - This chunk is a large golden-data table for Asahi layout tests, enumerating expected packed/twiddled layout results for many texture-like parameter combinations.
  - It acts as a regression oracle: test code can recompute layout and compare against these fixed expected hex values.

- **Important symbols / configuration seen**
  - Dominant format in first part: `PIPE_FORMAT_S8_UINT`.
  - Then transitions into `PIPE_FORMAT_Z32_FLOAT`.
  - Repeated tuple shape:  
    `{ PIPE_FORMAT_..., a, b, c, d, 0x... }`
  - `a`/`b` sweep around boundary values (16, 17, 31, 32, 33, …, 4095, 4096, 4097), suggesting deliberate power-of-two and off-by-one coverage.
  - `c` is mostly `1` or `2`; `d` grows with size (`5`..`13` in this chunk), likely a level/stride/tiling-related parameter.

- **Dependencies**
  - Depends on Gallium/Mesa format enums (`PIPE_FORMAT_*`).
  - Depends on test harness logic that parses/compares this table against computed layout results.
  - Implicit dependency on the Asahi layout algorithm version used when this data was generated.

- **Integration role**
  - Provides expected outputs for cross-format/layout correctness checks in `asahi/layout/tests`.
  - Covers stress points where layout math commonly breaks: exact powers-of-two and adjacent sizes.

- **Risks**
  - Very high maintenance burden: manual edits are error-prone due to scale.
  - Column semantics are not visible in this chunk; misinterpreting fields can cause incorrect updates.
  - If layout logic changes and table regeneration is partial/inconsistent, tests may fail noisily without clear root cause.
  - Large static fixtures can hide systemic errors if generator bugs are baked into the oracle.

- **Study notes**
  - Confirm tuple field meanings from file header or generating script before any modification.
  - Treat this as generated data unless proven otherwise; prefer regeneration over hand-editing.
  - Boundary-pattern checks to verify consistency:
    - `2^n - 1`, `2^n`, `2^n + 1` transitions
    - format switch behavior (`S8` vs `Z32`)
    - monotonicity/step changes in final hex values across `d` and size jumps.

### Chunk 4: `chunk-1b8cc1911d11-00004-of-00004`

### `sources/graphics/mesa/src/asahi/layout/tests/comp-twiddled.txt` (chunk `...00004-of-00004`)

- **Purpose**
  - This chunk is a large golden-data table of layout expectations for `PIPE_FORMAT_Z32_FLOAT` in “comp-twiddled” tests.
  - It enumerates many edge-case geometry combinations (notably around powers of two: `2048/2049`, `4095/4096/4097`) to catch boundary/alignment behavior.

- **Important symbols / configuration visible here**
  - Repeated tuple shape:  
    `{ PIPE_FORMAT_Z32_FLOAT, <dimA>, <dimB>, <p4>, <p5>, <hex> }`
  - `PIPE_FORMAT_Z32_FLOAT` is the only format in this chunk.
  - `<p4>` alternates between `1` and `2` (likely a mode/count axis such as samples/layers; exact meaning not shown in this chunk).
  - `<p5>` is mostly `12` or `13` in this region (with some `1`), suggesting an encoded layout level/parameter that changes at large dimension thresholds.
  - Final hex value monotonically scales with dimension/mode changes and appears to be expected computed output (size/offset/footprint-like).

- **Dependencies**
  - Depends on Gallium/Mesa format enum naming (`PIPE_FORMAT_Z32_FLOAT`).
  - Depends on the test harness/parser for `comp-twiddled.txt` (not shown here) to interpret tuple fields and compare against computed layout results.

- **Integration role**
  - Serves as regression oracle data for Asahi layout logic, especially for depth format tiling/twiddling at size boundaries.
  - Likely used in CI/unit tests to ensure layout algorithm changes do not silently alter hardware-facing memory layout expectations.

- **Risks**
  - High maintenance burden: very large literal tables are easy to desync from algorithm updates.
  - Field semantics are opaque in plain text; accidental column swaps/edits are hard to detect by inspection.
  - Boundary-heavy data is strong for thresholds but may still miss other axes if not covered elsewhere (other formats/mips/modes).

- **Study notes**
  - Strong emphasis on threshold transitions (`N`, `N+1`) around powers of two, indicating this file targets rounding/tile-granularity bugs.
  - Repeated blocks for nearby dimensions make it useful for diffing behavior when only one axis changes.
  - If investigating failures, first map tuple columns to harness variable names, then inspect failing cases near `2049`, `4096`, and `4097` where parameter `12 -> 13` transitions appear.
