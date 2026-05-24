## `sources/base-system/glibc/math/auto-libm-test-out-hypot` (chunk `00002/00006`)

### Purpose
This chunk is a generated **expected-results table** for `hypot`, not implementation code. It enumerates oracle outputs across rounding modes and floating formats for many nearby input encodings (especially around `0.7` / `12.4` and sign/order permutations).

### Important symbols / configuration visible
- Function under test: `hypot`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Record shape:
  - `= hypot <rounding> <format> <x> <y> : <expected-hex> : inexact-ok`
- Status flag seen everywhere in this chunk: `inexact-ok` (inexact result expected/accepted)

### Dependencies and integration role
- Depends on a libm test harness that:
  - parses these lines,
  - sets the requested rounding mode,
  - evaluates `hypot` in the requested format/ABI,
  - compares exact hex results.
- Integrates as a regression oracle for cross-arch/libm correctness (especially long-double format differences).

### Risks / caveats
- **Architecture sensitivity:** `intel96`/`m68k96`/`ibm128` expected values differ by format; wrong target mapping will cause false failures.
- **Rounding fragility:** many cases differ by 1 ulp between modes; any rounding-control bug is exposed.
- **High-volume near-duplicate data:** hard to review manually; easier to miss true anomalies.
- **Chunk boundary truncation:** this chunk ends mid-record (`...0xc.6b743c0b0375e6a1873f7`), so local parsing requires concatenation with adjacent chunks.

### Study notes
- The dataset explicitly checks:
  - sign invariance (`hypot(-x,-y)`),
  - argument commutativity (`hypot(12.4,0.7)` vs `hypot(0.7,12.4)`),
  - sensitivity to nearby representable literals (`...6666`, `...66667`, etc.).
- Practical reading strategy: validate by tuple key  
  `(<x>, <y>, rounding, format)` and compare against the hex oracle; ignore decimal intuition.
