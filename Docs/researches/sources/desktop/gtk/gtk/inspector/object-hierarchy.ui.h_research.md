# Research: sources/desktop/gtk/gtk/inspector/object-hierarchy.ui.h

Source group: `group-010598-ca9c0d69e0d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/inspector/menu.ui`
- **Purpose:** Defines `GtkInspectorMenu` UI: a vertically stacked scrolled `GtkColumnView` for menu/action inspection.
- **Important symbols/config:** `GtkTreeStore id="model"` with 5 `gchararray` columns; visible columns are `Label`, `Action`, `Target`, `Icon` (`Icon` expands).
- **Dependencies/integration:** Uses GTK template binding (`class="GtkInspectorMenu"`), likely wired by `menu.c`; style classes `data-table`/`list` align inspector table visuals.
- **Risks/study notes:** Model has 5 columns but UI exposes 4, so one column is implicit/internal; verify `menu.c` column-to-data mapping.

## `sources/desktop/gtk/gtk/inspector/menu.ui.h`
- **Purpose:** i18n extraction anchors for menu column labels.
- **Symbols:** `N_("Label")`, `N_("Action")`, `N_("Target")`, `N_("Icon")`.
- **Integration/risk:** Must stay in sync with `menu.ui`; drift causes untranslated or stale strings.

## `sources/desktop/gtk/gtk/inspector/meson.build`
- **Purpose:** Declares inspector compilation unit list (`inspector_sources`).
- **Important config:** Includes UI/tooling domains like a11y, recorder, properties, object tree, misc info, node wrapper.
- **Integration:** Central build manifest for inspector module.
- **Risk/study notes:** Any new inspector file must be listed here or it won’t compile/link.

## `sources/desktop/gtk/gtk/inspector/misc-info.c`
- **Purpose:** Implements `GtkInspectorMiscInfo`, a periodic live info panel for arbitrary inspected objects/widgets/surfaces/frame clocks/paintables.
- **Important symbols:** `gtk_inspector_misc_info_set_object()`, `update_info()` (1s timeout), `update_allocation()`, `measure_graph_measure()`, `show_surface()/show_renderer()/show_frame_clock()`, weak-ref disconnect helper.
- **Dependencies:** GTK widget internals (`gtkwidgetprivate.h`), GDK internals (`gdksurfaceprivate.h`), inspector-specific `measuregraph`, `type-info`, `window`.
- **Integration role:** Backing logic for `misc-info.ui` template; pushes related objects into inspector navigation and updates live metrics.
- **Risks/study notes:** `update_renderer()` fetches surface (`gtk_native_get_surface`) instead of renderer label source (likely bug); uses private fields (`widget->priv->direction`), so tightly coupled to GTK internals; periodic updates can be costly for complex objects.

## `sources/desktop/gtk/gtk/inspector/misc-info.h`
- **Purpose:** Public internal header for `GtkInspectorMiscInfo` type and setter API.
- **Symbols:** Type macros, `gtk_inspector_misc_info_get_type()`, `gtk_inspector_misc_info_set_object()`.
- **Integration/risk:** Minimal API surface; raw macro style (not `G_DECLARE_*`) keeps legacy consistency.

## `sources/desktop/gtk/gtk/inspector/misc-info.ui`
- **Purpose:** Large declarative template for the Misc Info panel rows and controls.
- **Important config:** Rows for address/type/refcount/state/direction/buildable ID/measure map/bounds/frame metrics/surface/renderer/paintable info; `measure_row` visibility bound to `measure_show.active`.
- **Dependencies:** `GtkInspectorMeasureGraph`, callback hooks (`measure_graph_measure`, `update_measure_picture`, `show_*`).
- **Integration role:** Template children map directly to fields bound in `misc-info.c`.
- **Risks/study notes:** High coupling to child IDs expected by `bind_template_child`; any rename breaks runtime template binding.

