# Research: sources/desktop/mutter/clutter/clutter/clutter-effect-private.h

Source group: `group-011531-e99dedc3712a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-easing.h`
- **Purpose:** Internal easing API surface for mapping `ClutterAnimationMode` to interpolation functions.
- **Important symbols/config:** `ClutterEasingFunc(double t, double d)`; dispatch helpers `clutter_get_easing_name_for_mode()` and `clutter_easing_for_mode()`; concrete easing families (linear/quad/cubic/.../bounce), plus `steps_*` and `cubic_bezier`.
- **Dependencies:** `clutter-types.h` for `ClutterAnimationMode`; GLib visibility macro `G_GNUC_INTERNAL`.
- **Integration role:** Used by timeline/animation code to compute normalized progress curves from enum modes.
- **Risks:** Header says return may be `[-1.0, 2.0]`; callers must tolerate overshoot/undershoot (elastic/back/bounce).
- **Study notes:** Pair this with implementation to confirm mode-to-function table and edge handling at `t=0`, `t=d`, `d<=0`.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-effect-private.h`
- **Purpose:** Private dispatch API for effect pipeline internals.
- **Important symbols/config:** `_clutter_effect_modify_paint_volume`, `_clutter_effect_has_custom_paint_volume`, `_clutter_effect_paint`, `_clutter_effect_pick`.
- **Dependencies:** Public `clutter-effect.h` types (`ClutterEffect`, paint/pick context types, flags).
- **Integration role:** Called by actor paint/pick machinery to run effect chain without exposing internals publicly.
- **Risks:** Private ABI; external modules should not depend on these names.
- **Study notes:** Trace calls from actor paint path to understand ordering and fallback behavior.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-effect.c`
- **Purpose:** Base `ClutterEffect` implementation and compatibility wrapper around old `pre_paint`/`post_paint` model.
- **Important symbols/config:**  
  - Type: `G_DEFINE_ABSTRACT_TYPE(ClutterEffect, ..., CLUTTER_TYPE_ACTOR_META)`  
  - Default vfuncs: `pre_paint`, `post_paint`, `modify_paint_volume`, `paint`, `paint_node`, `pick`  
  - Fallback helper `add_actor_node()`  
  - Public API: `clutter_effect_queue_repaint()`
- **Dependencies:** Actor meta, actor private redraw API (`_clutter_actor_queue_redraw_full`), paint nodes/contexts, enum flags.
- **Integration role:** Core extension point for visual effects layered on actors; governs whether actor content is painted through or bypassed.
- **Risks:**  
  - Subclasses that skip chaining can break downstream effects if flags are mishandled.  
  - Queue-repaint semantics depend on effect ordering and actor dirty state.
- **Study notes:** Focus on `clutter_effect_real_paint()` compatibility path and when `CLUTTER_EFFECT_PAINT_ACTOR_DIRTY` matters for caching.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-effect.h`
- **Purpose:** Public API contract for `ClutterEffect` subclasses and actor effect management.
- **Important symbols/config:** `ClutterEffectClass` vfuncs (`pre_paint`, `post_paint`, `modify_paint_volume`, `paint`, `paint_node`, `pick`); actor APIs to add/remove/get effects by instance or name.
- **Dependencies:** `ClutterActorMeta`, paint/pick context headers, type system macros.
- **Integration role:** Main extension boundary for custom rendering behavior without subclassing `ClutterActor`.
- **Risks:** API includes both new (`paint`) and compatibility (`pre/post`) hooks; subclass authors may implement inconsistent combinations.
- **Study notes:** Compare docs vs. base implementation to understand effective invocation order.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-enum-types.c.in`
- **Purpose:** Template used by codegen to create GType registration functions for enums/flags.
- **Important symbols/config:** `@enum_name@_get_type()`, `g_once_init_enter/leave`, `g_@type@_register_static`.
- **Dependencies:** Build-time substitution (`@...@` placeholders), generated include of source enum header.
- **Integration role:** Enables runtime type introspection/property systems for all Clutter enums.
- **Risks:** Template correctness is central; mistakes propagate across all generated enum types.
- **Study notes:** Check generated output in build artifacts when debugging enum type registration issues.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-enum-types.h.in`
- **Purpose:** Header template for generated enum GType declarations/macros.
- **Important symbols/config:** `CLUTTER_TYPE_@ENUMSHORT@`, `@enum_name@_get_type()`.
- **Dependencies:** `clutter-types.h`, direct-include guard policy.
- **Integration role:** Public compile-time access to generated enum type IDs.
- **Risks:** Macro/name mismatch in generation would break properties/signals using enum GTypes.
- **Study notes:** Verify generated names match enum definitions and prefixes in `clutter-enums.h`.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-enums.h`
- **Purpose:** Canonical enum/flags definitions for animation, input/events, layout, scrolling, accessibility, cursor, etc.
- **Important symbols/config:**  
  - Animation/easing: `ClutterAnimationMode`, `ClutterStepMode`  
  - Effect/event: `ClutterEffectPaintFlags`, `ClutterEventType`, `ClutterEventFlags`  
  - Input stack: modifier masks, device capabilities/types/tool types, touchpad phases, scroll source/flags
