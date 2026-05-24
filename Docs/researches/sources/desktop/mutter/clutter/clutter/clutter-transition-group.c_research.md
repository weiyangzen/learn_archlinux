# Research: sources/desktop/mutter/clutter/clutter/clutter-transition-group.c

Source group: `group-011538-9611c84c4ef6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/clutter/clutter/clutter-stage.c`
- **Purpose**: Core implementation of `ClutterStage` (top-level scene/window actor): stage lifecycle, layout, painting, input event routing/picking, grabs, focus, viewport/projection math, and capture/snapshot APIs.
- **Important symbols/configuration**:
  - Private state: `ClutterStagePrivate` (`impl`, projection/view matrices, `viewport`, `event_queue`, pending relayouts, `topmost_grab`, gesture array, `update_scheduled`, `is_active`).
  - Signals: `before-update`, `prepare-frame`, `before-paint`, `after-paint`, `skipped-paint`, `after-update`, `paint-view`, `presented`, `gl-video-memory-purged`.
  - Properties: `perspective` (readable), `key-focus` (rw), `is-grabbed` (readable).
  - Render constants/limits: `MAX_FRUSTA 64`, default stage color white.
  - View/projection pipeline: `clutter_stage_update_view_perspective()`, `_clutter_stage_dirty_projection()`, `_clutter_stage_dirty_viewport()`, `_clutter_stage_maybe_setup_viewport()`.
- **Dependencies**:
  - Heavy coupling with Clutter internals: stage window/view, backend/context/seat/sprite/focus/grab/frame clock, paint/pick contexts.
  - Uses Cogl (`CoglFramebuffer`, textures, readback) and Graphene math (`matrix`, `frustum`, `ray`), plus MTK region/rectangle ops.
- **Integration role**:
  - Main bridge between scenegraph (`ClutterActor`) and backend-specific stage windowing.
  - Drives per-view update scheduling and paint entry (`clutter_stage_paint_view`), feeds input to focus chains/sprites, and exposes snapshot/capture helpers used by other components.
- **Risks / edge cases**:
  - Very high responsibility concentration; regressions can affect rendering, input, accessibility, and timing.
  - Event compression logic (motion/touch) and sprite consistency checks are subtle.
  - Multi-view capture is partially limited (`read_pixels` explicitly reads only first view).
  - Projection/viewport updates depend on dirty flags and redraw scheduling correctness.
- **Study notes**:
  - Trace flow: queue event → `_clutter_stage_process_queued_events()` → `clutter_stage_process_event()`/focus propagation.
  - Trace render flow: schedule update → layout finish → `paint-view` signal/default handler.
  - Pay attention to grab stack transitions (`clutter_grab_activate`, `clutter_stage_unlink_grab`) and notification side effects.

## `sources/desktop/mutter/clutter/clutter/clutter-stage.h`
- **Purpose**: Public API and type declarations for `ClutterStage`, including key stage operations and frame presentation metadata (`ClutterFrameInfo`).
- **Important symbols/configuration**:
  - `ClutterStageClass` vfunc hooks: `before_paint`, `paint_view`, `skipped_paint`.
  - `ClutterPerspective`, `ClutterFrameInfo`, `ClutterFrameInfoFlag` definitions.
  - API surface for focus, picking, redraw scheduling, capture/paint-to-buffer/framebuffer/content, grab management, sprite iteration, active state.
- **Dependencies**:
  - Requires actor, grab, stage-view, MTK types, Cogl pixel/framebuffer types via public signatures.
- **Integration role**:
  - Contract boundary for users/subclasses of stage; mirrors major capabilities implemented in `clutter-stage.c`.
- **Risks / edge cases**:
  - Public ABI sensitivity: property/signal semantics must remain stable.
  - Some APIs expose low-level rendering/capture details that are backend-scale dependent.
- **Study notes**:
  - Cross-check header APIs against internal behavior in `clutter-stage.c` for multi-view and scaling semantics.

