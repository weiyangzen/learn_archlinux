# Research: sources/desktop/gtk/gtk/inspector/subsurfaceoverlay.c

Source group: `group-010599-b4583e67f122`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/inspector/recorder.c`
- **Purpose:** Core GTK Inspector recorder panel: captures frame/event recordings, displays render-node trees, and exposes per-node/per-event properties.
- **Important symbols/config:** `GtkInspectorRecorder`; local `ObjectProperty`; properties like `recording`, `record-events`, `debug-nodes`, `highlight-sequences`, `dark`; action names `record.*`; `GSettings` schema `org.gtk.gtk4.Inspector.Recorder`.
- **Dependencies:** Heavy use of GTK/GDK/GSK internals and private node APIs (`gsk*private.h`, `gdk*private.h`), plus inspector-local types (`nodewrapper`, `renderrecording`, `eventrecording`, `startrecording`, `recorderrow`).
- **Integration role:** Bridges capture pipeline (`record_render`, `record_event`, `trace_event`) with UI models (`GtkListView`, `GtkColumnView`, `GtkTreeListModel`) and export paths (clipboard, `.node` save).
- **Risks:** Several likely defects: `OBJECT_PROPERTY_PROP_TEXTURE` getter returns `self->value` (wrong field); potential use-after-unref in `recording_selected` loop; touchpad delta format typo `"%.f2"`; possible null-error deref in save callback cancel path; many enum-array index assumptions.
- **Study notes:** Read in three passes: recording lifecycle, render-node property extraction switch, event property extraction switch.

## `sources/desktop/gtk/gtk/inspector/recorder.h`
- **Purpose:** Public inspector-internal API for recorder control and data ingestion.
- **Important symbols/config:** `gtk_inspector_recorder_set_recording`, `record_single_frame`, `record_render`, `record_event`, `trace_event`, `add_profile_node`.
- **Dependencies:** GTK/GDK/GSK types, `cairo_region_t`.
- **Integration role:** Entry points used by inspector/window/render loop to feed frame and event data.
- **Risks:** Macro-style type declarations (older pattern) and broad mutator surface require careful call ordering.
- **Study notes:** Map each API to its implementation in `recorder.c` to understand side effects.

## `sources/desktop/gtk/gtk/inspector/recorder.ui`
- **Purpose:** UI template for recorder panel (toolbar + recordings list + frame/event detail stacks).
- **Important symbols/config:** `GtkSingleSelection id="selection"`, stack pages `no_data/frame_data/event_data`, actions `record.record-events`, `record.debug-nodes`, `record.highlight-sequences`, `record.toggle-dark`.
- **Dependencies:** Resource icons and handlers bound in `recorder.c`.
- **Integration role:** Declares widgets bound via `gtk_widget_class_bind_template_child`.
- **Risks:** Must stay synchronized with callback names and dropdown enum ordering comment (“Keep in sync with enum in nodewrapper.h”).
- **Study notes:** Useful as layout map before reading binding/setup code.

## `sources/desktop/gtk/gtk/inspector/recorderrow.c`
- **Purpose:** Minimal custom row widget that highlights rows sharing event sequence with current selection.
- **Important symbols/config:** Pointer properties `sequence` and `match-sequence`; `update_style()` toggles CSS class `highlight`.
- **Dependencies:** GTK widget lifecycle; used by recorder list item factory.
- **Integration role:** Visual aid when `highlight-sequences` option is enabled.
- **Risks:** Raw pointer comparison assumes sequence pointer identity stability.
- **Study notes:** Very focused file; behavior entirely property-driven.

## `sources/desktop/gtk/gtk/inspector/recorderrow.h`
- **Purpose:** Type declaration for `GtkInspectorRecorderRow`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(..., GtkWidget)`.
- **Dependencies:** `gtkwidget.h`.
- **Integration role:** Used in recorder list row creation.
- **Risks:** None notable beyond CSS/style coupling.
- **Study notes:** Header is straightforward.

## `sources/desktop/gtk/gtk/inspector/recording.c`
- **Purpose:** Base class for timeline entries with timestamp.
- **Important symbols/config:** Construct property `timestamp`; getter `gtk_inspector_recording_get_timestamp`.
- **Dependencies:** GObject only.
- **Integration role:** Parent for start/render/event recording variants.
- **Risks:** Minimal.
- **Study notes:** Acts as shared polymorphic base.

## `sources/desktop/gtk/gtk/inspector/recording.h`
- **Purpose:** Base recording type definition.
- **Important symbols/config:** Struct stores `gint64 timestamp`; classic GTK type macros.
- **Dependencies:** GLib object system.
- **Integration role:** Common ABI for all recording subclasses.
- **Risks:** Legacy macro style (`GET_CLASS`) but common in GTK internals.
- **Study notes:** Confirms inheritance hierarchy used throughout recorder.

