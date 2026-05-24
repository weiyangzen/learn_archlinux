# Research: sources/desktop/gtk/gtk/inspector/baselineoverlay.h

Source group: `group-010596-c6d7786eac57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/inspector/a11y.c`
- **Purpose:** Implements the Inspector “Accessibility” panel widget (`GtkInspectorA11y`) and a row model (`AccessibleAttribute`) for state/property/relation display.
- **Important symbols/config:** `AccessibleAttribute` GObject with props (`kind`, `attribute`, `name`, `is-default`, `value`); update pipeline (`refresh_all`, `update_*` helpers); template callbacks (`setup_cell_cb`, `bind_name_cb`, `bind_value_cb`).
- **Dependencies:** GTK accessibility internals (`GtkATContext`, `GtkAccessibleValue`, AT-SPI context on Unix), list-model stack (`GListStore`, `GtkFilterListModel`, `GtkColumnView`).
- **Integration role:** Bound to `a11y.ui`; `gtk_inspector_a11y_set_object()` wires current inspected object, realizes AT context, and reacts to `"state-change"` to refresh view.
- **Risks:** Uses private GTK APIs; Linux-only object path behavior; frequent full rebuild of attribute model on updates may be relatively expensive.
- **Study notes:** Good example of mapping enum spaces (`STATE/PROPERTY/RELATION`) into uniform row objects and filtering out defaults for inspector clarity.

## `sources/desktop/gtk/gtk/inspector/a11y.h`
- **Purpose:** Public-ish internal header declaring `GtkInspectorA11y` type and setter.
- **Important symbols/config:** `GTK_TYPE_INSPECTOR_A11Y`, cast/check macros, `gtk_inspector_a11y_set_object()`.
- **Dependencies:** `GtkWidget`-based inspector component.
- **Integration role:** Contract used by inspector window/stack pages.
- **Risks:** Old-style macros rather than `G_DECLARE_*`; maintainers must keep in sync with C impl.
- **Study notes:** Minimal API surface: only type + object binding.

## `sources/desktop/gtk/gtk/inspector/a11y.ui`
- **Purpose:** UI template for accessibility panel.
- **Important symbols/config:** Grid rows for role/name/description/bounds/path/interface; `GtkColumnView` with two columns (`Attribute`, `Value`) using signal factories.
- **Dependencies:** Template callback names must match `a11y.c`.
- **Integration role:** Declares child IDs bound in class init (`role`, `name`, `attributes`, etc.).
- **Risks:** If callback IDs drift from C, panel breaks at runtime.
- **Study notes:** Uses accessibility relations (`labelled-by`) internally, which is fitting for inspector of a11y.

## `sources/desktop/gtk/gtk/inspector/a11yoverlay.c`
- **Purpose:** Overlay that highlights widgets with accessibility issues/recommendations.
- **Important symbols/config:** `check_accessibility_errors()` severity engine; static policy tables (`required_attributes`, `required_context`); drawing hints with semi-transparent colors.
- **Dependencies:** `GtkInspectorOverlay`, AT context/private accessibility APIs, widget tree traversal and transforms.
- **Integration role:** Snapshot-time audit overlay over inspected widget hierarchy.
- **Risks:** Policy tables are hardcoded and can lag spec changes; recursion assumes context stack integrity; frequent snapshot checks may cost CPU.
- **Study notes:** Encodes practical a11y linting rules (naming, required attrs, structural context, minimum button size).

## `sources/desktop/gtk/gtk/inspector/a11yoverlay.h`
- **Purpose:** Declares `GtkA11yOverlay` final type and constructor.
- **Important symbols/config:** `gtk_a11y_overlay_new()`.
- **Dependencies:** `GtkInspectorOverlay` base.
- **Integration role:** Instantiated by inspector overlay controls.
- **Risks:** None notable in header.
- **Study notes:** Standard `G_DECLARE_FINAL_TYPE` usage.