- **Dependencies:** GLib (`glib-object.h`), gtk-doc annotations, generated enum-type system.
- **Integration role:** Shared semantic vocabulary across rendering, event delivery, layout, and API bindings.
- **Risks:** Bitmask stability is critical for ABI and serialized state; reserved modifier bits must be preserved by consumers.
- **Study notes:** Keep a quick map of which enums are flags vs plain enums; many APIs assume exact bit semantics.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-event-private.h`
- **Purpose:** Internal event construction/queue/process API beyond public getters.
- **Important symbols/config:** `ClutterModifierSet` split (pressed/latched/locked); constructors for every concrete event subtype; `_clutter_event_push`, `_clutter_event_process_filters`, stage reinjection.
- **Dependencies:** Public `clutter-event.h`, input device/tool, stage/seat/event sequence types, graphene points.
- **Integration role:** Backend-to-core handoff layer for creating normalized `ClutterEvent` instances.
- **Risks:** Constructor misuse can create partially initialized events; queue APIs affect global main-context behavior.
- **Study notes:** Follow which constructors allocate/copy dynamic fields (`axes`, IM text) vs borrow.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-event.c`
- **Purpose:** Full event object implementation: storage layout, constructors, copy/free, queueing, filters, and query helpers.
- **Important symbols/config:**  
  - Union-backed event structs by `ClutterEventType`  
  - Boxed types: `ClutterEvent`, `ClutterEventSequence`  
  - Queue APIs on `ClutterContext->events_queue`  
  - Rich getters for coords/state/gesture/pad/IM details  
  - Logging helpers: `clutter_event_get_name()`, `clutter_event_describe()`
- **Dependencies:** Context/backend private headers, keysyms, input devices/tools, GLib async queue, graphene, math.
- **Integration role:** Central transport and interpretation layer between input backends and actor signal propagation.
- **Risks:**  
  - **Likely bug:** `clutter_event_get_distance()` reads source position twice (target ignored).  
  - **Likely bug:** touchpad swipe/hold descriptions use `touchpad_pinch.phase` instead of their own phase field.  
  - Event lifetime ownership is subtle (`do_copy` path vs direct push).
- **Study notes:** Validate all type-guarded getters against enum growth; this file is sensitive to missing switch cases when adding new event types.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-event.h`
- **Purpose:** Public event API for polling, filtering, introspection, and per-type data access.
- **Important symbols/config:** constants (`CLUTTER_CURRENT_TIME`, propagate/stop macros, button IDs), filter API, copy/free, all getters, gesture/scroll/pad/IM extensions.
- **Dependencies:** `clutter-types.h`, `clutter-input-device.h`, generated enum and type system.
- **Integration role:** Main consumer-facing interface for input handling in Clutter apps/components.
- **Risks:** Callers must respect per-type preconditions on getters; misuse is runtime-guarded but can produce defaults.
- **Study notes:** Cross-check function docs with actual guards in `.c` to avoid false assumptions (especially for newer gesture/pad/IM APIs).

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-fixed-layout.c`
- **Purpose:** Simple fixed-position layout manager (`ClutterFixedLayout`), equivalent policy to legacy `ClutterGroup`.
- **Important symbols/config:** computes preferred bounds from visible children’s fixed `x/y + preferred size`; allocates each child at `clutter_actor_get_fixed_position()` with preferred size.
- **Dependencies:** `ClutterLayoutManager`, actor child iteration APIs.
- **Integration role:** Non-reflow layout option for absolute-position UIs.
- **Risks:** No collision/overflow handling; hidden children excluded from requisition; behavior depends on child fixed-position state.
- **Study notes:** Good baseline for understanding minimal layout manager contract in Clutter.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-fixed-layout.h`
- **Purpose:** Public declaration for `ClutterFixedLayout`.
- **Important symbols/config:** derivable type declaration, constructor `clutter_fixed_layout_new()`.
- **Dependencies:** `clutter-layout-manager.h`, include guards.
- **Integration role:** Enables applications to instantiate/use fixed layout through standard Clutter type APIs.
- **Risks:** Derivable but class currently has no public virtual additions; subclassing has limited value unless internals are extended.
- **Study notes:** Mostly thin wrapper; behavior details live in `.c`.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-flatten-effect.c`
- **Purpose:** Concrete internal subclass of abstract `ClutterOffscreenEffect` used to implement actor offscreen redirect flattening.
- **Important symbols/config:** trivial type definition; `_clutter_flatten_effect_new()` constructor.
- **Dependencies:** `clutter-offscreen-effect`, actor private/internal headers.
- **Integration role:** Instantiable placeholder effect where abstract parent cannot be directly created.
- **Risks:** Intentionally behaviorless; any needed policy must exist in parent/offscreen pipeline.
- **Study notes:** Useful marker class in effect chain debugging.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-flatten-effect.h`
- **Purpose:** Internal/public-exported type declaration for `ClutterFlattenEffect`.
- **Important symbols/config:** final type macro/declaration; `_clutter_flatten_effect_new()`.
- **Dependencies:** `clutter-offscreen-effect.h`.
- **Integration role:** Type anchor for offscreen-redirect implementation.
- **Risks:** Internal naming (`_clutter_*`) indicates non-stable API intent despite export macro.
- **Study notes:** Track call sites where actor offscreen redirect toggles instantiate this effect.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-flow-layout.c`
- **Purpose:** Reflowing grid/flow layout manager with orientation, spacing, min/max line sizing, homogeneous mode, optional snap-to-grid.
- **Important symbols/config:**  
  - State: `orientation`, spacing, min/max row/col, `line_min/line_natural` caches, `snap_to_grid`, `is_homogeneous`  
  - Core methods: `get_preferred_width/height`, `allocate`, `set_container`  
  - Properties: `orientation`, `homogeneous`, `column-spacing`, `row-spacing`, `min/max-column-width`, `min/max-row-height`, `snap-to-grid`