## `sources/desktop/gtk/gtk/inspector/misc-info.ui.h`
- **Purpose:** i18n extraction for misc-info labels.
- **Integration/risk:** Appears partially stale versus current `misc-info.ui` (older labels like “Allocated size”, “Clip area”); check translation sync pipeline.

## `sources/desktop/gtk/gtk/inspector/nodewrapper.c`
- **Purpose:** Wraps `GskRenderNode` trees for inspector usage, including child-role labeling and heatmap overlay rendering.
- **Important symbols:** `GtkInspectorNodeWrapper` object properties (`node`, `profile-node`, `draw-node`, `role`), `create_children_model()`, `render_heatmap_mask()`, `heatmap_from_mask()`, `gtk_inspector_node_wrapper_render()`.
- **Dependencies:** GSK private debug/displacement APIs, Cairo float surfaces (`CAIRO_FORMAT_RGB96F`), GDK texture conversion.
- **Integration role:** Enables render-node inspector/recorder views with profiling overlays (GPU time, offscreens, uploads).
- **Risks/study notes:** Assumes profile-child counts match render children (`g_assert`); heavy per-frame heatmap generation; relies on private APIs that can change across GTK internals.

## `sources/desktop/gtk/gtk/inspector/nodewrapper.h`
- **Purpose:** Declares wrapper type, rendering modes, and traversal/render APIs.
- **Important config:** `NodeWrapperRendering` enum must stay in sync with recorder UI dropdown.
- **Integration/risk:** Public contract for recorder/inspector render-node views; enum drift causes wrong visualization mapping.

## `sources/desktop/gtk/gtk/inspector/object-hierarchy.ui.h`
- **Purpose:** i18n anchor for the “Object Hierarchy” label.
- **Integration/risk:** Small but required for translation extraction consistency.

## `sources/desktop/gtk/gtk/inspector/object-tree.c`
- **Purpose:** Implements object hierarchy browser with dynamic child discovery, search, selection, and activation signals.
- **Important symbols:** class-function dispatch table (`object_tree_class_funcs`), `object_get_children()/object_get_parent()`, recursive `search()`, selection APIs, root model creation with toplevel filtering.
- **Dependencies:** Many GTK models/views (including deprecated tree/cell APIs), `GtkTreeListModel`, `GtkColumnView`, search bar/key controller integration.
- **Integration role:** Core navigation pane of inspector; drives object selection events consumed by other panes.
- **Risks/study notes:** `gtk_inspector_object_tree_get_selected()` unrefs object before returning (ownership/lifetime hazard); `object_tree_text_tag_table_get_children()` builds a store but returns `NULL` (likely bug); large legacy/deprecated surface area increases maintenance risk.

## `sources/desktop/gtk/gtk/inspector/object-tree.h`
- **Purpose:** Type/signal/API declarations for object tree widget.
- **Symbols:** select/activate/get-selected/set-display APIs, object title helper.
- **Integration/risk:** Legacy macro style and private struct pointer; widely referenced by inspector window/controller code.

## `sources/desktop/gtk/gtk/inspector/object-tree.ui`
- **Purpose:** UI template for object tree panel: search bar + column view.
- **Important config:** Columns `Type`, `Name`, `Label`; signal factories bound to setup/bind/unbind callbacks; row activation wired.
- **Dependencies:** symbolic icon resources for search navigation buttons.
- **Integration/risk:** Callback names must match `object-tree.c` bindings exactly.

## `sources/desktop/gtk/gtk/inspector/object-tree.ui.h`
- **Purpose:** i18n extraction entries for object tree column labels (legacy set).
- **Risk/study notes:** Contains `Style Classes` which is not in current `object-tree.ui`; likely stale.

## `sources/desktop/gtk/gtk/inspector/object-tree.ui.u`
- **Purpose:** Alternate/legacy translation extraction unit.
- **Risk/study notes:** Includes `Address` while current UI columns are `Type/Name/Label`; likely historical artifact to verify cleanup policy.