## `sources/desktop/mutter/clutter/clutter/clutter-texture-content.c`
- **Purpose**: Implements `ClutterTextureContent`, a `ClutterContent` wrapper around a `CoglTexture`.
- **Important symbols/configuration**:
  - Private field: `CoglTexture *texture`.
  - Content interface hooks: `paint_content`, `get_preferred_size`.
  - Constructor: `clutter_texture_content_new_from_texture(texture, clip)` supports optional sub-texture clipping.
- **Dependencies**:
  - Clutter content/actor/paint-node internals and Cogl texture APIs.
- **Integration role**:
  - Reusable content object for painting texture-backed actor content; used by stage snapshot path (`paint_to_content` returns this type).
- **Risks / edge cases**:
  - Content invalidation is manual if underlying texture data changes.
  - `clip` path depends on sub-texture creation success semantics.
- **Study notes**:
  - Track ownership/ref behavior: object holds texture reference; finalize clears it.

## `sources/desktop/mutter/clutter/clutter/clutter-texture-content.h`
- **Purpose**: Public declarations for `ClutterTextureContent`.
- **Important symbols/configuration**:
  - Final type macro/declaration.
  - APIs: `new_from_texture`, `get_texture`.
- **Dependencies**:
  - Publicly exposes Cogl/MTK types in signatures.
- **Integration role**:
  - Minimal API layer for creating/querying texture-backed content objects.
- **Risks / edge cases**:
  - API users must manage external texture mutation + invalidation correctly.
- **Study notes**:
  - Pair with content interface behavior in `.c` to understand repaint triggers.

## `sources/desktop/mutter/clutter/clutter/clutter-timeline-private.h`
- **Purpose**: Internal-only prototypes for frame-clock-driven timeline advancement.
- **Important symbols/configuration**:
  - `_clutter_timeline_advance(timeline, tick_time)` and `_clutter_timeline_do_tick(timeline, tick_time)`.
- **Dependencies**:
  - Internal consumers (e.g., transition group) rely on these non-public entry points.
- **Integration role**:
  - Separates private scheduler hooks from public timeline API.
- **Risks / edge cases**:
  - Private ABI changes can break internal callers if not synchronized.
- **Study notes**:
  - See `.c` for semantics difference: forced advance vs normal tick lifecycle.

## `sources/desktop/mutter/clutter/clutter/clutter-timeline.c`
- **Purpose**: Full `ClutterTimeline` engine: playback state machine, frame-clock integration, markers, repeat/auto-reverse, and easing/progress computation.
- **Important symbols/configuration**:
  - Private state includes actor/frame-clock association, delay source, elapsed/delta timing, repeat counters, progress function/mode params, marker hash table.
  - Signals: `new-frame`, `started`, `paused`, `completed`, `marker-reached`, `stopped`.
  - Properties: `actor`, `delay`, `duration`, `direction`, `auto-reverse`, `repeat-count`, `progress-mode`, `frame-clock`.
  - Core loop: `_clutter_timeline_do_tick()` → `clutter_timeline_do_frame()`.
- **Dependencies**:
  - Frame clock scheduler, actor stage-view changes, easing functions, GLib main loop (`g_timeout_add`) for delay.
- **Integration role**:
  - Timing backbone for transitions/animations; binds to actor-chosen frame clock or explicit custom frame clock.
- **Risks / edge cases**:
  - Complex completion/repeat/auto-reverse interactions; signal handlers can mutate timeline state mid-frame.
  - Detached actor timelines are warned as unsupported when no frame clock is available.
  - Clock rollback handling drops frame delta (intentional but behavior-sensitive).
- **Study notes**:
  - Read `clutter_timeline_do_frame()` carefully; it encodes most tricky behavior.
  - Marker logic supports absolute and relative markers; hit detection depends on direction and delta window.

## `sources/desktop/mutter/clutter/clutter/clutter-timeline.h`
- **Purpose**: Public API for timeline lifecycle, control, progress/easing, markers, and frame-clock association.
- **Important symbols/configuration**:
  - `ClutterTimelineClass` virtual signals.
  - `ClutterTimelineProgressFunc` custom easing hook.
  - Constructors for actor-bound and frame-clock-bound timelines.
