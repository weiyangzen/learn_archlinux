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
