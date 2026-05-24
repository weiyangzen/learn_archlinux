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