## `sources/desktop/gtk/gtk/inspector/renderrecording.c`
- **Purpose:** Recording subtype for frame renders.
- **Important symbols/config:** Stores area, clip region, render node, optional profile node, and surface pointer.
- **Dependencies:** Cairo region + GSK render nodes.
- **Integration role:** Produced by recorder during `record_render`; consumed for node tree/property display.
- **Risks:** `surface` kept as opaque pointer without ownership tracking.
- **Study notes:** Finalizer ownership rules are important (`node/profile_node/clip_region` freed).

## `sources/desktop/gtk/gtk/inspector/renderrecording.h`
- **Purpose:** Public struct/API for render recordings.
- **Important symbols/config:** Constructors/getters plus `set_profile_node`.
- **Dependencies:** GDK/GSK/Cairo.
- **Integration role:** Links recorder capture with inspector analysis view.
- **Risks:** Public struct fields increase coupling.
- **Study notes:** Understand `profile_node` as optional overlay/perf data source.

## `sources/desktop/gtk/gtk/inspector/resource-holder.c`
- **Purpose:** Tree node model for resource browser entries (name/path/count/size/children/parent).
- **Important symbols/config:** `resource_holder_new` sets parent pointers for children.
- **Dependencies:** GObject + `GListModel`.
- **Integration role:** Backing objects for `resource-list` tree UI.
- **Risks:** `parent` is non-ref raw pointer (safe only while tree lives).
- **Study notes:** Parent linking enables search path expansion.

## `sources/desktop/gtk/gtk/inspector/resource-holder.h`
- **Purpose:** Type and getter declarations for resource tree nodes.
- **Important symbols/config:** `RESOURCE_TYPE_HOLDER`, child/parent accessors.
- **Dependencies:** GTK umbrella include.
- **Integration role:** Shared model contract for resource list.
- **Risks:** None notable.
- **Study notes:** Simple API surface.

## `sources/desktop/gtk/gtk/inspector/resource-list.c`
- **Purpose:** Inspector page for browsing embedded `GResource` contents and viewing file details.
- **Important symbols/config:** Recursive model builder `load_resources_recurse`; search/navigation helpers; details stack switching.
- **Dependencies:** GResource APIs, content-type detection, GTK tree/column models, `ResourceHolder`.
- **Integration role:** Provides list/details UX for packaged assets in inspected app.
- **Risks:** Potential null handling issues around selected row; likely leak (`content_video` not freed); keyboard controller attached to toplevel via object data may conflict if reused.
- **Study notes:** Key logic split: model construction, detail rendering, search over collapsed/expanded hierarchy.

## `sources/desktop/gtk/gtk/inspector/resource-list.h`
- **Purpose:** Type declaration for resource list widget.
- **Important symbols/config:** `gtk_inspector_resource_list_get_type`.
- **Dependencies:** `gtkwidget.h`.
- **Integration role:** Embedded inspector panel type.
- **Risks:** None notable.
- **Study notes:** No extra API; behavior is template + internal signals.

## `sources/desktop/gtk/gtk/inspector/resource-list.ui`
- **Purpose:** Template defining resource list + search + details panes.
- **Important symbols/config:** `GtkStack` pages `list/details`; `GtkColumnView` columns `path/count/size`; search entry signals.
- **Dependencies:** Callback names in `resource-list.c`.
- **Integration role:** Declarative structure for list/details navigation.
- **Risks:** UI/template and code must remain synchronized for column IDs and callbacks.
- **Study notes:** Clear blueprint for expected runtime widget tree.

## `sources/desktop/gtk/gtk/inspector/resource-list.ui.h`
- **Purpose:** Translation extraction strings for `resource-list.ui`.
- **Important symbols/config:** Labels `Path`, `Count`, `Size`, `Name:`, `Type:`.
- **Dependencies:** gettext tooling.
- **Integration role:** Keeps UI strings localizable.
- **Risks:** Low.
- **Study notes:** Generated/supporting i18n artifact.

## `sources/desktop/gtk/gtk/inspector/selector.ui.h`
- **Purpose:** Translation string holder for selector UI label.
- **Important symbols/config:** `N_("Selector")`.
- **Dependencies:** gettext extraction.
- **Integration role:** i18n support fragment.
- **Risks:** None.
- **Study notes:** Tiny generated helper.

## `sources/desktop/gtk/gtk/inspector/shortcuts.c`
- **Purpose:** Inspector widget showing shortcuts from a `GtkShortcutController`.
- **Important symbols/config:** `gtk_inspector_shortcuts_set_object` toggles page visibility and binds model when object is a shortcut controller.
- **Dependencies:** `GtkShortcut`, `GtkShortcutTrigger`, `GtkColumnView`, `GtkNoSelection`.
- **Integration role:** Diagnostic panel for keyboard/action mappings.
- **Risks:** `shortcuts.ui` appears unused by this implementation (code builds UI programmatically), indicating potential drift.
- **Study notes:** Compact file; inspect set_object for integration contract.