- **Dependencies:** actor sizing/allocation APIs, `ClutterRequestMode`, `GArray`, GObject properties.
- **Integration role:** General-purpose wrapped layout for containers needing row/column flow and overflow behavior.
- **Risks:**  
  - Complex cache/recompute paths (`req_width/req_height`) can desync if assumptions break.  
  - Property enum typo `PROP_MIN_ROW_HEGHT` is internal but easy maintenance footgun.  
  - Vertical preferred-height spacing path appears asymmetrical (`col_spacing * line_count`), worth scrutiny.
- **Study notes:** Test matrix should cover orientation × snap mode × homogeneous × constrained size to catch regressions.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-flow-layout.h`
- **Purpose:** Public API for configuring `ClutterFlowLayout`.
- **Important symbols/config:** constructor and full setter/getter surface for orientation/homogeneous/spacing/row-column bounds/snap-to-grid.
- **Dependencies:** `clutter-layout-manager.h`.
- **Integration role:** Consumer-facing control plane over the flow algorithm implemented in `.c`.
- **Risks:** API allows broad parameter ranges; edge values (`-1`, `0`) have special semantics that callers must understand.
- **Study notes:** Pair each property with corresponding allocation behavior before changing defaults.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-focus-private.h`
- **Purpose:** Private helpers around `ClutterFocus` lifecycle and event/grab interaction.
- **Important symbols/config:** stage getter, current-actor setter wrapper, event propagation/update hooks, grab notifications; exported current-actor getter.
- **Dependencies:** `clutter-focus.h`, event/grab/actor/input-device types.
- **Integration role:** Internal coordination point between stage input dispatch and focus policy implementation.
- **Risks:** Focus transitions are timing-sensitive (`time_ms`, source device); misuse can produce stale focus actor.
- **Study notes:** Follow callers in stage/grab code to see real focus policy transitions.

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-focus.c`
- **Purpose:** Base `ClutterFocus` object plumbing and vfunc dispatch wrappers.
- **Important symbols/config:**  
  - Private data: owning `ClutterStage *stage`  
  - Construct-only `stage` property  
  - Finalize clears current actor via vfunc then unrefs stage  
  - Wrappers: `set/get_current_actor`, `notify_grab`, `propagate_event`, optional `update_from_event`
- **Dependencies:** GObject private instance API, `ClutterGrab`, `ClutterStage`, class vfuncs.
- **Integration role:** Framework class enabling different focus strategies via subclass vfunc implementations.
- **Risks:** Base class assumes subclass provides functional `set_current_actor/get_current_actor/propagate_event/notify_grab`; null/invalid implementations would fail at runtime.
- **Study notes:** Inspect concrete subclasses to understand actual focus semantics (keyboard vs pointer focus, grabs, event-driven updates).

### FILE: `sources/desktop/mutter/clutter/clutter/clutter-focus.h`
- **Purpose:** Public class definition for focus-management strategy objects.
- **Important symbols/config:** derivable type; vfunc contract for actor focus setting/query, event propagation, optional event-driven updates, grab notifications.
- **Dependencies:** `clutter-grab.h`, `clutter-types.h`.
- **Integration role:** Extensibility boundary for stage-level focus policy in Clutter.
- **Risks:** No default behavior documented here; subclass contract must be followed carefully to keep focus and grab state coherent.
- **Study notes:** Treat as interface-like class; most behavior is defined by subclass implementations, not this header.

