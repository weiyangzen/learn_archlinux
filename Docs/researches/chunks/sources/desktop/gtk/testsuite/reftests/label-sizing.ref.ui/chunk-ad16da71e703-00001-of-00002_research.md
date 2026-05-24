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