## `sources/desktop/gtk/gtk/inspector/shortcuts.h`
- **Purpose:** Type + setter declaration for shortcuts panel.
- **Important symbols/config:** `gtk_inspector_shortcuts_set_object`.
- **Dependencies:** GTK widget type system.
- **Integration role:** Called by inspector when selected object changes.
- **Risks:** None notable.
- **Study notes:** Minimal header.

## `sources/desktop/gtk/gtk/inspector/shortcuts.ui`
- **Purpose:** Declared template for shortcut list UI (header + listbox), likely legacy.
- **Important symbols/config:** Headings `Trigger`/`Action`, size groups.
- **Dependencies:** If used, would require template binding; currently absent in `shortcuts.c`.
- **Integration role:** Possibly stale resource kept for compatibility/history.
- **Risks:** Dead/stale UI resource can confuse maintenance.
- **Study notes:** Verify build/resource registration to confirm whether active.

## `sources/desktop/gtk/gtk/inspector/signals-list.ui.h`
- **Purpose:** i18n strings for signals list UI.
- **Important symbols/config:** Strings for tracing signal emissions and table headings.
- **Dependencies:** gettext.
- **Integration role:** Localization support.
- **Risks:** None.
- **Study notes:** Not executable logic.

## `sources/desktop/gtk/gtk/inspector/size-groups.c`
- **Purpose:** Inspector page to show and edit `GtkSizeGroup` membership/mode for a widget.
- **Important symbols/config:** Internal `SizeGroupRow` with hover highlight overlay; `gtk_inspector_size_groups_set_object`.
- **Dependencies:** `highlightoverlay`, inspector window overlay API, private `_gtk_widget_get_sizegroups`.
- **Integration role:** Runtime introspection/editing of size-group constraints.
- **Risks:** Relies on private GTK API and widget pointer lifetime; hover overlay management must track state changes correctly.
- **Study notes:** Two layers: custom row highlight behavior + outer panel population.

## `sources/desktop/gtk/gtk/inspector/size-groups.h`
- **Purpose:** Type definitions and setter for size-groups inspector page.
- **Important symbols/config:** Explicit struct fields `sw`, `groups`; `set_object`.
- **Dependencies:** GTK widget APIs.
- **Integration role:** Inspector embeds this page and feeds selected object.
- **Risks:** Public struct exposure increases coupling.
- **Study notes:** Conventional for older inspector modules.

## `sources/desktop/gtk/gtk/inspector/startrecording.c`
- **Purpose:** Marker recording subclass representing “start of recording”.
- **Important symbols/config:** Constructor sets timestamp to 0.
- **Dependencies:** Inherits `GtkInspectorRecording`.
- **Integration role:** First timeline item used by recorder UI.
- **Risks:** None significant.
- **Study notes:** Mostly structural placeholder.

## `sources/desktop/gtk/gtk/inspector/startrecording.h`
- **Purpose:** Type declaration for start-recording marker.
- **Important symbols/config:** `gtk_inspector_start_recording_new`.
- **Dependencies:** recording base type + GDK/GSK includes.
- **Integration role:** Used by recorder start/one-frame modes.
- **Risks:** Low.
- **Study notes:** Simple inheritance wrapper.

## `sources/desktop/gtk/gtk/inspector/statistics.c`
- **Purpose:** Live instance-count statistics panel by GType, with history graphs for self/cumulative counts.
- **Important symbols/config:** Internal `TypeData` object (`self`, `cumulative` `GraphData`); periodic `g_timeout_add_seconds(1)` updates; toggle button starts/stops capture.
- **Dependencies:** GType instance counting, `graphdata`/`graphrenderer`, `GtkColumnView` sorting/search.
- **Integration role:** Runtime memory/object-pressure diagnostics in inspector.
- **Risks:** In `search_changed`, object appears unref’d before `data->type` access (possible use-after-free); feature depends on `GOBJECT_DEBUG=instance-count` and debug-capable GLib.
- **Study notes:** Understand notify choreography in `type_data_update` to avoid stale UI assumptions.

## `sources/desktop/gtk/gtk/inspector/statistics.h`
- **Purpose:** Statistics widget type declaration.
- **Important symbols/config:** Private-data pattern with `GtkInspectorStatisticsPrivate *priv`.
- **Dependencies:** GTK box subclassing.
- **Integration role:** Inspector page container.
- **Risks:** None notable.
- **Study notes:** Interface is intentionally minimal.

