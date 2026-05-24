## `sources/desktop/gtk/testsuite/reftests/label-sizing.ui` (Chunk `a6ee5f9fcaa6-00002-of-00002`)

### Purpose (from this chunk)
This tail section defines a dense matrix of `GtkLabel` sizing scenarios (rows `50`–`64`) for reftest coverage of label measurement/allocation behavior under combinations of:
- `wrap`: `True`/`False`
- `ellipsize`: `none`/`end`
- `width-chars`: `-1`, `4`, `8`, `12`
- `max-width-chars`: fixed at `12`

### Important Symbols / Configuration
- Row metadata labels: `wrapNN`, `ellipsizeNN`, `width_charsNN`, `max_width_charsNN` (e.g., `wrap60`, `ellipsize60`).
- Test container per row: `panedNN` with two sub-panes:
- `requiredNN` and `naturalNN` (each vertical `GtkPaned`)
- Child labels encode axis pairing via IDs:
- `required-requiredNN`, `required-naturalNN`, `natural-requiredNN`, `natural-naturalNN`
- Common label payload/style:
- Text `"ABCDE ABCD"`
- `xalign=0.0`
- `<attribute name="font-desc" value="Monospace">`
- Alignment pattern:
- `required*` labels use end alignment on horizontal axis
- `natural*` labels use start alignment
- Paned sizing guards:
- `shrink-start-child=0`, `shrink-end-child=0`, `resize-start-child=0`

### Dependencies
- GTK UI template parsing (`GtkBuilder`) and runtime behavior of:
- `GtkLabel` sizing logic (minimum/“required” vs natural size behavior)
- `GtkPaned` child allocation semantics
- Pango/font metrics (monospace assumption influences reproducibility)

### Integration Role
This chunk is effectively a declarative test vector table used by GTK reftests: each row encodes a specific parameter combination to catch regressions in how label width requests and final allocation react to wrapping/ellipsization constraints.

### Risks / Fragility
- High duplication: many near-identical blocks increase copy/paste drift risk.
- Implicit naming contract: harness likely depends on strict ID patterns; accidental rename can silently break mapping.
- Font sensitivity: reliance on `"Monospace"` can still vary across environments if fallback font differs.
- Partial-view limitation: this chunk ends the file; setup/context in chunk 1 may define global assumptions not visible here.

### Study Notes
- Read rows as a combinatorial grid: `NN` identifies scenario index; metadata labels describe the knob values, and `panedNN` hosts the four required/natural cross-cases.
- The progression `width-chars: -1 -> 4 -> 8 -> 12` with constant `max-width-chars=12` is the key experimental sweep in this segment.
- Rows alternate `wrap` and `ellipsize` states to isolate interactions between line breaking and truncation under the same text/font.
