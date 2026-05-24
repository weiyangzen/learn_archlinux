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

