# Research: sources/desktop/gtk/gtk/gtkwidget.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/gtk/gtkwidget.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/gtk/gtkwidget.c/chunk-13b586366d45-00001-of-00002_research.md` |
| 2 | 262144-417384 | `Docs/researches/chunks/sources/desktop/gtk/gtk/gtkwidget.c/chunk-13b586366d45-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-13b586366d45-00001-of-00002`

## CHUNK Research: `sources/desktop/gtk/gtk/gtkwidget.c` (bytes `0-262144`, partial file)

### Purpose
This chunk is the core of `GtkWidget` base-class infrastructure: type registration, class/instance initialization, property/signal plumbing, lifecycle (show/map/realize/dispose/finalize), input event/controller dispatch, geometry allocation, focus/mnemonics, state propagation, and text/CSS/accessibility synchronization.

### Important Symbols and Configuration
- `gtk_widget_get_type()` registers abstract `GtkWidget` and interfaces: `GtkAccessible`, `GtkBuildable`, `GtkConstraintTarget`.
- Class/instance private state:
  - `GtkWidget_private_offset`, `GtkWidgetClassPrivate`, `GtkWidgetPrivate`.
  - quarks: `quark_pango_context`, `quark_auto_children`, `quark_font_options`, `quark_font_map`, etc.
- Major enums:
  - signal ids (`DESTROY`, `SHOW`, `MAP`, `QUERY_TOOLTIP`, etc.)
  - property ids (`PROP_VISIBLE`, `PROP_LAYOUT_MANAGER`, `PROP_ACCESSIBLE_ROLE`, `PROP_LIMIT_EVENTS`, etc.).
- Core vfunc defaults wired in `gtk_widget_class_init()`:
  - `measure`, `size_allocate`, `snapshot`, `focus`, `query_tooltip`, `css_changed`, `contains`, etc.
- State propagation masks:
  - `GTK_STATE_FLAGS_DO_SET_PROPAGATE`
  - `GTK_STATE_FLAGS_DO_UNSET_PROPAGATE`
- Debug/consistency gates:
  - `G_ENABLE_CONSISTENCY_CHECKS` invariant verifier.
  - `G_ENABLE_DEBUG` allocation sanity checks.

### Key Dependencies
- GObject type system/signals/properties (`g_type_register_static`, `g_signal_new`, `GParamSpec`).
- Rendering/layout stack:
  - GTK CSS node/style (`gtk_css_node_*`, CSS boxes/transform values),
  - `GtkLayoutManager`,
  - GSK transforms/matrices (`GskTransform`, `graphene_matrix_t`).
- Input/event stack:
  - `GtkEventController`, `GtkGesture`, propagation phases,
  - GDK events/surfaces/frame clock.
- Text stack:
  - Pango + Cairo font options and font maps.
- Accessibility:
  - `GtkATContext`, `GtkAccessible` state/role updates.
- Ancillary systems:
  - shortcuts/actions (`GtkShortcutController`, action muxer),
  - size groups, tooltips, root/native/window integration.

### Integration Role in GTK
- Defines the baseline contract every GTK widget inherits:
  - geometry negotiation (`measure` + `allocate`),
  - lifecycle transitions (`root/realize/map` and inverse),
  - event routing (capture/target/bubble) via controllers,
  - style/state/focus/accessibility coupling.
- Acts as the bridge among GTK subsystems:
  - CSS/style changes trigger resize/draw/allocate paths,
  - root/native changes rebind display/surface transform/AT context,
  - sensitivity/direction/focus changes propagate through tree + CSS/accessibility.

### Risks and Subtle Behavior
- Lifecycle ordering is strict:
  - unparent/unroot/unrealize/map/unmap must happen in correct sequence.
  - dispose warns on parented widgets (likely ref/unparent bug).
- Event sequence arbitration is complex:
  - gesture claiming/denial and press emulation can introduce hard-to-debug input behavior.
- Allocation path mixes multiple coordinate spaces:
  - margins, CSS border/padding, CSS transforms, baseline adjustments; easy source of off-by-one or stale-cache bugs.
- Reentrancy/consistency hazards:
  - resize during `size_allocate()` is guarded/warned.
  - invariant checks only active in consistency builds.
- Accessibility role mutability is constrained:
  - role cannot be changed once AT context is realized.
- Potential callback/list lifetime pitfalls:
  - tick callbacks and surface-transform callbacks require careful ref/destroy handling.

### Study Notes
- This chunk includes foundational APIs to trace first when debugging widget behavior:
  - `gtk_widget_allocate()`, `gtk_widget_queue_resize()`, `gtk_widget_propagate_state()`, `gtk_widget_run_controllers()`, `gtk_widget_reposition_after()`.
