# Research: sources/desktop/mutter/clutter/clutter/clutter-actor.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/mutter/clutter/clutter/clutter-actor.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/mutter/clutter/clutter/clutter-actor.c/chunk-0d505c249b6d-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/mutter/clutter/clutter/clutter-actor.c/chunk-0d505c249b6d-00002-of-00003_research.md` |
| 3 | 524288-587164 | `Docs/researches/chunks/sources/desktop/mutter/clutter/clutter/clutter-actor.c/chunk-0d505c249b6d-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0d505c249b6d-00001-of-00003`

## `sources/desktop/mutter/clutter/clutter/clutter-actor.c` (chunk `0d505c249b6d-00001-of-00003`)

### Purpose
Core implementation of `ClutterActor`, the fundamental scene-graph node in Clutter/Mutter.  
This chunk covers: actor state/lifecycle (show/map/realize), geometry/layout invalidation, transform math, paint/pick pipelines, transition/effect plumbing, GObject property/signal registration, and base class init/teardown.

### Important symbols and configuration
- **State and internals**
  - `struct _ClutterActorPrivate`: central per-actor state (allocation, transform caches, paint volumes, children/sibling links, layout/content/effects/actions/constraints, accessibility, redraw/relayout flags, stage-view tracking, input grabs).
  - `MapStateChange`: internal map/unmap/realize policy control (`CHECK`, `MAKE_UNREALIZED`, `MAKE_MAPPED`, `MAKE_UNMAPPED`).
  - `N_CACHED_SIZE_REQUESTS=3`: preferred-size cache slots.

- **Type system and interfaces**
  - `G_DEFINE_TYPE_WITH_CODE(ClutterActor, ..., G_TYPE_INITIALLY_UNOWNED, ...)`
  - Implements `ClutterAnimatable` and `AtkImplementor`.

- **Lifecycle + mapping invariants**
  - `clutter_actor_update_map_state()`: key invariant engine for visible/mapped/realized consistency across parent chain and toplevel special cases.
  - `clutter_actor_real_map/unmap`, `clutter_actor_realize_internal`, `clutter_actor_unrealize_not_hiding`.
  - Accessibility state updates (`ATK_STATE_SHOWING`, `ATK_STATE_VISIBLE`) coupled to map/show transitions.

- **Geometry and layout**
  - `clutter_actor_set_allocation_internal()`: authoritative allocation write, invalidation/notifications.
  - `clutter_actor_real_allocate()`: allocates self then delegates children to layout manager.
  - Relayout/redraw queueing: `clutter_actor_queue_relayout`, `_clutter_actor_queue_only_relayout`, `_clutter_actor_queue_redraw_full`.

- **Transform pipeline**
  - Cached matrices: `transform`, `stage_relative_modelview`, validity flags.
  - `clutter_actor_real_apply_transform()`: applies pivot/rotation/scale/translation/custom transform and parent child-transform.
  - Relative/full transforms: `_clutter_actor_apply_relative_transformation_matrix`, `clutter_actor_apply_*_transform_to_point`.

- **Paint/pick pipeline**
  - Paint path: `clutter_actor_paint()` → effect chain via `clutter_actor_continue_paint()` → node painting.
  - Pick path: `clutter_actor_pick()` → effect chain via `clutter_actor_continue_pick()`.
  - Culling: `cull_actor()` using `visible_paint_volume` and clip frusta.
  - Offscreen redirect support via internal flatten effect (`needs_flatten_effect`, `add_or_remove_flatten_effect`).

- **API surface declared here**
  - Large property table (`obj_props`) including geometry, transform, visibility, clipping, content, layout, accessibility, cursor, color-state.
  - Large signal table (`actor_signals`) including event signals, lifecycle, transitions, stage-views, child add/remove, clone internals.

### Dependencies visible in this chunk
- **Rendering/math**: Cogl (`cogl.h`, pipelines/primitives), Graphene matrices/points.
- **Object system**: GLib/GObject, param specs, signals, qdata/quarks.
- **Scenegraph internals**: many `clutter-*private.h` modules (stage, paint context/nodes, effects, transitions, layout manager, actor meta groups).
- **Accessibility**: ATK.
- **Optional text stack**: Pango/PangoCairo behind `HAVE_FONTS`.

### Integration role
`ClutterActor` is the contract hub that all actor subclasses and container behavior depend on:
- upstream to stage update scheduling (`clutter_stage_schedule_update`, relayout queueing),
- downstream to layout managers/content/effects/actions/constraints,
- cross-cutting for animation transitions, input picking, accessibility, and redraw propagation (including clones).

### Risks / fragile areas
- **High coupling + many flags**: bitfield-driven state machine is easy to desynchronize.
- **Map/realize edge cases**: toplevel exception rules and deprecated realize API complicate invariants.
- **Effect/redraw interaction**: `effect_to_redraw` and dirty propagation can cause subtle partial-repaint bugs.
- **Transform cache correctness**: stale `stage_relative_modelview_valid`/`transform_valid` would break culling, picking, and painting.
- **Legacy compatibility paths**: deprecated `pick` signal behavior and old map semantics increase maintenance risk.
- **Chunk boundary**: ends mid-function (`adjust_for_alignment`), so layout/alignment logic is incomplete in this view.