## `sources/desktop/gtk/gtk/inspector/action-editor.c`
- **Purpose:** Inline editor widget for activating actions and changing action state.
- **Important symbols/config:** `GtkInspectorActionEditor`; `activate_action`, `state_changed`, `update_widgets`; supports both `GActionGroup` and internal `GtkActionMuxer`.
- **Dependencies:** Variant editor widget, action APIs, box layout/orientable.
- **Integration role:** Embedded in Actions panel per row (changes column).
- **Risks:** `owner` is stored non-owning; assumes lifetime managed by parent inspector model.
- **Study notes:** Clear dual-backend pattern (`GActionGroup` vs muxer) repeated across inspector action tooling.

## `sources/desktop/gtk/gtk/inspector/action-editor.h`
- **Purpose:** Type/macros and API for action editor widget.
- **Important symbols/config:** `gtk_inspector_action_editor_set()` and `..._update()`.
- **Dependencies:** `GtkWidget`.
- **Integration role:** Used by list-item factory in `actions.c`.
- **Risks:** Macro-heavy legacy declaration style.
- **Study notes:** API is intentionally tiny; state derived from owner/name.

## `sources/desktop/gtk/gtk/inspector/action-holder.c`
- **Purpose:** Small model object pairing action owner + action name; emits `"changed"` for row updates.
- **Important symbols/config:** `ActionHolder`, `action_holder_changed()`, custom signal registration.
- **Dependencies:** GObject only.
- **Integration role:** Row item type in Actions list store.
- **Risks:** `finalize` unrefs `owner` unconditionally (assumes always non-NULL from constructor).
- **Study notes:** Decouples UI row updates from backend observer callbacks.

## `sources/desktop/gtk/gtk/inspector/action-holder.h`
- **Purpose:** Declares `ActionHolder` and accessors.
- **Important symbols/config:** `action_holder_new/get_owner/get_name/changed`.
- **Dependencies:** `<gtk/gtk.h>` for GObject types.
- **Integration role:** Shared by `actions.c`.
- **Risks:** No property system; direct constructor-only initialization.
- **Study notes:** Lean data carrier with explicit signal trigger.

## `sources/desktop/gtk/gtk/inspector/actions.c`
- **Purpose:** Implements Inspector Actions page listing actions, state, parameter type, enabled flag, and inline editor.
- **Important symbols/config:** `GtkInspectorActions`; list model pipeline (`GListStore` → `GtkSortListModel` → `GtkColumnView`); observer interface impl for muxer updates.
- **Dependencies:** `ActionHolder`, `GtkInspectorActionEditor`, `GtkActionMuxer` private APIs, action observer/observable internals.
- **Integration role:** Binds inspected object (`GtkApplication` or widget muxer), connects change notifications, refresh button support.
- **Risks:** Relies on private action muxer APIs; observer `action_added/removed` no-op so dynamic action set mutations may require reload to reflect.
- **Study notes:** Good example of cell-specific bind/unbind signal hygiene for row lifetime management.

## `sources/desktop/gtk/gtk/inspector/actions.h`
- **Purpose:** Declares inspector actions panel type and `set_object`.
- **Important symbols/config:** `gtk_inspector_actions_set_object()`.
- **Dependencies:** `GtkWidget`-based type.
- **Integration role:** Inspector window uses it when selection changes.
- **Risks:** None notable.
- **Study notes:** Single-operation API mirrors other inspector subpanels.

## `sources/desktop/gtk/gtk/inspector/actions.ui`
- **Purpose:** UI template for Actions panel column view.
- **Important symbols/config:** Columns: `Name`, `Enabled`, `Parameter Type`, `State`, `changes`; factory signals map to C callbacks.
- **Dependencies:** Requires callback names in `actions.c`.
- **Integration role:** Structural definition for bound children (`swin`, `list`, `name` column).
- **Risks:** Runtime template/callback mismatch risk.
- **Study notes:** “changes” column is expansion area for embedded editor widget.

## `sources/desktop/gtk/gtk/inspector/actions.ui.h`
- **Purpose:** Translation marker strings for Actions UI.
- **Important symbols/config:** `N_("Prefix")`, `N_("Name")`, etc.
- **Dependencies:** gettext extraction flow.
- **Integration role:** Ensures strings are in translation catalogs even when not directly in XML/C usage paths.
- **Risks:** Stale markers can diverge from actual UI.
- **Study notes:** Pure i18n artifact.

