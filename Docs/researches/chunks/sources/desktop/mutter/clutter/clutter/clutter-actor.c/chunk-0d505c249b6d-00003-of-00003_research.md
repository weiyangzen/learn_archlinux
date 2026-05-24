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