- For follow-up in chunk 2, expect continuation of expand computation and remaining widget APIs; verify how `gtk_widget_queue_compute_expand()` propagation completes and how remaining class helpers tie in.
- Good call-path anchors:
  - Show/hide path: `set_visible` -> `show/hide` -> `map/unmap`.
  - Geometry path: `queue_resize` -> measure cache clear -> `allocate`.
  - Input path: `_gtk_widget_captured_event` / `gtk_widget_event` -> `run_controllers`.

### Chunk 2: `chunk-13b586366d45-00002-of-00002`

## CHUNK: `sources/desktop/gtk/gtk/gtkwidget.c` (`262144-417384`)

### Purpose
This chunk implements core `GtkWidget` runtime behavior across six major areas: expand/layout flags, accessibility plumbing, GtkBuilder/template parsing, geometry/picking/rendering, action/controller infrastructure, and CSS/style-class/property helpers. It is a central “glue layer” between widget state (`GtkWidgetPrivate`) and GTK subsystems.

### Important symbols and configuration
- Expand logic:
  - `gtk_widget_compute_expand`, `gtk_widget_set_expand`, `gtk_widget_set_expand_set`
  - Uses explicit flags (`hexpand_set`/`vexpand_set`) vs computed-from-children behavior.
  - Expand changes trigger `gtk_widget_queue_compute_expand()` and often `gtk_widget_queue_resize()`.
- Accessibility:
  - AT context lifecycle: `create_at_context`, `gtk_widget_accessible_get_at_context`
  - Interface hooks: platform state, parent/sibling/child traversal, bounds, accessible-id.
  - Builder `<accessibility>` parsing and application via `gtk_widget_buildable_finish_accessibility_properties`.
- Builder integration:
  - Custom tags: `<style>`, `<layout>`, `<accessibility>`
  - Parsers: `style_parser`, `layout_parser`, `accessibility_parser`
  - Deferred property application and translation-domain handling.
- Geometry/input/render:
  - Allocation/size/bounds/transform APIs (`compute_transform`, `compute_bounds`, `get_width/height/size`)
  - Picking: `gtk_widget_pick`, recursive `gtk_widget_do_pick`, transform-aware hit testing.
  - Snapshot/render pipeline: `gtk_widget_do_snapshot`, `gtk_widget_create_render_node`, `gtk_widget_render`.
- Template automation:
  - Class template setup/binding: `gtk_widget_class_set_template*`, `bind_template_child_full`, `bind_template_callback_full`
  - Instance lifecycle: `gtk_widget_init_template`, `gtk_widget_dispose_template`
  - Auto-child storage keyed by widget type (`quark_auto_children` hash tables).
- Actions/controllers/CSS:
  - Action muxer chain: `_gtk_widget_get_action_muxer`, `gtk_widget_insert_action_group`, activate APIs.
  - Class actions: `gtk_widget_class_install_action`, `gtk_widget_class_install_property_action`, query APIs.
  - Event controllers add/remove/list/observe APIs.
  - CSS class helpers: add/remove/has/get/set classes; class CSS name and accessible role setters.

### Key dependencies
- GObject/GLib: properties, `qdata`, hash/slist/list, `GValue`, `GVariant`, notifications.
- GDK/GSK/Graphene/Pango: transforms, render nodes/snapshots, bounds math, markup parsing.
- GTK internals: `GtkCssNode`, `GtkLayoutManager`, `GtkATContext`, `GtkBuilder`, `GtkActionMuxer`, event/gesture propagation.

### Integration role in the codebase
- Acts as the default behavior hub for most widget classes.
- Bridges declarative UI (`GtkBuilder` XML/templates) to runtime object wiring.
- Coordinates layout/paint/event/accessibility updates so property changes propagate correctly across parent/child trees and rendering.

### Risks and edge cases
- Accessibility relation parsing has a noted `FIXME` (refs vs refslist distinction), so some relation value cases may be lossy.
- Many parser/property failures are warnings, not hard errors; malformed builder XML can degrade behavior silently at runtime.
- Snapshot/picking correctness depends on transform invertibility and allocation freshness; non-invertible transforms or stale allocation short-circuit behavior.
- Observer APIs (`observe_children`, `observe_controllers`) explicitly warn about performance overhead.
- Complex event sequence claiming/deny/cancel flow can cause subtle gesture interaction bugs if misused in subclasses.
- Deprecated getters (`get_allocation`, `get_allocated_width/height/baseline`, style context path) remain for compatibility but should be avoided in new code.

### Study notes
- Track how `GtkWidgetPrivate` flags (`alloc_needed`, `draw_needed`, `overflow`, `has_tooltip`, `can_target`, `limit_events`) drive lifecycle transitions.
- Read alongside layout manager and CSS node code to fully understand `compute_bounds`, snapshot filtering, and overflow clipping.
- For template-heavy widgets, follow class init + instance init + dispose sequence carefully (`set_template` → `init_template` → `dispose_template`).
