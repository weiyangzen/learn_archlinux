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
