## `sources/desktop/gtk/testsuite/css/parser/background-shorthand.ref.css` (chunk `00001/00002`)

**Purpose**
- Reference-output CSS fixture for GTK CSS parser tests around `background` shorthand expansion.
- This chunk enumerates many selectors (`a`, `b`, …, `ar`, then truncated `br`) with expected longhand decomposition.

**Important symbols / configuration**
- Each rule expands into the same longhands:
  - `background-clip`
  - `background-color`
  - `background-image`
  - `background-origin`
  - `background-position`
  - `background-repeat`
  - `background-size`
- Value space is broad and combinatorial:
  - Colors: `initial`, `currentcolor`, `rgb(...)`, `rgba(...)`, symbolic `@home`.
  - Images: `none`, `linear-gradient(...)`.
  - Layering: many comma-separated background layers with mixed per-layer values.
  - Sizing/positioning cases: `auto`, `cover`, `10%`, `5px bottom`, `center`, `left top`.
- Repeated `/* FIXME */` markers annotate known expected/actual gaps or intentionally preserved quirks.

**Dependencies**
- Depends on GTK CSS grammar/features (not plain web CSS), notably symbolic color token `@home`.
- Intended to pair with parser test inputs and a harness that compares parser output to this `.ref.css` text.

**Integration role**
- Acts as golden/reference data for regression testing parser normalization of `background` shorthand into longhands.
- High-density matrix of layer combinations helps catch subtle parsing/defaulting/order bugs across background sub-properties.

**Risks**
- Very large, hand-unfriendly fixture; high maintenance risk and merge-conflict risk.
- `/* FIXME */` entries can mask real regressions if not tracked/justified.
- Any serializer formatting/order change in parser output can cause broad test churn.
- Chunk is partial (ends mid-rule at `br { ba`), so full-file conclusions require chunk `00002/00002`.

**Study notes**
- Treat this as generated/normalized expectation data, not authored style logic.
- For parser debugging, inspect one selector at a time and compare layer index alignment across all seven longhands.
- Prioritize selectors with `/* FIXME */` and multi-layer mixes (`none` + gradient + mixed origins/clips), as these are likely edge-case hotspots.
