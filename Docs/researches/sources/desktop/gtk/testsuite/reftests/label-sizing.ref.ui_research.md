# Research: sources/desktop/gtk/testsuite/reftests/label-sizing.ref.ui

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/testsuite/reftests/label-sizing.ref.ui`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/reftests/label-sizing.ref.ui/chunk-ad16da71e703-00001-of-00002_research.md` |
| 2 | 262144-325545 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/reftests/label-sizing.ref.ui/chunk-ad16da71e703-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ad16da71e703-00001-of-00002`

## CHUNK: `sources/desktop/gtk/testsuite/reftests/label-sizing.ref.ui` (partial, bytes 0–262144)

### Purpose
- Reference UI definition for a GTK reftest focused on `GtkLabel` size behavior.
- Encodes expected visual/layout outcomes for many combinations of:
  - `wrap` (`True`/`False`)
  - `ellipsize` (`none`/`end`)
  - `width_chars` (`-1`, `4`, `8`, `12`)
  - `max_width_chars` (`-1`, `4`, `8`, `12`)

### Important symbols and configuration
- Root widgets:
  - `GtkWindow id="window1"` with `decorated=0` (stable test rendering).
  - `GtkGrid id="grid1"` with `row_homogeneous=1`, spacing set to `1`.
- Column headers (`label2..label6`): `wrap`, `ellipsize`, `width-chars`, `max-width-chars`, `results`.
- Per-case row structure:
  - Metadata labels: `wrapN`, `ellipsizeN`, `width_charsN`, `max_width_charsN`.
  - Expected result container: `panedN`.
- Result geometry pattern:
  - `panedN` splits into `requiredN` and `naturalN` (both `GtkPaned`).
  - Each has two labels: `required-requiredN`, `required-naturalN`, `natural-requiredN`, `natural-naturalN`.
  - Most panes set `shrink-* = 0`, `resize-start-child = 0` to freeze distribution.
  - Labels use `font-desc="Monospace"` for deterministic character width.
- Expected rendered strings vary by case (`ABCDE ABCD`, `ABC…`, `…`, padded text with trailing spaces).

### Dependencies
- GTK Builder XML loader (`<interface>` format).
- GTK widgets: `GtkWindow`, `GtkGrid`, `GtkLabel`, `GtkPaned`.
- Pango text shaping/ellipsization behavior.
- Monospace font availability and consistent glyph metrics (including Unicode ellipsis `…`).

### Integration role
- Acts as a golden/reference layout in reftest infrastructure (likely image/layout comparison against a non-`.ref` test UI).
- ID naming scheme (`...N`) enables systematic case coverage and easier debugging when one case regresses.

### Risks / fragility
- Highly sensitive to font/rendering differences across environments (font fallback, DPI, hinting, backend).
- Uses translatable label properties; unintended localization could invalidate expectations if translations apply in test runs.
- Ellipsis glyph and trailing-space expectations can be backend/toolkit-version sensitive.
- Manual, very large matrix is hard to maintain and easy to desync with test logic.

### Study notes
- This chunk is incomplete (ends mid-definition around case `52`), so final row count and closing XML are not visible here.
- The file is largely a generated/repetitive matrix; best understood by grouping rows into parameter permutations rather than line-by-line reading.
- Useful debugging tactic: map failing case number `N` to (`wrapN`, `ellipsizeN`, `width_charsN`, `max_width_charsN`) and compare the corresponding four expected labels under `panedN`.

### Chunk 2: `chunk-ad16da71e703-00002-of-00002`

### `sources/desktop/gtk/testsuite/reftests/label-sizing.ref.ui` (chunk `ad16da71e703-00002-of-00002`)

- **Purpose**: This tail chunk defines expected reference UI states for GTK label sizing reftests, covering row cases `53`-`64` and ending the `<interface>`. It encodes expected rendered text/geometry outcomes, not app logic.
- **Important symbols/configuration**:
  - Repeated case metadata labels: `wrapNN`, `ellipsizeNN`, `width_charsNN`, `max_width_charsNN`.
  - Test fixture containers: `panedNN` with nested `requiredNN` and `naturalNN` `GtkPaned` nodes.
  - Four measurement anchors per case: `required-requiredNN`, `required-naturalNN`, `natural-requiredNN`, `natural-naturalNN` (alignment variants to expose required vs natural size behavior).
  - Key properties varied in this chunk: `wrap` (`True`/`False` via metadata row label), `ellipsize` (`none`/`end`), `width_chars` (`4`, `8`, `12`), fixed `max_width_chars=12`.
  - `font-desc="Monospace"` applied everywhere to stabilize character-width expectations.
  - Expected text content includes truncation forms (`ABC…`, `ABCDE A…`) and trailing-space-sensitive strings (`"ABCDE ABCD  "`).
- **Dependencies**:
  - GTK Builder XML format (`<interface>`, `<object class="GtkLabel">`, `<object class="GtkPaned">`).
  - GTK label sizing/ellipsization behavior and Unicode ellipsis rendering.
  - Reftest harness that compares this `.ref.ui` output against corresponding test UI behavior.
- **Integration role**:
  - Acts as the golden/reference artifact for label sizing regressions in GTK testsuite.
  - Row/ID naming implies tight coupling to another generated or authored test matrix (likely non-`.ref` counterpart) and screenshot/pixel comparison flow.
- **Risks**:
  - High brittleness from duplicated manual blocks; easy to introduce row/id/property drift.
  - Locale/font/rendering differences can break expectations despite monospace pinning.
  - Trailing spaces in label values are semantically important but easy to accidentally strip.
  - `translatable="yes"` on deterministic test strings could introduce avoidable i18n variability in some pipelines.
- **Study notes**:
  - This chunk specifically covers larger `width_chars` boundary cases and `ellipsize=end` expectations.
  - `shrink-*` and `resize-start-child` disabled across panes suggests intent to freeze layout dynamics for deterministic measurement.
  - Since this is chunk 2/2, file-level understanding should include earlier rows for full parameter matrix coverage.
