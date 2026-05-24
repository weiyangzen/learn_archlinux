# Research: sources/desktop/gtk/gdk/cursors/vertical_text_cursor.png

Source group: `group-010469-38b1f2c36dc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `alias_cursor.png`
- **Purpose / integration role:** Generic alias/link-indicator cursor asset used when UI signals “create alias/shortcut” behavior.
- **Important symbols/config + dependencies:** Filename key `alias_cursor`; PNG `IHDR` shows 32×32 RGBA (8-bit, color type 6). Embedded `tEXt`: `Software=Inkscape`, `Author=Jakub Steiner`, DMZ-derived description/source URL. Depends on GDK cursor theme loader and external hotspot mapping.
- **Risks / study notes:** Hotspot is not visible in PNG metadata dump (likely defined elsewhere); verify click-point alignment and legal/provenance of DMZ-derived art.

### `all_resize_cursor.png`
- **Purpose / integration role:** Omni-direction resize/move-style cursor for freeform resizing.
- **Important symbols/config + dependencies:** Key `all_resize_cursor`; same 32×32 RGBA PNG structure and DMZ/Inkscape metadata pattern as above; consumed by GDK cursor-name resolution.
- **Risks / study notes:** Very likely aliased visually with `move_cursor.png` (compressed payload pattern matches); confirm whether intentional duplicate or should be symlink/alias.

### `all_scroll_cursor.png`
- **Purpose / integration role:** Omni-direction scroll/pan cursor.
- **Important symbols/config + dependencies:** Key `all_scroll_cursor`; same PNG format/embedded provenance text; loaded by cursor theme lookup.
- **Risks / study notes:** Ensure semantic distinction from `all_resize`/`move` is visually clear to avoid UX ambiguity.

### `cell_cursor.png`
- **Purpose / integration role:** Cell-selection cursor (spreadsheet/table contexts).
- **Important symbols/config + dependencies:** Key `cell_cursor`; same 32×32 RGBA and DMZ metadata footprint; bound by toolkit cursor-name mapping.
- **Risks / study notes:** Confirm hotspot precision for grid-cell targeting and contrast against varied backgrounds.

### `col_resize_cursor.png`
- **Purpose / integration role:** Column-resize cursor for horizontal divider dragging.
- **Important symbols/config + dependencies:** Key `col_resize_cursor`; shared PNG metadata pattern; integration via GDK/CSS cursor name mapping.
- **Risks / study notes:** Validate it is visually distinct from `ew_resize_cursor` (table-specific vs generic horizontal resize).

### `context_menu_cursor.png`
- **Purpose / integration role:** Context-menu affordance cursor.
- **Important symbols/config + dependencies:** Key `context_menu_cursor`; same base metadata/provenance; selected by cursor keyword mapping.
- **Risks / study notes:** Payload appears byte-identical to `dnd_ask_cursor.png` in provided dump; confirm if intentional alias or accidental duplication.

### `copy_cursor.png`
- **Purpose / integration role:** Drag-and-drop “copy” operation cursor.
- **Important symbols/config + dependencies:** Key `copy_cursor`; same PNG and provenance structure; used by DnD state switching.
- **Risks / study notes:** Verify operation badges/icons remain legible at 32px and at HiDPI scaling.

### `crosshair_cursor.png`
- **Purpose / integration role:** Precision crosshair cursor for targeting/selection.
- **Important symbols/config + dependencies:** Key `crosshair_cursor`; same metadata family; depends on cursor loader and hotspot config.
- **Risks / study notes:** Hotspot must be exact center; test in pixel-precise workflows (drawing/crop tools).

### `default_cursor.png`
- **Purpose / integration role:** Primary default arrow cursor.
- **Important symbols/config + dependencies:** Key `default_cursor`; same 32×32 RGBA + DMZ metadata; fallback cursor in theme resolution.
- **Risks / study notes:** Any hotspot or visibility issue here is high impact because this cursor is globally frequent.

### `dnd_ask_cursor.png`
- **Purpose / integration role:** Drag-and-drop “ask user” operation cursor.
- **Important symbols/config + dependencies:** Key `dnd_ask_cursor`; same metadata schema; used in DnD operation negotiation states.
- **Risks / study notes:** Dump matches `context_menu_cursor.png` content; verify whether this state should have unique iconography.

### `e_resize_cursor.png`
- **Purpose / integration role:** East-edge resize cursor (single-direction horizontal affordance).
- **Important symbols/config + dependencies:** Key `e_resize_cursor`; same PNG metadata family; mapped by directional cursor names.
- **Risks / study notes:** Confirm directional orientation is correct under RTL/localized environments if toolkit mirrors assets.

### `ew_resize_cursor.png`
- **Purpose / integration role:** Bidirectional horizontal resize cursor.
- **Important symbols/config + dependencies:** Key `ew_resize_cursor`; same format/provenance metadata; resolved via generic horizontal-resize keyword.
- **Risks / study notes:** Distinguish from `col_resize_cursor` semantics; ensure consistent use across widgets.

### `grab_cursor.png`
- **Purpose / integration role:** “Can grab” hand cursor for draggable content.
- **Important symbols/config + dependencies:** Key `grab_cursor`; same metadata structure; switched by interaction state machine.
- **Risks / study notes:** Must visually pair with `grabbing_cursor` state transition for clear feedback.

### `grabbing_cursor.png`
- **Purpose / integration role:** Active dragging/panning hand cursor.
- **Important symbols/config + dependencies:** Key `grabbing_cursor`; same format/provenance metadata; selected during pointer-down drag state.
- **Risks / study notes:** Check that `grab`→`grabbing` transition is unambiguous and hotspot doesn’t jump.

### `help_cursor.png`
- **Purpose / integration role:** Help/query cursor (typically arrow + question marker).
- **Important symbols/config + dependencies:** Key `help_cursor`; same PNG metadata family; mapped by help cursor keyword.
- **Risks / study notes:** Badge detail can blur at low scale; validate readability on both light/dark surfaces.

### `move_cursor.png`
- **Purpose / integration role:** Move cursor for reposition operations.
- **Important symbols/config + dependencies:** Key `move_cursor`; same metadata schema; used when dragging whole objects.
- **Risks / study notes:** Appears likely identical to `all_resize_cursor.png` from provided compressed stream; verify whether intended aliasing.

### `n_resize_cursor.png`
- **Purpose / integration role:** North-edge resize cursor.
- **Important symbols/config + dependencies:** Key `n_resize_cursor`; same 32×32 RGBA + DMZ text chunks; directional mapping dependency.
- **Risks / study notes:** Validate orientation/hotspot against `s_resize` and `ns_resize` variants.

### `ne_resize_cursor.png`
- **Purpose / integration role:** North-east diagonal resize cursor.
- **Important symbols/config + dependencies:** Key `ne_resize_cursor`; shared metadata template; selected by diagonal resize keyword.
- **Risks / study notes:** Confirm not confused with `nwse_resize` under scaling/anti-aliasing.

### `nesw_resize_cursor.png`
- **Purpose / integration role:** Bidirectional diagonal resize (NE↔SW).
- **Important symbols/config + dependencies:** Key `nesw_resize_cursor`; same metadata family; generic diagonal mapping.
- **Risks / study notes:** Verify consistency with single-direction `ne_resize`/`sw_resize` assets.

### `no_drop_cursor.png`
- **Purpose / integration role:** DnD “drop not permitted” cursor.
- **Important symbols/config + dependencies:** Key `no_drop_cursor`; same PNG/provenance metadata style; bound to DnD rejection state.
- **Risks / study notes:** Potential semantic overlap with `not_allowed_cursor`; ensure both are intentionally distinct in UX policy.

### `not_allowed_cursor.png`
- **Purpose / integration role:** General “operation forbidden” cursor.
- **Important symbols/config + dependencies:** Key `not_allowed_cursor`; same structural metadata footprint; mapped outside DnD-specific flows too.
- **Risks / study notes:** Clarify policy split from `no_drop`; otherwise duplicate semantics can cause inconsistent state usage.

### `ns_resize_cursor.png`
- **Purpose / integration role:** Bidirectional vertical resize cursor.
- **Important symbols/config + dependencies:** Key `ns_resize_cursor`; same shared metadata pattern; mapped for vertical splitter actions.
- **Risks / study notes:** Differentiate from `row_resize_cursor` (table-specific) in calling code.

### `nw_resize_cursor.png`
- **Purpose / integration role:** North-west diagonal resize cursor.
- **Important symbols/config + dependencies:** Key `nw_resize_cursor`; same metadata baseline; directional name-driven integration.
- **Risks / study notes:** Check symmetry and hotspot parity with `se_resize_cursor`.

### `nwse_resize_cursor.png`
- **Purpose / integration role:** Bidirectional diagonal resize (NW↔SE).
- **Important symbols/config + dependencies:** Key `nwse_resize_cursor`; same format/provenance metadata; generic diagonal resize mapping.
- **Risks / study notes:** Ensure clear distinction from `nesw_resize_cursor` at small scale.

### `pointer_cursor.png`
- **Purpose / integration role:** Link/selectable-item pointer (hand) cursor.
- **Important symbols/config + dependencies:** Key `pointer_cursor`; same PNG metadata family; heavily used in interactive controls.
- **Risks / study notes:** High UX sensitivity; verify accessibility contrast and hotspot at fingertip.

### `progress_cursor.png`
- **Purpose / integration role:** Background-busy cursor (work in progress but UI still interactive).
- **Important symbols/config + dependencies:** Key `progress_cursor`; shared metadata structure; selected for non-blocking long operations.
- **Risks / study notes:** Must remain distinguishable from `wait_cursor` to avoid misleading “blocked UI” signal.

### `row_resize_cursor.png`
- **Purpose / integration role:** Row-resize cursor for table/grid row dividers.
- **Important symbols/config + dependencies:** Key `row_resize_cursor`; same metadata template; mapped in row sizing interactions.
- **Risks / study notes:** Validate distinction from generic `ns_resize_cursor` in widget-specific contexts.

### `s_resize_cursor.png`
- **Purpose / integration role:** South-edge resize cursor.
- **Important symbols/config + dependencies:** Key `s_resize_cursor`; same RGBA32 + provenance text pattern; directional cursor mapping.
- **Risks / study notes:** Confirm orientation consistency with `n_resize` and no mirroring errors.

### `se_resize_cursor.png`
- **Purpose / integration role:** South-east diagonal resize cursor.
- **Important symbols/config + dependencies:** Key `se_resize_cursor`; same metadata family; used for corner dragging.
- **Risks / study notes:** Check diagonal slope consistency with `nw_resize`/`nwse_resize`.

### `sw_resize_cursor.png`
- **Purpose / integration role:** South-west diagonal resize cursor.
- **Important symbols/config + dependencies:** Key `sw_resize_cursor`; same shared metadata/provenance; directional mapping dependency.
- **Risks / study notes:** Validate visual contrast and avoid confusion with `nesw_resize` at low DPI.

### `text_cursor.png`
- **Purpose / integration role:** Standard text insertion (I-beam) cursor.
- **Important symbols/config + dependencies:** Key `text_cursor`; same PNG metadata style; used in editable text regions.
- **Risks / study notes:** Hotspot must align with insertion line; test in dense/zoomed text rendering.

### `vertical_text_cursor.png`
- **Purpose / integration role:** Vertical text insertion cursor for vertical writing layouts.
- **Important symbols/config + dependencies:** Key `vertical_text_cursor`; same metadata family; selected when vertical text mode is active.
- **Risks / study notes:** Likely under-tested path; validate in vertical-script editors and IME scenarios.

### `w_resize_cursor.png`
- **Purpose / integration role:** West-edge resize cursor.
- **Important symbols/config + dependencies:** Key `w_resize_cursor`; same common PNG/provenance structure; directional mapping.
- **Risks / study notes:** Ensure it mirrors `e_resize` correctly and hotspot sits on drag edge.

### `wait_cursor.png`
- **Purpose / integration role:** Blocking-busy cursor (UI waiting).
- **Important symbols/config + dependencies:** Key `wait_cursor`; same metadata profile; used for modal wait/blocked interactions.
- **Risks / study notes:** Must be clearly different from `progress_cursor`; otherwise users misread interaction availability.

### `zoom_in_cursor.png`
- **Purpose / integration role:** Zoom-in operation cursor.
- **Important symbols/config + dependencies:** Key `zoom_in_cursor`; same format/provenance metadata; invoked in zoom tools.
- **Risks / study notes:** Badge legibility (+ symbol) at 32px is critical; verify at scale factors and fractional DPI.

### `zoom_out_cursor.png`
- **Purpose / integration role:** Zoom-out operation cursor.
- **Important symbols/config + dependencies:** Key `zoom_out_cursor`; same structural metadata and DMZ provenance; paired with zoom tool states.
- **Risks / study notes:** Validate visual pair consistency with `zoom_in_cursor` and confirm minus badge remains crisp.