## `sources/desktop/gtk/gtk/inspector/baselineoverlay.c`
- **Purpose:** Overlay drawing red 1px lines at each mapped widget baseline.
- **Important symbols/config:** Recursive traversal with transform propagation; overflow hidden clipping support.
- **Dependencies:** `GtkInspectorOverlay`, CSS box internals, snapshot API.
- **Integration role:** Visual debug tool for text/baseline layout.
- **Risks:** Traversal + clipping per snapshot can be expensive on deep trees.
- **Study notes:** Demonstrates correct child transform handling via `gtk_widget_compute_transform`.

## `sources/desktop/gtk/gtk/inspector/baselineoverlay.h`
- **Purpose:** Declares baseline overlay type and constructor.
- **Important symbols/config:** `gtk_baseline_overlay_new()`.
- **Dependencies:** Inspector overlay base class.
- **Integration role:** Created by inspector overlay toggles.
- **Risks:** None notable.
- **Study notes:** Minimal final-type header.

## `sources/desktop/gtk/gtk/inspector/clipboard.c`
- **Purpose:** Implements Clipboard/Primary/DnD inspector page to inspect advertised formats and load payload previews.
- **Important symbols/config:** Async loaders for GType and MIME (`load_gtype`, `load_mime_type` + finish callbacks); dynamic row builder `add_content_type_row`.
- **Dependencies:** GDK clipboard/drop async APIs, `GtkDataViewer`, listbox UI, drop controllers.
- **Integration role:** Bound to display via `gtk_inspector_clipboard_set_display()`, reacts to clipboard notify signals and drag-enter events.
- **Risks:** Many async paths; relies on viewer object data `"data-source"` correctness; DnD weak-ref cleanup required for stale drops.
- **Study notes:** Good pattern for unified clipboard/drop backend handling with shared load callbacks.

## `sources/desktop/gtk/gtk/inspector/clipboard.h`
- **Purpose:** Declares clipboard inspector type and display setter.
- **Important symbols/config:** `gtk_inspector_clipboard_set_display()`.
- **Dependencies:** `GdkDisplay`.
- **Integration role:** Inspector window injects current display.
- **Risks:** Caller must manage repeated set/unset sequencing; implementation handles disconnection.
- **Study notes:** Thin API, all behavior is in template + C internals.

## `sources/desktop/gtk/gtk/inspector/clipboard.ui`
- **Purpose:** UI template for clipboard inspector.
- **Important symbols/config:** Three boxed rich list sections: drag-and-drop, clipboard, primary; `GtkDropControllerMotion` signal to `on_drop_enter`.
- **Dependencies:** IDs bound in `clipboard.c`.
- **Integration role:** Host for dynamically inserted content-type rows.
- **Risks:** UX depends on hover behavior for DnD rows; may be non-obvious without “Hover to load” label.
- **Study notes:** Static first row in each list acts as header/info row; code removes additional rows only.

## `sources/desktop/gtk/gtk/inspector/controllers.c`
- **Purpose:** Inspector panel that lists event controllers attached to a widget.
- **Important symbols/config:** `GtkColumnView` setup in code; sortable by propagation phase + tree ancestry via `compare_controllers`; row activation pushes controller object in inspector.
- **Dependencies:** widget controller observation API, custom sorter, inspector window navigation.
- **Integration role:** Shows controller type/name/phase/limit for selected widget.
- **Risks:** Sorting heuristic depends on ancestry assumptions; only works when inspected object is `GtkWidget`.
- **Study notes:** Clean example of code-built view (no .ui template) with explicit factories.

## `sources/desktop/gtk/gtk/inspector/controllers.h`
- **Purpose:** Declares controllers panel and `set_object`.
- **Important symbols/config:** `gtk_inspector_controllers_set_object()`.
- **Dependencies:** `GtkWidget`.
- **Integration role:** Inspector switches page visibility based on object type.
- **Risks:** None notable.
- **Study notes:** Uses modern `G_DECLARE_FINAL_TYPE`.