- **Dependencies**:
  - Depends on Clutter core types, frame-clock type, and Graphene points for cubic bezier parameters.
- **Integration role**:
  - External-facing control surface used by transitions and higher-level animation APIs.
- **Risks / edge cases**:
  - API allows mutually exclusive actor vs frame-clock models; callers must avoid conflicting setup.
- **Study notes**:
  - Pair API usage with `.c` constraints (`duration > 0`, `mode != CUSTOM` for set_progress_mode, etc.).

## `sources/desktop/mutter/clutter/clutter/clutter-transition-group.c`
- **Purpose**: `ClutterTransitionGroup` that runs multiple `ClutterTransition` instances in parallel under one timeline envelope.
- **Important symbols/configuration**:
  - Storage: `GHashTable *transitions`.
  - Overrides timeline hooks: `started` and `new_frame`.
  - Uses private `_clutter_timeline_advance()` to push per-frame delta into child transitions.
- **Dependencies**:
  - Depends on `ClutterTransition` and timeline internals (`clutter-timeline-private.h`).
- **Integration role**:
  - Coordination layer: propagates animatable attachment and synchronizes child duration/direction with group.
- **Risks / edge cases**:
  - Child timelines are force-driven each group frame; any child-side assumptions about standalone scheduling can be violated.
  - Hash-table iteration order is unspecified.
- **Study notes**:
  - Group duration bounds child playback (children are effectively clipped/scaled to group timeline).

## `sources/desktop/mutter/clutter/clutter/clutter-transition-group.h`
- **Purpose**: Public declarations for transition groups.
- **Important symbols/configuration**:
  - Final type declaration.
  - APIs: create group, add/remove one transition, remove all.
- **Dependencies**:
  - Requires base `ClutterTransition` type.
- **Integration role**:
  - Public composition API for concurrent transition orchestration.
- **Risks / edge cases**:
  - Ownership semantics matter: group holds refs until removed/cleared.
- **Study notes**:
  - Simple wrapper header; behavior details live in `.c`.

## `sources/desktop/mutter/clutter/clutter/clutter-transition.c`
- **Purpose**: Abstract `ClutterTransition` implementation on top of `ClutterTimeline`; computes interpolated values from `ClutterInterval` and applies them via subclass `compute_value`.
- **Important symbols/configuration**:
  - Private state: `interval`, `animatable`, `remove_on_complete`.
  - Class vfuncs: `attached`, `detached`, `compute_value`.
  - Timeline hook: on `new-frame`, compute progress and invoke `compute_value`.
  - `remove_on_complete` handled on `stopped(is_finished=TRUE)`.
  - Convenience value setters create/transform interval values (`set_from[_value]`, `set_to[_value]`).
- **Dependencies**:
  - Uses `ClutterAnimatable`, `ClutterInterval`, timeline APIs/signals, and GLib `GValue` conversion.
- **Integration role**:
  - Base class for concrete transitions; bridges time progression to property/value interpolation.
- **Risks / edge cases**:
  - Type conversion in `set_value` may fail at runtime (warn-only behavior).
  - Animatable attach/detach lifecycle must align with timeline actor binding.
- **Study notes**:
  - Start with `clutter_transition_new_frame()` and `clutter_transition_set_animatable()` for core flow.

## `sources/desktop/mutter/clutter/clutter/clutter-transition.h`
- **Purpose**: Public abstract API for transitions.
- **Important symbols/configuration**:
  - `ClutterTransitionClass` vfunc contract (`attached`, `detached`, `compute_value`).
  - APIs for interval, from/to values, animatable binding, remove-on-complete policy.
- **Dependencies**:
  - Built on top of `ClutterTimeline`; references `ClutterAnimatable` and `ClutterInterval`.
- **Integration role**:
  - Defines extension points for concrete transition subclasses and user-facing transition setup.
- **Risks / edge cases**:
  - Subclasses must implement `compute_value` correctly; otherwise timeline ticks do no effective animation.
- **Study notes**:
  - Header is concise; most behavioral guarantees/side effects are in `.c` and inherited timeline behavior.