## `sources/desktop/gtk/gtk/inspector/prop-editor.c`
- **Purpose:** Dynamic property editor/viewer generator for inspected objects, selecting widget/editor behavior per `GParamSpec`.
- **Important symbols:** `property_editor()`, `property_viewer()`, `connect_controller()`, `g_object_connect_property()`, specialized handlers for int/uint/float/double/string/bool/enum/flags/object/boxed/expression/strv/pango types; `SHOW_OBJECT` signal.
- **Dependencies:** GTK controls (`GtkDropDown`, dialog buttons, popovers), inspector helpers (`strv-editor`, `prop-list`), GTK internals for CSS node/action muxer/settings source.
- **Integration role:** Value-cell implementation used by property list; supports bidirectional sync and inspector drill-down.
- **Risks/study notes:** Complex signal-blocking logic is easy to regress; `bind_label`-style branch patterns and action-owner prefix logic deserve audit (prefix check appears inverted for `"win."`); relies on internal APIs (`_gtk_widget_get_action_muxer`, `_gtk_settings_get_setting_source`).

## `sources/desktop/gtk/gtk/inspector/prop-editor.h`
- **Purpose:** Declares `GtkInspectorPropEditor` type and constructor/expand helper.
- **Integration:** Used by `prop-list.c` to instantiate per-row value editors.
- **Risk/study notes:** Straightforward API, low risk.

## `sources/desktop/gtk/gtk/inspector/prop-holder.c`
- **Purpose:** Tiny model object bundling `(object, pspec)` for list/view/filter/sort pipelines.
- **Important symbols:** construct-only properties `object`, `pspec`; derived read-only `name`.
- **Dependencies:** GObject property system.
- **Integration role:** Data row item for `GtkInspectorPropList` models.
- **Risks/study notes:** `pspec` is non-owned raw pointer (assumes class lifetime); `object` is ref-held and unref’d in finalize.

## `sources/desktop/gtk/gtk/inspector/prop-holder.h`
- **Purpose:** Header for `PropHolder` type and accessors.
- **Risk/study notes:** Typo in constructor arg name `pspeC` is cosmetic but should be normalized.

## `sources/desktop/gtk/gtk/inspector/prop-list.c`
- **Purpose:** Implements property table view with filtering, sorting, and per-row embedded editors.
- **Important symbols:** `gtk_inspector_prop_list_set_object()`, `strdup_value_contents()`, template bind callbacks (`setup_*`, `bind_*`, `bind_value_cb`), search stack behavior.
- **Dependencies:** `prop-holder`, `prop-editor`, GTK filter/sort list models, `GtkColumnView`.
- **Integration role:** Main property tab/pane for selected object; also supports layout-child property introspection.
- **Risks/study notes:** Stores raw `object` pointer without ref; cleanup depends on destroy/disconnect behavior; `notify_handler_id` field appears unused; `get_property()` uses `g_value_take_object` on internal widget pointer (ownership semantics worth review).

## `sources/desktop/gtk/gtk/inspector/prop-list.h`
- **Purpose:** Declares property list widget APIs plus `strdup_value_contents()` helper.
- **Integration:** Consumed by inspector window and property editor.
- **Risk/study notes:** Legacy macro declaration style; helper function is shared formatting utility for value display.

## `sources/desktop/gtk/gtk/inspector/prop-list.ui`
- **Purpose:** UI template for property list table.
- **Important config:** `GtkColumnView` columns: `Name`, `Type`, `Defined At`, `Value`; value column expands and uses custom setup/bind/unbind factory callbacks.
- **Dependencies:** Styled as `data-table`/`list`; callback wiring to `prop-list.c`.
- **Integration/risk:** Value cell embeds runtime editors, so unbind correctness is important to prevent widget accumulation/leaks.

## `sources/desktop/gtk/gtk/inspector/prop-list.ui.h`
- **Purpose:** i18n extraction anchors for property-list labels.
- **Risk/study notes:** Contains `Attribute` (not a direct column title in current UI), suggesting partial historical carryover.