## `sources/desktop/gtk/gtk/inspector/css-editor.c`
- **Purpose:** Live CSS editor for inspector: apply app-wide custom CSS, show parse diagnostics, autosave, and save-to-file.
- **Important symbols/config:** `GtkInspectorCssEditorPrivate`; provider lifecycle (`create_provider`/`destroy_provider`); debounce (`g_timeout_add(100)`); parsing-error tagging and tooltip diagnostics.
- **Dependencies:** `GtkCssProvider`, text buffer/tags, file dialog/alert dialog, display style-provider APIs, settings notifications for color scheme/contrast/reduced-motion.
- **Integration role:** Injects provider into display and updates it on text changes; inspector tool for runtime theming/debugging.
- **Risks:** `set_display` assumes non-NULL display and does not remove previous provider before reassignment; autosave writes to cache unconditionally.
- **Study notes:** Strong reference implementation of CSS parse error localization via `GtkCssSection` → text iter ranges.

## `sources/desktop/gtk/gtk/inspector/css-editor.h`
- **Purpose:** Declares CSS editor widget type and display setter.
- **Important symbols/config:** legacy instance/class structs with private pointer.
- **Dependencies:** `GtkBox`.
- **Integration role:** Used by inspector window CSS tab.
- **Risks:** Legacy macro style is verbose and easier to drift.
- **Study notes:** API only exposes display binding.

## `sources/desktop/gtk/gtk/inspector/css-editor.ui`
- **Purpose:** UI template for CSS editor toolbar + text view and text tags.
- **Important symbols/config:** tags (`warning`, `deprecation`, `error`), controls (`enable_switch`, `save_button`, deprecations toggle, dropdowns), callbacks (`text_changed`, `query_tooltip_cb`, etc.).
- **Dependencies:** callback names and private child bindings in `css-editor.c`.
- **Integration role:** Declarative shell for editor behavior.
- **Risks:** Typo ID `deprections_button` is harmless but maintenance-noisy.
- **Study notes:** Dropdown selections map numerically to enum offsets in C (`selected + 1` for some enums).

## `sources/desktop/gtk/gtk/inspector/css-editor.ui.h`
- **Purpose:** i18n extraction markers for CSS editor strings.
- **Important symbols/config:** `N_("Disable this custom CSS")`, `N_("Save the current CSS")`.
- **Dependencies:** gettext tooling.
- **Integration role:** Translation completeness support.
- **Risks:** Marker text may diverge from live tooltips.
- **Study notes:** Pure translation artifact.

## `sources/desktop/gtk/gtk/inspector/css-node-tree.c`
- **Purpose:** Inspector panel to browse/edit CSS node tree and inspect resolved style properties + source locations.
- **Important symbols/config:** local `CssProperty` model; tree model (`GtkTreeListModel`) for node hierarchy; editable columns for node name/id/classes; style sync via `style-changed` signal.
- **Dependencies:** Many GTK CSS private APIs (`GtkCssNode`, style/value/property internals), column views, sorters.
- **Integration role:** Advanced CSS debugging/editing companion to CSS editor.
- **Risks:** Heavy reliance on private internals; dynamic signal connect/disconnect across row bind/unbind is delicate; property list rebuilds frequently.
- **Study notes:** Nice split between node tree view and computed property table, including custom properties (`--var`) extraction.

## `sources/desktop/gtk/gtk/inspector/css-node-tree.h`
- **Purpose:** Declares CSS node tree inspector widget API.
- **Important symbols/config:** `set_object`, `get_node`, `set_display`.
- **Dependencies:** private `GtkCssNode` type exposure through internal header include.
- **Integration role:** Used by inspector to target currently selected widget.
- **Risks:** Interface tied to private CSS node ABI.
- **Study notes:** Getter exposes selected node for other inspector panes.

## `sources/desktop/gtk/gtk/inspector/css-node-tree.ui`
- **Purpose:** UI template for split pane: node hierarchy and property table.
- **Important symbols/config:** `GtkPaned`, `node_tree` columns (`Name`,`ID`,`Style Classes`,`State`), `prop_tree` columns (`CSS Property`,`Value`,`Location`).
- **Dependencies:** Factories assigned in C after template load.
- **Integration role:** Visual frame for `css-node-tree.c` logic.
- **Risks:** Column order is assumed by C (`get_columns` index lookups).
- **Study notes:** Most behavior injected programmatically, template mostly structural.

