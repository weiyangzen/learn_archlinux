# Research: sources/desktop/gtk/testsuite/gsk/nodeparser/widgetfactory.ref.node

Source group: `group-010754-81ef83bdd6cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/gsk/nodeparser/widgetfactory.ref.node`

### Purpose
Reference (“golden”) GSK render-node tree for the GTK `widgetfactory` scene used by `gsk/nodeparser` tests. It encodes the expected parsed/serialized visual structure and styling, not imperative logic.

### Important symbols/configuration
- Core node types used throughout: `container`, `transform`, `color`, `border`, `rounded-clip`, `clip`, `opacity`, `text`, `texture`, `linear-gradient`, `color-matrix`, `inset-shadow`, `outset-shadow`.
- Layout is fully absolute/transform-driven (`translate(...)`, explicit `bounds`, `outline`, radii), so geometry is deterministic.
- Styling is Adwaita-like palette driven by explicit RGB/RGBA values (not symbolic theme names in this file).
- Icons/checkmarks/arrows/handles are embedded as `texture: url("data:image/png;base64,...")`, often recolored via `color-matrix`.
- Text nodes use fixed font specs like `"Cantarell 11"` / `"Cantarell Bold 11"` and explicit glyph strings (`"Page 1"`, `"checkbutton"`, `"radiobutton"`, etc.).
- File demonstrates many widget states in one snapshot: active/inactive, enabled/disabled, selected/unselected, different tab placements, slider/progress variants, tree/list rows.

### Dependencies
- GSK node parser/serializer grammar must understand all node primitives and numeric formats used here.
- Rendering assumptions include availability/metrics of Cantarell fonts.
- PNG decoding for embedded base64 textures.
- Stable handling of floating-point values in matrices, opacities, and transforms.

### Integration role
- Acts as a regression oracle for parser fidelity and visual-node structure stability.
- Likely compared against produced node dumps in tests to detect behavior/style/layout drift in GTK/GSK rendering or serialization code.
- Serves as a comprehensive fixture because it spans many widget archetypes and states in one file.

### Risks
- High brittleness: tiny float/rounding/layout changes can break comparisons.
- Font metric or raster differences across environments can alter text positioning.
- Any icon asset/color-matrix pipeline change will cascade into large diffs.
- Large monolithic fixture is hard to update surgically; unrelated rendering tweaks may produce noisy failures.

### Study notes
- Read as a scene graph, not UI code: parent `transform/container` blocks define spatial grouping.
- Repeated motifs map to widget patterns (entry+dropdown, check/radio sets, progress bars, tabs, list/tree headers).
- When debugging failures, diff by subtree class (e.g., all `color-matrix` icon branches) before line-by-line full-file diff.

