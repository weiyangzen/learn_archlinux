# Research: sources/desktop/gtk/testsuite/reftests/label-sizing.ui

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/testsuite/reftests/label-sizing.ui`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/reftests/label-sizing.ui/chunk-a6ee5f9fcaa6-00001-of-00002_research.md` |
| 2 | 262144-341113 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/reftests/label-sizing.ui/chunk-a6ee5f9fcaa6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a6ee5f9fcaa6-00001-of-00002`

## `sources/desktop/gtk/testsuite/reftests/label-sizing.ui` (chunk 1/2)

### Purpose
This UI file is a large declarative test matrix for `GtkLabel` sizing behavior in GTK reftests.  
It systematically varies label properties (`wrap`, `ellipsize`, `width-chars`, `max-width-chars`) and visually encodes sizing outcomes so the reftest harness can catch regressions in label measurement/allocation.

### Important symbols and configuration
- Top-level structure:
  - `GtkWindow` (`decorated=0`) -> `GtkGrid` (`row-homogeneous=1`, spacing=1).
- Header row labels define columns:
  - `wrap`, `ellipsize`, `width-chars`, `max-width-chars`, `results`.
- Per-row metadata labels follow naming pattern:
  - `wrapN`, `ellipsizeN`, `width_charsN`, `max_width_charsN`.
- Per-row result cell uses nested panes:
  - `panedN` containing `requiredN` and `naturalN`.
  - Each of those contains two labels: `*-requiredN` and `*-naturalN`.
- Probe labels use fixed text `ABCDE ABCD`, `xalign=0.0`, and `font-desc=Monospace` to stabilize character-based sizing.
- Visible matrix in this chunk covers rows `1..50` (row 50 is cut off mid-object), including combinations such as:
  - `wrap` in `{False, True}`
  - `ellipsize` in `{none, end}`
  - `width-chars` in `{-1, 4, 8, 12}` (depending on row block)
  - `max-width-chars` in `{-1, 4, 8, 12}` (partially visible for `12` block)

### Dependencies
- GTK builder XML loading (`GtkBuilder`/reftest harness).
- GTK widgets: `GtkGrid`, `GtkLabel`, `GtkPaned`, `GtkWindow`.
- Pango text layout semantics for `wrap`, `ellipsize`, and char-based width requests.
- Environment/font availability for `Monospace` impacts exact rendering.

### Integration role
This file is a reftest fixture, likely paired with a `.ref.ui`/reference image in GTK testsuite.  
It is not app UI logic; it is a regression oracle for label size negotiation (minimum/required vs natural sizing) under many property combinations.

### Risks
- High maintenance risk: massive manual repetition; easy to introduce row/index/property mismatches.
- Flakiness risk across platforms/themes/font stacks despite `Monospace`.
- `translatable="yes"` on test strings can introduce locale-dependent differences if translations are active.
- Chunk is partial (ends during row 50), so full matrix completeness cannot be confirmed from this segment alone.

### Study notes
- ID schema is consistent and meaningful; use it to map each row’s configuration to its result cell quickly.
- The test is primarily about size-request behavior, not interaction/state (no signals, controllers, or dynamic logic).
- When extending/modifying, preserve row-number alignment across all `*N` IDs and grid row indices to avoid silent test drift.

### Chunk 2: `chunk-a6ee5f9fcaa6-00002-of-00002`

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