## `sources/desktop/gtk/gtk/inspector/statistics.ui`
- **Purpose:** Template for statistics page (search + column view + fallback “excuse” view).
- **Important symbols/config:** Stack pages `statistics` and `excuse`; columns for self/cumulative counts and graph columns.
- **Dependencies:** Callback `search_changed`; bound in class init.
- **Integration role:** Defines visual structure consumed by `statistics.c`.
- **Risks:** Column count/order tightly coupled to init binding code.
- **Study notes:** Useful to align each column index in setup logic.

## `sources/desktop/gtk/gtk/inspector/statistics.ui.h`
- **Purpose:** i18n strings for statistics UI labels.
- **Important symbols/config:** Table headers and fallback message.
- **Dependencies:** gettext extraction.
- **Integration role:** Localization support.
- **Risks:** None.
- **Study notes:** Non-functional artifact.

## `sources/desktop/gtk/gtk/inspector/strv-editor.c`
- **Purpose:** Editable widget for `char**` (`strv`) values: add/remove rows and emit `changed`.
- **Important symbols/config:** Custom signal `changed`; `blocked` flag suppresses signal storms during bulk set; per-row entry + delete button.
- **Dependencies:** GTK Box/Entry/Button/accessibility APIs.
- **Integration role:** Reusable editor likely used in property inspectors for string-array fields.
- **Risks:** Accessibility label creation uses allocated string in call site without explicit free semantics visibility; ensure API copies value.
- **Study notes:** `set_strv` rebuilds entire list; `get_strv` returns newly allocated NULL-terminated array.

## `sources/desktop/gtk/gtk/inspector/strv-editor.h`
- **Purpose:** Public type/signal declaration for strv editor.
- **Important symbols/config:** Exposes struct fields (`box`, `button`, `blocked`) and `set_strv/get_strv`.
- **Dependencies:** GTK box subclassing.
- **Integration role:** Allows direct embedding and signal connection.
- **Risks:** Public struct fields can invite external mutation.
- **Study notes:** Old-style macros + explicit class callback.

## `sources/desktop/gtk/gtk/inspector/subsurfaceoverlay.c`
- **Purpose:** Inspector overlay that highlights subsurface rectangles and z-placement.
- **Important symbols/config:** `snapshot` override draws colored borders for each `GdkSubsurface`; color encodes above/below parent.
- **Dependencies:** Private surface/subsurface APIs, native surface transforms.
- **Integration role:** Visual debugging aid for composited subsurface layout.
- **Risks:** Depends on private internals and assumes subsurface list validity during snapshot.
- **Study notes:** Important transform note: explicitly undoes native surface transform before drawing markers.

## `sources/desktop/gtk/gtk/inspector/subsurfaceoverlay.h`
- **Purpose:** Type declaration and constructor for subsurface overlay.
- **Important symbols/config:** `gtk_subsurface_overlay_new`.
- **Dependencies:** `GtkInspectorOverlay` base.
- **Integration role:** Instantiated by inspector overlay manager.
- **Risks:** Low.
- **Study notes:** Thin wrapper.

## `sources/desktop/gtk/gtk/inspector/svg.c`
- **Purpose:** Inspector editor/viewer for `GtkSvg` objects, with inline parse diagnostics, save, and clipboard export.
- **Important symbols/config:** `gtk_inspector_svg_set_object`; debounced `xml_changed` -> `update_timeout`; tooltip over tagged parse-error ranges; actions `widget.save-as`, `widget.copy-clipboard`.
- **Dependencies:** private `GtkSvg` API (`gtk_svg_serialize`, `gtk_svg_load_from_bytes`, error location helpers), text buffer tags, file dialog.
- **Integration role:** Enables live XML inspection/editing of SVG widgets in inspector stack.
- **Risks:** Potential leaks in `update_timeout` (no obvious `g_bytes_unref`); GLib-version-gated error highlighting; async save error path prints to stdout for some failures.
- **Study notes:** Good example of editor-feedback loop with delayed validation and range tagging.

## `sources/desktop/gtk/gtk/inspector/svg.h`
- **Purpose:** Type declaration for SVG inspector panel.
- **Important symbols/config:** `gtk_inspector_svg_set_object`.
- **Dependencies:** GTK widgets.
- **Integration role:** Inspector calls setter when selected object changes.
- **Risks:** None notable.
- **Study notes:** Minimal public surface.

## `sources/desktop/gtk/gtk/inspector/svg.ui`
- **Purpose:** Template for SVG XML editor UI with error tags and overlay action buttons.
- **Important symbols/config:** Text tags `unimplemented`, `ignored`, `error`; text buffer `changed` signal; context/overlay actions for save/copy.
- **Dependencies:** Callback/action names in `svg.c`.
- **Integration role:** Declarative front-end for the SVG inspector logic.
- **Risks:** Minor XML formatting oddity around `</property>` line-break; keep template parser compatibility in mind.
- **Study notes:** Tag-table design directly matches tooltip/highlight logic in C.