### Study notes for next chunks
- Trace where `ClutterLayoutInfo` and size request caches are read/written (`_get_layout_info*`, preferred-size code paths).
- Follow transition creation/removal (`_clutter_actor_create_transition`, `TransitionClosure`) and signal emission lifecycle.
- Verify stage-view/resource-scale update flow (`needs_update_stage_views`, `resource-scale-changed`).
- Continue from truncated `adjust_for_alignment` and subsequent allocation helpers to complete layout behavior understanding.

### Chunk 2: `chunk-0d505c249b6d-00002-of-00003`

## CHUNK Notes: [sources/desktop/mutter/clutter/clutter/clutter-actor.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/clutter/clutter/clutter-actor.c) (bytes 262144–524288)

### Purpose
This segment is the core of `ClutterActor` runtime behavior: size negotiation, allocation adjustment, child-tree mutation, event dispatch, animation/property transition plumbing, paint-volume/stage-view tracking, transforms, clipping, and metadata attachment (`actions`, `constraints`, `effects`).

### Important symbols and configuration
- Size/layout pipeline:
  - `clutter_actor_get_preferred_width/height()`, `_clutter_actor_get_cached_size_request()`
  - `clutter_actor_adjust_width/height()`, `clutter_actor_adjust_allocation()`
  - `clutter_actor_set_request_mode()` with `CLUTTER_REQUEST_HEIGHT_FOR_WIDTH`, `WIDTH_FOR_HEIGHT`, `CONTENT_SIZE`
- Allocation and geometry:
  - `clutter_actor_allocate()`, `clutter_actor_allocate_internal()`, `clutter_actor_set_allocation()`
  - Fixed position toggles: `position_set`, `clutter_actor_set_fixed_position_set()`
- Child list/stacking:
  - insertion helpers (`insert_child_at_depth/index/above/below/between`)
  - `clutter_actor_add_child_internal()` flag-driven behavior (`ADD_CHILD_*`)
  - reorder APIs: `set_child_above_sibling`, `set_child_below_sibling`, `set_child_at_index`
  - iterator API: `clutter_actor_iter_*` with mutation-age validation
- Input and reactivity:
  - `clutter_actor_event()` event-type→signal routing
  - `clutter_actor_set_reactive()`, pointer/focus bookkeeping
- Rendering state:
  - opacity chain: `clutter_actor_get_paint_opacity_internal()`
  - clipping: `set_clip/remove_clip/clip_to_allocation`
  - offscreen flattening: `set_offscreen_redirect`
- Transform and coordinates:
  - scale/z/pivot/transform setters/getters
  - `clutter_actor_transform_stage_point()` projective inverse mapping
- Paint volume and frame integration:
  - `ensure_paint_volume()`, `clutter_actor_get_paint_volume()`, transformed paint volumes
  - stage views/resource scale updates: `update_stage_views()`, `update_resource_scale()`, `clutter_actor_finish_layout()`
- Metadata groups and animation targeting:
  - name-addressed property resolution via `@layout.*`, `@content.*`, `@actions|constraints|effects.<meta>.<prop>`
  - implicit transition engine `_clutter_actor_create_transition()` and transition lifecycle callbacks
- Conditional font path (`#ifdef HAVE_FONTS`):
  - `clutter_actor_get/create_pango_context()`, `clutter_actor_create_pango_layout()`

### Dependencies
- GLib/GObject: object model, signals, `GParamSpec`, qdata, `GList`, `GHashTable`
- Graphene: points, sizes, matrices, quads/rect transforms
- Cogl: tracing and color/property value support
- Clutter internals: stage, stage views, layout managers, timelines/transitions, effects, meta groups
- Pango/PangoCairo (optional compile path) for text context/layout setup

### Integration role
This chunk acts as the hub where actor properties, layout manager behavior, constraints/effects/actions, stage mapping, and rendering invalidation all converge. It translates API/property changes into:
1. relayout/redisplay decisions,
2. transition creation or direct state writes,
3. scenegraph structural updates,
4. stage-level redraw and frame-clock/resource-scale consequences.

### Risks and edge cases
- Float equality/cache keying (`for_size == cached.for_size`) may miss near-equal requests.
- Layout/allocation misuse is guarded by warnings/criticals, but callers can still trigger expensive relayouts by querying allocation while dirty.
- Reordering/removal during destruction is specially guarded; incorrect sequencing can still be fragile.
- Implicit transitions are skipped in several states (unmapped, zero-duration, uninitialized allocation), which can surprise callers expecting animation.
- Paint volume validity depends on up-to-date allocation and effect behavior; failures fall back to broader redraw.
- `transform_stage_point()` can fail on degenerate projected quads.
- Resource scale outside paint cycle is explicitly “best guess,” not authoritative.

### Study notes
- This chunk shows most actor lifecycle mechanics; pair with earlier/later parts of the same file for full property table setup and remaining transition APIs (this chunk ends mid-`clutter_actor_remove_transition`).
- For debugging layout/perf, key paths are: preferred-size cache, `clutter_actor_adjust_allocation()`, `clutter_actor_finish_layout()`, and transition stop/removal flow.

