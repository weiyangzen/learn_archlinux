# Research: sources/desktop/mutter/clutter/clutter/clutter-input-device-private.h

Source group: `group-011532-b8c91dcb0399`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/clutter/clutter/clutter-frame-clock.c`
- **Purpose:** Core frame scheduler/state machine for Clutter rendering; computes when to dispatch frames, tracks presentation feedback, and adapts timing for fixed/variable/passive modes.
- **Important symbols/config:** `ClutterFrameClockState` (10-state FSM), `ClutterFrameClockMode`, `Frame` pool of 3 (double/triple buffering tracking), `SYNC_DELAY_FALLBACK_FRACTION`, `MINIMUM_REFRESH_RATE`, dynamic max-update estimation (`longterm_*`, `shortterm_*`), deferred scheduling queue.
- **Dependencies:** GLib/GObject (`GSource`, `GQueue`, signals), optional `timerfd` (`HAVE_TIMERFD`), Clutter timeline internals (`_clutter_timeline_do_tick`), debug/tracing (`CLUTTER_NOTE`, COGL trace), extrapolation helper `mtk_extrapolate_next_interval_boundary`.
- **Integration role:** Bridges compositor feedback (`notify_presented`, `notify_ready`) with app/timeline advancement and frame listener callbacks; also supports passive backend-driven scheduling via `ClutterFrameClockDriver`.
- **Risks:** Complex FSM transitions are easy to break; timing math sensitive to missing/zero presentation timestamps; triple-buffering decisions depend on debug flags/measurement quality; frame pool assumptions (`3`) imply invariants around dispatch/presentation ordering.
- **Study notes:** Trace lifecycle around `schedule_update*()` → `dispatch()` → `notify_presented()/notify_ready()`; understand inhibit/reschedule paths and deferred times because they gate latency/power behavior.

### `sources/desktop/mutter/clutter/clutter/clutter-frame-clock.h`
- **Purpose:** Public API for frame clock control, scheduling, and callbacks.
- **Important symbols/config:** `ClutterFrameResult`, `ClutterFrameClockMode`, `ClutterFrameListenerIface` (`before_frame`, `frame`, `new_frame`), `ClutterFrameClockDriverClass::schedule_update`.
- **Dependencies:** GObject type system; `ClutterFrame`, `ClutterFrameInfo`, `ClutterTimeline`.
- **Integration role:** Contract used by rendering pipeline and backends to drive frame dispatch and report presentation.
- **Risks:** API exposes sequencing-sensitive calls (`notify_ready/presented`, schedule variants); misuse can desync state machine.
- **Study notes:** Pair this header with `clutter-frame-clock.c` to map each API to expected state preconditions.

### `sources/desktop/mutter/clutter/clutter/clutter-frame-private.h`
- **Purpose:** Private struct/layout for `ClutterFrame` metadata passed through frame dispatch.
- **Important symbols/config:** `_ClutterFrame` fields for expected presentation/deadline/result; `ClutterFrameRelease`; private constructor macro wrapping `clutter_frame_new`.
- **Dependencies:** `clutter-frame.h`, `grefcount`.
- **Integration role:** Shared internal data carrier between frame clock and frame consumers.
- **Risks:** Private ABI; any field-order/semantic change impacts internal callers.
- **Study notes:** Key for understanding how frame expectations/deadlines are attached before listener callbacks.

### `sources/desktop/mutter/clutter/clutter/clutter-frame.c`
- **Purpose:** Implements boxed/refcounted `ClutterFrame` object and basic accessors/mutators.
- **Important symbols/config:** `G_DEFINE_BOXED_TYPE`, `clutter_frame_ref/unref`, constructor `(clutter_frame_new)`, result API (`set_result`, `get_result`, `has_result`).
- **Dependencies:** GLib refcount and allocator.
- **Integration role:** Lightweight per-frame payload object created by frame clock and optionally subclass-sized by listeners.
- **Risks:** `get_result` warns/returns fallback if unset; callers must ensure `has_result` or set result consistently.
- **Study notes:** Simple but central ownership model; verify release callback usage in custom frame types.

### `sources/desktop/mutter/clutter/clutter/clutter-frame.h`
- **Purpose:** Public `ClutterFrame` API for reading timing/deadline info and publishing frame result.
- **Important symbols/config:** accessors for count, expected presentation, deadline, result state; autoptr cleanup.
- **Dependencies:** frame clock header for `ClutterFrameResult`.
- **Integration role:** Interface used inside `before_frame/frame` callbacks.
- **Risks:** Consumers may assume expected presentation/deadline always present; both are explicitly optional.
- **Study notes:** Treat returned booleans on getters as required guards.

### `sources/desktop/mutter/clutter/clutter/clutter-gesture.c`
- **Purpose:** Abstract gesture recognizer engine (`ClutterAction` subclass) with multi-point sequence tracking and cross-gesture arbitration.
- **Important symbols/config:** `ClutterGestureState` machine (WAITING/POSSIBLE/RECOGNIZING/COMPLETED/CANCELLED), `GestureSequenceData`, relationship tables (`in_relationship_with`, `cancel_on_recognizing`, `can_not_cancel`), signals (`should-handle-sequence`, `may-recognize`, `recognize`, `end`, `cancel`).
- **Dependencies:** Clutter event/stage/backend internals, actor meta/action virtuals, Graphene points, GLib arrays/hash tables.
- **Integration role:** Central policy layer for gesture lifecycle, implicit grabs, and conflict resolution among gestures sharing points.
- **Risks:** State transition assertions are strict; cancellation/relationship logic is subtle; sequence/event bookkeeping (`previous/latest`) can break coordinate APIs if not maintained.
- **Study notes:** Read `set_state()` and `clutter_gesture_handle_event()` first; they encode most behavioral invariants and race-prevention logic.

### `sources/desktop/mutter/clutter/clutter/clutter-gesture.h`
- **Purpose:** Public/derivable API for implementing custom gestures.
- **Important symbols/config:** `ClutterGestureClass` vfuncs (`should_handle_sequence`, point handlers, influence hooks), getters for points/events/coords, state control (`set_state`, `cancel`, `reset`), `can_not_cancel`.
- **Dependencies:** `ClutterAction`, event/point types.
- **Integration role:** Extension surface for gesture subclasses and users wiring behavior to signals/state.
- **Risks:** Implementors must respect allowed state transitions; incorrect influence hooks can cause unexpected cancellation behavior.
- **Study notes:** Mandatory subclass hook is effectively `should_handle_sequence`; default warns and rejects input.

### `sources/desktop/mutter/clutter/clutter/clutter-grab-private.h`
- **Purpose:** Private structure/API for stage grab objects.
- **Important symbols/config:** `_ClutterGrab` carries `stage`, `actor`, ownership flag, and linked-list pointers (`prev/next`) used for grab stack/chaining.
- **Dependencies:** `clutter-grab.h`, `clutter-stage.h`.
- **Integration role:** Internal state backing public grab activation/dismiss/revocation.
- **Risks:** `prev/next` semantics drive revoked state; corruption here affects input routing.
- **Study notes:** Pair with stage/grab-stack code to understand lifetime and revocation transitions.

### `sources/desktop/mutter/clutter/clutter/clutter-grab.c`
- **Purpose:** Concrete `ClutterGrab` object lifecycle and minimal state exposure.
- **Important symbols/config:** `revoked` read-only property, `clutter_grab_new`, `clutter_grab_notify`, `clutter_grab_is_revoked` (`prev != NULL`), dispose/finalize ownership behavior.
- **Dependencies:** GObject, private grab struct, actor destruction helper.
- **Integration role:** Object wrapper passed around for grab token control and revocation observation.
- **Risks:** `revoked` is inferred from linked-list position, not explicit bool; relies on external code maintaining links correctly.
- **Study notes:** `activate`/`dismiss` are declared in header but implemented elsewhere; this file is only part of the grab system.

### `sources/desktop/mutter/clutter/clutter/clutter-grab.h`
- **Purpose:** Public API for `ClutterGrab` tokens.
- **Important symbols/config:** final GObject type; APIs `activate`, `dismiss`, `is_revoked`.
- **Dependencies:** clutter enums/macros, GObject.
- **Integration role:** Consumer-facing control of input grabs.
- **Risks:** Behavior of activate/dismiss cannot be inferred from this file alone; must inspect stage-side implementation.
- **Study notes:** Use with private header/c file to map public calls to internal linked-list revocation model.

### `sources/desktop/mutter/clutter/clutter/clutter-grid-layout.c`
- **Purpose:** Grid layout manager implementation (similar to GtkGrid) with attach/spanning, homogeneous lines, spacing, and size allocation algorithm.
- **Important symbols/config:** `ClutterGridLayout`, `ClutterGridChild` metadata (`left/top/width/height`), `ClutterGridRequest` pipeline (`init`, non-spanning, homogeneous, spanning, sum, allocate, position), `orientation` influences request mode.
- **Dependencies:** Clutter actor/layout APIs, visibility/expand flags, GLib stack alloc helpers, math/string.
- **Integration role:** Provides general-purpose 2D layout manager used by Clutter actors; drives preferred size and final child allocations.
- **Risks:** Coordinate/attachment defaults (`-1`) trigger auto-placement heuristics; overlapping cells are documented undefined; many integer casts/rounding points can affect pixel distribution.
- **Study notes:** The allocation core is `clutter_grid_request_*` sequence; understanding that flow is key for debugging size anomalies.

### `sources/desktop/mutter/clutter/clutter/clutter-grid-layout.h`
- **Purpose:** Public API for configuring/using `ClutterGridLayout`.
- **Important symbols/config:** attach/attach-next-to, row/column insertion, orientation, spacing, homogeneous toggles, child lookup.
- **Dependencies:** `ClutterLayoutManager`, `ClutterActor`, `ClutterGridPosition`.
- **Integration role:** External entrypoint used by UI code to build grid-based actor hierarchies.
- **Risks:** Caller must ensure valid child parenting/geometry params; some behaviors (auto-placement order) depend on orientation and text direction.
- **Study notes:** Good to cross-check docs with `grid_attach_next_to()` and insertion helpers for edge behavior.

### `sources/desktop/mutter/clutter/clutter/clutter-input-device-private.h`
- **Purpose:** Private base struct declaration for `ClutterInputDevice`.
- **Important symbols/config:** `_ClutterInputDevice` only contains `GObject parent_instance` here (real fields in private instance data in `.c`).
- **Dependencies:** public input-device header.
- **Integration role:** Enables internal code needing concrete instance type.
- **Risks:** Minimal by design; actual state lives in private struct in implementation file.
- **Study notes:** Don’t infer capabilities from this header; inspect `clutter-input-device.c` private struct.

### `sources/desktop/mutter/clutter/clutter/clutter-input-device-tool.c`
- **Purpose:** Abstract object representing a physical tablet/stylus tool identity and capabilities.
- **Important symbols/config:** construct-only props `type`, `serial`, `id`, `axes`; getters expose immutable metadata.
- **Dependencies:** GObject private data, Clutter enum/flags types.
- **Integration role:** Used alongside input devices/events to distinguish tool instances (pen vs eraser, etc.).
- **Risks:** No validation beyond type checks; correctness depends on backend supplying stable IDs/flags.
- **Study notes:** It is metadata-only; no behavior/state transitions beyond property storage.

### `sources/desktop/mutter/clutter/clutter/clutter-input-device-tool.h`
- **Purpose:** Public derivable API for input tools.
- **Important symbols/config:** derivable type declaration and getters for serial/type/id/axes.
- **Dependencies:** Clutter types and enum types.
- **Integration role:** Allows backends to subclass while consumers read normalized tool metadata.
- **Risks:** API assumes tool object lifetime is managed externally with events/devices.
- **Study notes:** Match getter semantics to backend-generated tool objects when tracing tablet issues.

### `sources/desktop/mutter/clutter/clutter/clutter-input-device.c`
- **Purpose:** Core `ClutterInputDevice` implementation: stores device metadata/capabilities and exposes pad-specific/query APIs.
- **Important symbols/config:** construct-only properties (`device-type`, `capabilities`, ids, seat, pad counts, node path), `constructed()` default capability derivation from device type, class vfunc delegation (`is_grouped`, pad mode queries, dimensions).
- **Dependencies:** Clutter seat/event/stage/private headers, tool type, GObject.
- **Integration role:** Canonical per-device model for event pipeline, pad feature mapping, and seat association.
- **Risks:** Some APIs assume pad device type and enforce with runtime guards; `is_grouped` directly calls class vfunc (backend must implement safely); capability defaults may mask backend omissions.
- **Study notes:** Start with property model and `constructed()` fallback matrix; then map which methods are backend-overridable vs purely stored metadata.

### `sources/desktop/mutter/clutter/clutter/clutter-input-device.h`
- **Purpose:** Public API and class contract for input devices.
- **Important symbols/config:** class vfuncs (`is_mode_switch_button`, `get_group_n_modes`, `is_grouped`, `get_pad_feature_group`, `get_dimensions`), getters for identity/capabilities/pad properties/seat.
- **Dependencies:** backend/types/seat headers, GObject macros.
- **Integration role:** Shared interface between backend implementations and higher-level input handling code.
- **Risks:** Macro-based old-style type API (`G_TYPE_INSTANCE_GET_CLASS`) and vfunc reliance require careful backend class initialization.
- **Study notes:** Read with `.c` to distinguish data-backed getters from vfunc-dependent behavior.

### `sources/desktop/mutter/clutter/clutter/clutter-input-focus-private.h`
- **Purpose:** Private function declarations for input method focus interactions.
- **Important symbols/config:** focus lifecycle (`focus_in`, `focus_out`), text commit, surrounding text request.
- **Dependencies:** `ClutterInputFocus`, `ClutterInputMethod` types (not shown here).
- **Integration role:** Internal bridge between focused text receivers and IME subsystem.
- **Risks:** Header-only view; no behavior/context here, so call ordering and threading assumptions must be checked in implementation.
- **Study notes:** Track callers in stage/text input code to understand when commit/surrounding are triggered.