## `sources/desktop/gtk/gtk/inspector/data-list.ui.h`
- **Purpose:** Translation marker file.
- **Important symbols/config:** `N_("Show data")`.
- **Dependencies:** gettext extraction.
- **Integration role:** Supports localized strings for related UI.
- **Risks:** Contextless marker can become orphaned if UI string changes.
- **Study notes:** No runtime logic.

## `sources/desktop/gtk/gtk/inspector/eventrecording.c`
- **Purpose:** Concrete recording type storing one `GdkEvent` plus propagation traces for inspector event recording tools.
- **Important symbols/config:** `GtkInspectorEventRecording`; `EventTrace` append logic in `gtk_inspector_event_recording_add_trace()`.
- **Dependencies:** `GtkInspectorRecording` base, GDK events, widget bounds/native surface transform.
- **Integration role:** Captures per-controller propagation metadata for later visualization.
- **Risks:** If `compute_bounds` fails, trace/target updates abort early; first valid trace defines target metadata.
- **Study notes:** Stores widget/controller as `GType` only (not object refs), reducing lifetime coupling.

## `sources/desktop/gtk/gtk/inspector/eventrecording.h`
- **Purpose:** Declares event recording type, trace struct, constructors/accessors.
- **Important symbols/config:** `EventTrace` fields (`phase`, `widget_type`, `bounds`, `controller_type`, `handled`).
- **Dependencies:** GDK/GSK, GTK event/controller enums/types.
- **Integration role:** Shared API for event recording producer/consumer components.
- **Risks:** Public struct layout couples callers to ABI.
- **Study notes:** Clear split between raw event getter and derived trace getters.

## `sources/desktop/gtk/gtk/inspector/focusoverlay.c`
- **Purpose:** Overlay highlights currently focused widget bounds.
- **Important symbols/config:** `gtk_focus_overlay_snapshot()` checks native/root/focus ancestry and paints semi-transparent color; `gtk_focus_overlay_set_color()`.
- **Dependencies:** `GtkInspectorOverlay`, root/native APIs, bounds computation.
- **Integration role:** Visual debug aid for focus tracking.
- **Risks:** `queue_draw` vfunc override is empty; redraw depends on external queueing behavior.
- **Study notes:** Straightforward focus resolution pipeline with safety checks.

## `sources/desktop/gtk/gtk/inspector/focusoverlay.h`
- **Purpose:** Declares focus overlay and color setter API.
- **Important symbols/config:** `gtk_focus_overlay_new()`, `gtk_focus_overlay_set_color()`.
- **Dependencies:** inspector overlay base, `GdkRGBA`.
- **Integration role:** Controlled by inspector overlay options.
- **Risks:** None notable.
- **Study notes:** Minimal, clear API.

## `sources/desktop/gtk/gtk/inspector/fpsoverlay.c`
- **Purpose:** Overlay rendering FPS text per widget/native with linger + fade behavior.
- **Important symbols/config:** `GtkFpsInfo` cache (`font`, prebuilt glyphs, `last_node`, timing); fade constants; snapshot draws text node and translucent background.
- **Dependencies:** frame clock FPS API, Pango glyph manipulation, GSK text nodes, native surface render queueing.
- **Integration role:** Performance debugging overlay in inspector.
- **Risks:** Per-widget cache invalidation tied to render node identity; repeated tick callbacks queue renders and may add overhead.
- **Study notes:** Interesting optimization: mutable glyph string + tabular digits avoids relayout each frame.

## `sources/desktop/gtk/gtk/inspector/fpsoverlay.h`
- **Purpose:** Declares FPS overlay final type and constructor.
- **Important symbols/config:** `gtk_fps_overlay_new()`.
- **Dependencies:** inspector overlay framework.
- **Integration role:** Instantiated by inspector for FPS visualization.
- **Risks:** None notable.
- **Study notes:** Standard overlay header pattern.