### Chunk 3: `chunk-0d505c249b6d-00003-of-00003`

## `sources/desktop/mutter/clutter/clutter/clutter-actor.c` (chunk `0d505c249b6d-00003-of-00003`)

### Purpose
This chunk implements a large set of `ClutterActor` runtime behaviors: transition lifecycle, easing-state stack management, content geometry/rendering controls, layout expand propagation, color-state and child-transform properties, clone tracking, model-to-children binding, accessibility state plumbing, and a few rendering/input utility hooks.

### Important symbols and configuration
- Transition/easing:
  - `clutter_actor_remove_transition()`, `clutter_actor_remove_all_transitions()`, `clutter_actor_get_transition()`, `clutter_actor_has_transitions()`
  - `clutter_actor_save_easing_state()` / `clutter_actor_restore_easing_state()` manage a stack (`GArray`) of `AState`.
  - `set/get_easing_duration|mode|delay` require `cur_state`; otherwise they warn.
  - Invariant: `::transition-stopped` is emitted after removal; manual emission occurs if removed transition was playing.
- Content and box logic:
  - `clutter_actor_set_content()`, `get_content()`, `set/get_content_gravity()`, `get_content_box()`
  - `content_box` is lazily cached (`content_box_valid`) and may animate via `_clutter_actor_create_transition(... PROP_CONTENT_BOX ...)`.
  - Gravity modes include positional modes plus `RESIZE_ASPECT`; `RESIZE_FILL` is default/no-op path.
  - `set/get_content_scaling_filters()` and `set/get_content_repeat()` drive texture sampling/repeat behavior.
- Layout expansion:
  - `set/get_x_expand()`, `set/get_y_expand()`, `clutter_actor_needs_expand()`
  - Internal recomputation flags: `needs_compute_expand`, `needs_x_expand`, `needs_y_expand`, plus explicit-set flags.
  - Parent-chain invalidation via `clutter_actor_queue_compute_expand()`.
- Color and transform:
  - `clutter_actor_set_color_state()`, `unset_color_state()`, `get_color_state()`
  - Default color state pulled from `ClutterContext -> ClutterColorManager`.
  - `set/get_child_transform()` animates `PROP_CHILD_TRANSFORM`; identity toggles `child_transform_set`.
- Clone/model/render/accessibility utilities:
  - Clone attach/detach updates `in_cloned_branch`; `clutter_actor_has_mapped_clones()` checks mapped clone visibility across ancestors.
  - `clutter_actor_bind_model()` and `clutter_actor_bind_model_with_properties()` bind `GListModel` items to generated child actors; direct child mutation while bound is documented as undefined behavior.
  - `clutter_actor_create_texture_paint_node()` builds textured paint node using content box, filters, repeat policy, and actor paint opacity.
  - Accessibility: `set/get_accessible`, name/role/state add/remove APIs and ATK notifications.
  - Misc invalidation/hooks: immediate relayout, transform/paint-volume invalidation, grab attach/detach, event actor collection, cursor type APIs.

### Dependencies
- GLib/GObject: `GHashTable`, `GArray`, `GListModel`, `g_object_bind_property`, notifications, weak pointers, varargs parsing.
- Clutter internals: actor private structs, transition creation helpers, layout/transform/paint queues, actor iteration.
- Graphene: `graphene_matrix_t` operations.
- Cogl: `CoglTexture`, `CoglColor` for paint node creation.
- ATK: `AtkObject`, `AtkRole`, `AtkStateSet` accessibility integration.

### Integration role
This is core actor infrastructure used by higher-level widgets/layout managers/render paths. It bridges property changes to animations, layout recalculation, paint updates, child instantiation from models, and accessibility signaling, so many subsystems depend on these side effects being consistent.

### Risks and edge cases
- Easing setters silently fail with warning unless `save_easing_state()` was called first.
- `restore_easing_state()` without prior save is a critical path (`g_critical`), indicating API misuse.
- Transition removal relies on manual stopped-signal emission logic; regressions here can break transition chaining.
- `get_content_box()` behavior is undefined if actor not allocated or no content.
- Bound-model mode forbids direct child add/remove; violating this can desync model and actor tree.
- Clone and branch counters (`in_cloned_branch`, `unmapped_paint_branch_counter`, implicit grab count) require strict balance; imbalance can produce subtle rendering/input issues.
- Accessibility object lifecycle uses weak pointers plus dispose/ref management; misuse can leak or dereference stale state.

### Study notes
- Trace how `_clutter_actor_create_transition()` is reused for animatable properties (`content-box`, `child-transform`) to understand property-animation coupling.
- Follow `needs_compute_expand` invalidation from child/property changes to layout manager queries for expansion behavior.
- Compare `bind_model()` vs `bind_model_with_properties()` for dynamic UI list patterns and property-binding semantics.
- Review signal/property notifications (`notify_by_pspec`, ATK notify calls) since UI/reactive behavior depends on these emissions timing-wise.
