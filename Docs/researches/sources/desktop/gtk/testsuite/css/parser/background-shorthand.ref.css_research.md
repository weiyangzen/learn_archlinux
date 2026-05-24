# Research: sources/desktop/gtk/testsuite/css/parser/background-shorthand.ref.css

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/testsuite/css/parser/background-shorthand.ref.css`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/css/parser/background-shorthand.ref.css/chunk-9f46449bc7cd-00001-of-00002_research.md` |
| 2 | 262144-393943 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/css/parser/background-shorthand.ref.css/chunk-9f46449bc7cd-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9f46449bc7cd-00001-of-00002`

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

### Chunk 2: `chunk-9f46449bc7cd-00002-of-00002`

## `sources/desktop/gtk/testsuite/css/parser/background-shorthand.ref.css` (chunk `00002/00002`)

- **Purpose:** This chunk is a large golden-reference dataset for GTK CSS parser tests, showing expected longhand expansion of `background` shorthand across many generated selectors (`cr` … `zz`).
- **Important symbols/configuration:** Repeated longhands are `background-clip`, `background-color`, `background-image`, `background-origin`, `background-position`, `background-repeat`, `background-size`. Values stress parser normalization: `initial`, `currentcolor`, `@home`, `rgb(...)`, `rgba(...)`, `linear-gradient(...)`, `none`, plus mixed layer lists and edge forms like `5px bottom`, `10%`, `cover`, `round no-repeat`.
- **Pattern in this chunk:** Each selector defines multi-layer backgrounds with comma-separated lists; many entries include `/* FIXME */` next to `none`, marking known imperfect/placeholder expectations in the reference.
- **Dependencies:** Depends on GTK CSS value grammar and test harness behavior that compares parser output to this canonical `.ref.css` text. Likely paired with a non-`.ref.css` input fixture (inference from naming convention).
- **Integration role:** Acts as a regression oracle for shorthand parsing/canonicalization, especially list-layer alignment and default propagation across background subproperties.
- **Risks:** High maintenance and review difficulty due file size and generated density; easy to miss semantic regressions in manual edits; `/* FIXME */` markers may mask real parser discrepancies; positional/list-length mismatches can silently invalidate test intent.
- **Study notes:** Focus on layer-count consistency across the six/seven background longhands per selector, how defaults are filled (`auto`, `repeat`, `left top`/`center`), and where `origin`/`clip` intentionally diverge. Also note this chunk begins mid-line (`ckground-color`), confirming it is a partial byte-sliced view, not a full-file parse context.
