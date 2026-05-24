# Research: sources/desktop/mutter/clutter/clutter/clutter-paint-volume-private.h

Source group: `group-011536-dfe63e328483`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-paint-node-private.h`
- **Purpose:** Internal definition of the paint-graph node base type and paint operation payloads used by Clutter’s render graph.
- **Important symbols/config:** `_ClutterPaintNode` intrusive tree links (`parent/first_child/...`), `operations` (`GArray`), manual `ref_count`; `ClutterPaintNodeClass` vfuncs (`pre_draw/draw/post_draw/finalize/get_framebuffer`); `PaintOpCode` and `_ClutterPaintOperation`.
- **Dependencies:** GLib/GObject type system, `CoglFramebuffer/CoglPrimitive`, paint context/backend headers.
- **Integration role:** Contract between public paint-node APIs and concrete node subclasses in `clutter-paint-nodes.c`.
- **Risks:** Lifetime correctness depends on manual refcount + child ownership discipline; operation union requires opcode-consistent cleanup.
- **Study notes:** `clutter_effect_node_*` is exposed from here even though this is a private header, signaling mixed internal/public layering.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-paint-node.c`
- **Purpose:** Core implementation of `ClutterPaintNode`: type registration, refcounting, child-tree management, paint operation storage, recursive painting.
- **Important symbols/config:** Fundamental type registration (`clutter_paint_node_get_type` + custom `GTypeValueTable`); APIs for add rectangle/texture/primitive ops; `_clutter_paint_node_create`; framebuffer lookup via parent chain.
- **Dependencies:** GObject internals (`GValue` collectors), Cogl primitives/framebuffers, `ClutterPaintContext`.
- **Integration role:** Base engine that all specific render-node subclasses rely on.
- **Risks:** `clutter_paint_node_paint()` always traverses children even when `pre_draw` is false; this is intentional but easy to misread. Parent/child list invariants must hold or traversal/finalization can corrupt state.
- **Study notes:** Operation cleanup is centralized in `clutter_paint_operation_clear()`, so any new opcode must be added there.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-paint-node.h`
- **Purpose:** Public API for paint-node lifecycle, naming, child management, geometry submission, and `GValue` helpers.
- **Important symbols/config:** `CLUTTER_TYPE_PAINT_NODE`, add-* drawing methods, `clutter_paint_node_paint`, `clutter_value_*_paint_node`, autoptr cleanup macro.
- **Dependencies:** Public Clutter types + Cogl.
- **Integration role:** Stable ABI surface used by actor/effect rendering code to build render graphs.
- **Risks:** API permits heterogeneous operations; misuse is mostly runtime-checked (`g_return_if_fail`) not compile-time enforced.
- **Study notes:** Header keeps node opaque; internal layout stays private in `-private.h`.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-paint-nodes.c`
- **Purpose:** Implements concrete `ClutterPaintNode` subclasses (root, transform, pipeline, color, texture, clip, actor, effect, layer, blit, blur, dummy) and node-type initialization.
- **Important symbols/config:** `clutter_paint_node_init_types()` creates shared default pipelines; each subclass overrides vfuncs to push/pop framebuffer, matrices, color-state, clips, offscreen rendering, blur, or blits.
- **Dependencies:** Cogl draw APIs, actor private APIs, blur subsystem, paint context private APIs.
- **Integration role:** Real render-graph execution units used during stage painting.
- **Risks:** Heavy reliance on push/pop symmetry (framebuffer/matrix/color-state/clip); imbalance would cascade across render passes. Dummy/effect nodes store raw actor/effect pointers without obvious refs here (ownership assumptions external).
- **Study notes:** `ClutterLayerNode` is the offscreen-composite pattern; `ClutterBlurNode` extends it by post-processing offscreen texture.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-paint-nodes.h`
- **Purpose:** Public declarations for concrete paint-node constructors/types.
- **Important symbols/config:** Type macros + `*_new()` for color/texture/clip/pipeline/actor/root/layer/transform/blit/blur nodes.
- **Dependencies:** Clutter public enums/types and Cogl.
- **Integration role:** Entry points for render-graph construction by higher layers.
- **Risks:** Constructors depend on prior internal setup (`clutter_paint_node_init_types`) for default pipelines.
- **Study notes:** `BlitNode` API explicitly constrains valid operations to blit rectangles.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-paint-volume-private.h`
- **Purpose:** Internal representation and utilities for 3D/2D paint volumes used in culling and paint bounds.
- **Important symbols/config:** `_ClutterPaintVolume` with 8 vertices + bitfields (`is_empty/is_complete/is_2d/is_axis_aligned`) and precedence invariants.
- **Dependencies:** Actor/stage/private clutter math types (graphene).
- **Integration role:** Shared geometry primitive for actor paint-volume computation and visibility/cull logic.
- **Risks:** Lazy-computed vertices require callers to respect completeness/emptiness invariants.
- **Study notes:** Vertex ordering is intentionally optimized for common 2D cases (front 4 vertices).

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-paint-volume.c`
- **Purpose:** Full paint-volume operations: init/copy/free, dimension setters/getters, transforms, union, projection, culling, stage box extraction.
- **Important symbols/config:** `_clutter_paint_volume_complete`, `_clutter_paint_volume_axis_align`, `_clutter_paint_volume_transform[_relative]`, `_clutter_paint_volume_get_stage_paint_box`, `clutter_paint_volume_union`.
- **Dependencies:** Graphene math, Cogl matrix helpers, actor/stage private APIs, `clutter_private.h` utilities.
- **Integration role:** Core geometric backend for paint invalidation/culling/picking preparation.
- **Risks:** Precision/rounding differences between 2D fast path and 3D effect-enlarged path can change repaint extents; assumption `pv->actor == another_pv->actor` is enforced and must hold.
- **Study notes:** Performance-driven design: stack-alloc-friendly init + lazy vertex completion.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-pan-gesture.c`
- **Purpose:** Implements pan gesture recognition with threshold, axis constraints, point-count constraints, delta accumulation, and velocity estimation.
- **Important symbols/config:** `EVENT_HISTORY_*` ring-buffer behavior, `pan-update` signal, properties (`begin-threshold`, `pan-axis`, `min/max-n-points`, `required-button`), centroid/velocity/delta getters.
- **Dependencies:** `ClutterGesture` lifecycle, event APIs, actor coordinate transforms, graphene vectors.
- **Integration role:** Reusable input action for drag/pan UX components.
- **Risks:** `self->button` is exposed via getter but not updated in shown code (likely always 0). Property spec defaults (`begin-threshold`/`max-n-points`) differ from runtime initialization intent/docs, which can confuse bindings/introspection users.
- **Study notes:** Gesture keeps centroid stable across finger changes by integrating deltas instead of directly averaging live points.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-pan-gesture.h`
- **Purpose:** Public API for `ClutterPanGesture`.
- **Important symbols/config:** Constructor, threshold/axis/point-count/button accessors, centroid/velocity/delta (absolute and actor-relative) queries.
- **Dependencies:** `ClutterGesture` and public enums.
- **Integration role:** Header contract for app/toolkit gesture consumers.
- **Risks:** Behavior nuances (threshold gating, ring-buffer velocity window) are implementation-defined and not obvious from API signatures.
- **Study notes:** Distinguishes actor-relative vs absolute coordinate APIs throughout.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-pango.h`
- **Purpose:** Convenience umbrella to include Clutter-Pango integration headers.
- **Important symbols/config:** Temporarily defines `__CLUTTER_H_INSIDE__` to bypass direct-include guards.
- **Dependencies:** Pango-related Clutter subheaders (`clutter-text`, text-buffer/node, actor-pango).
- **Integration role:** Single include point for text/pango APIs.
- **Risks:** Include-order assumptions around guard macro toggling if reused in unusual preprocessing contexts.
- **Study notes:** Pure aggregator, no runtime logic.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-pick-context-private.h`
- **Purpose:** Private extensions for creating/testing `ClutterPickContext`.
- **Important symbols/config:** `clutter_pick_context_new_for_view`, `clutter_pick_context_steal_stack`, `clutter_pick_context_intersects_box`.
- **Dependencies:** Pick context public API + private pick stack.
- **Integration role:** Internal bridge from stage picking code to pick-stack internals.
- **Risks:** Private constructor contract (point/ray validity) is implicit here.
- **Study notes:** Keeps stack transfer (`steal`) internal/private.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-pick-context.c`
- **Purpose:** Boxed, refcounted pick context holding pick mode, pick stack, point/ray query state.
- **Important symbols/config:** `clutter_pick_context_*` ref/unref/destroy, log push/pop helpers delegating to `ClutterPickStack`.
- **Dependencies:** Clutter backend/types, graphene ray/point, pick stack.
- **Integration role:** Per-pick operation state container used across traversal.
- **Risks:** `clutter_pick_context_destroy()` calls dispose before `unref`; `unref` can dispose again (safe due clear-pointer, but surprising lifecycle pattern).
- **Study notes:** `new_for_view()` currently doesn’t use `view` directly in shown code.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-pick-context.h`
- **Purpose:** Public API for reference-counted pick context operations.
- **Important symbols/config:** boxed type, ref/unref/destroy, mode query, pick logging, clip/transform stack manipulation.
- **Dependencies:** GLib object system + stage-view types.
- **Integration role:** Exposes picking traversal primitives to internal/public callers.
- **Risks:** Correct push/pop pairing is caller responsibility.
- **Study notes:** No direct actor search API here; search is done via private pick stack.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-pick-stack-private.h`
- **Purpose:** Private interface for `ClutterPickStack` (recording and resolving pick hits).
- **Important symbols/config:** log pick/overlap, clip/transform stack ops, `search_actor`, `seal`.
- **Dependencies:** GLib, Cogl context/matrix stack, Clutter actor/stage types.
- **Integration role:** Backend data structure for hit-testing after scene traversal.
- **Risks:** API assumes strict mutation-before-seal discipline.
- **Study notes:** Has autoptr cleanup helper for internal RAII usage.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-pick-stack.c`
- **Purpose:** Implementation of pick record storage, projection, clip-aware ray/point hit-testing, and topmost-actor search.
- **Important symbols/config:** `Record/PickRecord/PickClipRecord`; matrix-entry snapshot per record; `ray_intersects_input_region`; front-to-back reverse linear search; optional clear-area computation with `MtkRegion`.
- **Dependencies:** Cogl matrix stack/entries, graphene geometry tests, Clutter actor paint/allocation APIs, MTK region utilities.
- **Integration role:** Core picking resolver for input dispatch.
- **Risks:** Geometry inclusivity/exclusivity handling is subtle (manual right/bottom border exclusion). Requires correct sealed state and weak-pointer maintenance to avoid stale actor pointers.
- **Study notes:** Optimized fast path for axis-aligned 2D quads; degrades to triangle tests for transformed quads.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-pipeline-cache.c`
- **Purpose:** GObject cache of `CoglPipeline` variants keyed by logical group/slot and color-transform source/target state.
- **Important symbols/config:** `ClutterPipelineCache` with group hash table; `PipelineGroupEntry` dynamic slot array; color-transform key hashing/equality.
- **Dependencies:** `clutter-color-state-private` key/uniform helpers, GLib hash tables, Cogl pipeline copy/update.
- **Integration role:** Avoids rebuilding equivalent pipeline state repeatedly while still updating per-use uniforms.
- **Risks:** `slot` is signed `int`; negative values are not explicitly validated and can cause pathological realloc behavior in `set_pipeline`.
- **Study notes:** `get_pipeline()` returns a copy, not shared mutable pipeline.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-pipeline-cache.h`
- **Purpose:** Public type and API declarations for pipeline cache.
- **Important symbols/config:** `ClutterPipelineGroup` typedef (`gpointer` identity key), get/set/unset/unset-all APIs.
- **Dependencies:** Clutter color-state API and Cogl.
- **Integration role:** Common utility used by rendering code to cache transformed pipeline templates.
- **Risks:** Group key lifetime/uniqueness is external caller responsibility.
- **Study notes:** API implies per-group logical namespace with integer slot subdivision.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-press-gesture.c`
- **Purpose:** Abstract base implementation for press-like gestures (single/double/multi press + long-press timing + cancel threshold).
- **Important symbols/config:** Private state for press coords/button/modifiers, long-press and next-press timeouts, press count; virtual hooks `press/release/long_press`; properties (`cancel-threshold`, `long-press-duration-ms`, `pressed`, `required-button`).
- **Dependencies:** `ClutterGesture`, `ClutterSettings` timing properties, GLib timeouts, graphene point math.
- **Integration role:** Reusable foundation for concrete click/tap/long-press gesture types.
- **Risks:** Property default metadata and runtime initialization differ (`cancel-threshold` pspec default 0 vs init constant 36), which may confuse introspection users. Timeout/state transitions are complex and sensitive to edge ordering.
- **Study notes:** Multi-press handling intentionally “re-seeds” instead of cancelling when second press mismatches constraints.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-press-gesture.h`
- **Purpose:** Public derivable API for press gesture base class.
- **Important symbols/config:** Class vfuncs (`press`, `release`, `long_press`) and accessor/mutator APIs for thresholds, timings, button/state/coords/press-count.
- **Dependencies:** `ClutterGesture` and public Clutter types.
- **Integration role:** Contract for implementing higher-level press gesture variants.
- **Risks:** Subclasses must honor base state machine expectations.
- **Study notes:** Exposes both actor-relative and absolute coordinate getters.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-private.h`
- **Purpose:** Central internal Clutter utility header: private flags, context access, math helpers, cull enums, signal accumulators, transformation helper declarations.
- **Important symbols/config:** `ClutterPrivateFlags` bits and macros (`CLUTTER_IN_PAINT`, etc.), `I_()` static-string interning, `clutter_round_to_256ths`.
- **Dependencies:** Core Clutter subsystems (backend/context/effect/event/layout/pipeline cache/settings/stage), GLib.
- **Integration role:** Shared private infrastructure included across many internal compilation units.
- **Risks:** Global/private macros can hide side effects; flag misuse can create reentrancy bugs.
- **Study notes:** Declares `_clutter_util_fully_transform_vertices`, a key helper used by paint-volume projection.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-property-transition.c`
- **Purpose:** `ClutterTransition` subclass that animates a named `ClutterAnimatable` property via interval interpolation.
- **Important symbols/config:** Private `property_name` + resolved `GParamSpec`; hooks `attached/detached/compute_value`; interval auto-fill from animatable initial state if endpoints missing.
- **Dependencies:** Animatable interface, interval API, transition lifecycle, GValue transform machinery.
- **Integration role:** Main property-tween adapter between timeline progress and object property updates.
- **Risks:** Type-conversion branch logic is subtle; incorrect value-type assumptions will surface at runtime via transform failure warnings.
- **Study notes:** `new_for_actor()` is convenience constructor that pre-binds transition to an actor.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-property-transition.h`
- **Purpose:** Public declarations for property transition type and property-name APIs.
- **Important symbols/config:** Derivable type macro, constructors, set/get property-name.
- **Dependencies:** Clutter transition/types headers.
- **Integration role:** Public animation API surface for property tweening.
- **Risks:** Property name resolution is deferred until attached to animatable; invalid names fail silently via missing pspec.
- **Study notes:** Class struct intentionally private except parent class.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-scroll-controller.c`
- **Purpose:** Action controller that normalizes scroll events (discrete/smooth, axis filtering, direction handling) and emits a unified `scroll` signal.
- **Important symbols/config:** `flags` property (`ClutterScrollControllerFlags`), accumulated deltas, current sprite/source tracking, `scroll` signal payload `(sprite, source, dx, dy)`.
- **Dependencies:** Clutter action/event/stage/backend/sprite/context APIs; math for discrete quantization.
- **Integration role:** Input abstraction layer for actors needing scroll behavior independent of raw event details.
- **Risks:** `current_scroll_source` is compared for reset but not updated in shown handler, so accumulation may reset unexpectedly each event. Inversion logic flips accumulated totals, which may interact unexpectedly with partial discrete accumulation.
- **Study notes:** Ignores pointer-emulated scroll events by design.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-scroll-controller.h`
- **Purpose:** Public API for scroll controller action.
- **Important symbols/config:** Final type declaration and constructor with behavior flags.
- **Dependencies:** `ClutterAction`, scroll enums/flags.
- **Integration role:** Consumer-facing creation point for attaching scroll handling to actors.
- **Risks:** Most behavior is flag-driven and signal-based; misuse comes from wrong flag combinations rather than API shape.
- **Study notes:** No direct getters/setters beyond construct-time flags in this header.

## FILE: `sources/desktop/mutter/clutter/clutter/clutter-seat-private.h`
- **Purpose:** Private seat/device management declarations not exposed in public API.
- **Important symbols/config:** `clutter_seat_destroy`, pointer position init, virtual source pointer getter.
- **Dependencies:** Core Clutter input device types.
- **Integration role:** Internal input backend lifecycle/control hooks.
- **Risks:** Private lifecycle function (`destroy`) implies strict ownership expectations by backend/core code.
- **Study notes:** Minimal header; implementation details live elsewhere.

