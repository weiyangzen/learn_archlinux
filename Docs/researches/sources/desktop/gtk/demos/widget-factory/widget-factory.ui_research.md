# Research: sources/desktop/gtk/demos/widget-factory/widget-factory.ui

Source group: `group-010405-ff2fbc9c35cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/demos/widget-factory/widget-factory.ui`

### Purpose
GTK Builder XML defining the full UI for the Widget Factory demo app: menus, data models, window layout, 3-page stack navigation, many widget variants, dialogs/popovers, and demo interaction hooks.

### Important symbols/configuration
- Top-level window: `GtkApplicationWindow` id `window`, title `GTK Widget Factory`.
- Main navigation: `toplevel_stack` (`GtkStack`) + `GtkStackSwitcher` in header bar.
- Menu models:
  - `gear_menu_model`, `dinner_menu`, `new_style_menu_model`, `new_style_context_menu_model`, `menu_bar_model`.
  - Heavy use of `app.*` and `win.*` actions, with targets and `display-hint` metadata (`horizontal-buttons`, `circular-buttons`, `inline-buttons`).
- Shared data models:
  - `GtkListStore`: `liststore1`, `iconsmodel`, `lrmodel`.
  - `GtkTreeStore`: `charlemodel`.
  - `GtkTextBuffer`: `textbuffer1`, `textbuffer2`; tag table `tags`.
  - `GtkAdjustment`: `adjustment1/2/3`, `pg_adjustment/2`.
- Notable custom/extended object usage:
  - `MyTextView` (non-standard class, must be registered in code).
  - `GtkSvg` paintables with resource paths under `/org/gtk/WidgetFactory4/icons/...`.
- Dialog/popover assets:
  - `info_dialog`, `action_dialog`, `preference_dialog`, `selection_dialog`.
  - `open_popover`, `notebook_info_popover*`.
- Size consistency helpers:
  - Two `GtkSizeGroup` objects (rows, paned frames).

### Dependencies
- Runtime action map must define many `app.*` / `win.*` actions referenced by menu items and buttons.
- Signal handlers expected in code:
  - Examples: `transition_speed_changed`, `on_entry_icon_release`, `on_picture_drag_prepare`, `on_picture_drop`, `on_scale_button_value_changed`, `on_page_combo_changed`, `on_range_from_changed`, `on_range_to_changed`, `tab_close_cb`, `age_entry_changed`, `validate_more_details`, `mode_switch_state_set`, etc.
- Resource bundle dependency for icons/SVG paintables (`resource:///...` and `/org/gtk/...`).
- GTK4 builder/parser compatibility (uses GTK4 widgets/properties like `GtkPopoverMenuBar`, `GtkPasswordEntry`, `GtkColorChooserWidget`, `GtkStackPage`).

### Integration role
Central declarative UI contract for the demo: code-behind should primarily bind actions, connect signals, populate models (`charlemodel`, list/flow data), and drive dynamic behaviors (searchbar/infobar toggles, OSD overlay, print/page range logic, dialog flows).

### Risks
- High coupling: typo/mismatch in action names, handler names, or object IDs can silently disable features.
- Large monolithic UI file is hard to diff/review; small edits can cause broad regressions.
- Custom class/resource dependencies (`MyTextView`, `GtkSvg` resources) can fail at runtime if not registered/packaged.
- Accessibility and i18n consistency risk due to scale of mixed translatable/non-translatable labels.

### Study notes
- Treat this file as a widget coverage matrix, not a product screen.
- For maintenance, trace by namespaces:
  - `app.*` vs `win.*` actions,
  - page-local IDs (`page1/page2/page3`),
  - data-model IDs shared across widgets.
- When debugging behavior, start from signal/action references in XML and confirm corresponding code registration first.

