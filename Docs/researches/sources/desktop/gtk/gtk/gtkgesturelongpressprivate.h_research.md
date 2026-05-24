# Research: sources/desktop/gtk/gtk/gtkgesturelongpressprivate.h

Source group: `group-010530-62bf133212be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkgesture.h`
- **Purpose:** Public base API for `GtkGesture` (event-sequence tracking, state, grouping, coordinate/bounds queries).
- **Key symbols/config:** `gtk_gesture_set_state()`, sequence-state APIs, `gtk_gesture_get_point()/get_bounding_box()`, grouping (`group/ungroup/get_group`), deprecation marker on `gtk_gesture_set_sequence_state()` (4.10).
- **Dependencies:** `GtkEventController`, `GdkEventSequence`, `GtkEventSequenceState`, `GdkEvent`, `GdkDevice`.
- **Integration role:** Foundation layer all gesture subclasses build on.
- **Risks/study notes:** Sequence-state transitions and gesture grouping semantics are core coordination points; deprecated API should be avoided in new code.

### `sources/desktop/gtk/gtk/gtkgestureclick.c`
- **Purpose:** Implements multi-click recognition (`GtkGestureClick`) with timing/distance thresholds and signal emission.
- **Key symbols/config:** Private state tracks `n_presses`, `n_release`, `current_button`, `current_device`, timeout ID; signals `pressed`, `released`, `stopped`, `unpaired-release`; uses settings `gtk-double-click-time`, `gtk-double-click-distance`, and drag threshold.
- **Dependencies:** `GtkGestureSingle`/`GtkGesture`, `GtkSettings`, GDK event types/devices, GLib timeouts/signals.
- **Integration role:** High-level click recognizer for mouse/touch, including edge-case release handling under implicit grabs.
- **Risks/study notes:** Timeout lifecycle and reset conditions (device/button changes, movement thresholds) are easy regression points; unpaired release behavior is subtle but important for correctness.

### `sources/desktop/gtk/gtk/gtkgestureclick.h`
- **Purpose:** Public type/API declaration for `GtkGestureClick`.
- **Key symbols/config:** `gtk_gesture_click_new()`, type macros/autoptr cleanup.
- **Dependencies:** `GtkGestureSingle`, `GtkWidget`.
- **Integration role:** Consumer-facing entrypoint for click gesture use.
- **Risks/study notes:** API is intentionally minimal; behavior is signal-driven from `.c`.

### `sources/desktop/gtk/gtk/gtkgestureclickprivate.h`
- **Purpose:** Internal class/instance layout for `GtkGestureClick`.
- **Key symbols/config:** Vfunc/signal slots `pressed`, `released`, `stopped`; padding for ABI.
- **Dependencies:** `gtkgesturesingleprivate.h`.
- **Integration role:** Internal ABI scaffold for subclass/runtime signal offsets.
- **Risks/study notes:** Private layout changes must preserve internal ABI expectations.

### `sources/desktop/gtk/gtk/gtkgesturedrag.c`
- **Purpose:** Implements drag gesture recognition and offset tracking.
- **Key symbols/config:** Stores start/last coordinates; emits `drag-begin`, `drag-update`, `drag-end`; filters touchpad swipe by matching `n-points`.
- **Dependencies:** `GtkGestureSingle`, GDK touchpad events, gesture point APIs.
- **Integration role:** Base drag primitive reused by pan and user drag interactions.
- **Risks/study notes:** Correct sequence selection and touchpad filtering directly affect false positives/negatives.

### `sources/desktop/gtk/gtk/gtkgesturedrag.h`
- **Purpose:** Public API for drag gestures.
- **Key symbols/config:** `gtk_gesture_drag_new()`, `gtk_gesture_drag_get_start_point()`, `gtk_gesture_drag_get_offset()`.
- **Dependencies:** `GtkGestureSingle`.
- **Integration role:** Stable API for drag consumers.
- **Risks/study notes:** Getters only valid while active/handled sequence exists.

### `sources/desktop/gtk/gtk/gtkgesturedragprivate.h`
- **Purpose:** Internal type/class definitions for drag gesture.
- **Key symbols/config:** Class callbacks `drag_begin/update/end`.
- **Dependencies:** `gtkgesturesingleprivate.h`.
- **Integration role:** Internal signal/vfunc binding scaffold.
- **Risks/study notes:** Maintain padding and callback signatures for internal consistency.

### `sources/desktop/gtk/gtk/gtkgesturelongpress.c`
- **Purpose:** Implements “press and hold” detection with cancel/trigger behavior.
- **Key symbols/config:** Property `delay-factor` (`0.5..2.0`), timeout based on `gtk-long-press-time`, movement cancel via `gtk_drag_check_threshold_double`, signals `pressed` and `cancelled`.
- **Dependencies:** `GtkGestureSingle`, `GtkSettings`, drag-threshold helper, GLib timeout.
- **Integration role:** Long-press recognizer for context actions and touch UX.
- **Risks/study notes:** Timeout cancellation/reset paths and denied-sequence handling are critical; factor range is enforced by guards.

### `sources/desktop/gtk/gtk/gtkgesturelongpress.h`
- **Purpose:** Public API for long-press gesture.
- **Key symbols/config:** constructor, delay-factor get/set.
- **Dependencies:** `GtkGestureSingle`.
- **Integration role:** Public control of long-press timing behavior.
- **Risks/study notes:** Caller must set factor before interaction to avoid mid-gesture ambiguity.

### `sources/desktop/gtk/gtk/gtkgesturelongpressprivate.h`
- **Purpose:** Internal struct/class definitions for long-press.
- **Key symbols/config:** class handlers `pressed`, `cancelled`.
- **Dependencies:** `gtkgesturesingleprivate.h`.
- **Integration role:** Internal class contract.
- **Risks/study notes:** Private ABI/padding discipline.

### `sources/desktop/gtk/gtk/gtkgesturepan.c`
- **Purpose:** Axis-locked pan recognizer built on drag.
- **Key symbols/config:** Property `orientation`; detects direction using dominant-axis heuristic (`FACTOR 2`); emits `pan(direction, offset)`; denies mismatched sequences.
- **Dependencies:** `GtkGestureDrag`, `GtkOrientation`, `GtkPanDirection`.
- **Integration role:** Higher-level constrained drag primitive for scroll-like interactions.
- **Risks/study notes:** Direction guess threshold affects UX sensitivity; early denial can conflict with sibling gestures if misconfigured.

### `sources/desktop/gtk/gtk/gtkgesturepan.h`
- **Purpose:** Public pan API.
- **Key symbols/config:** constructor with orientation, orientation get/set.
- **Dependencies:** `GtkGestureDrag`.
- **Integration role:** Consumer interface for axis-specific panning.
- **Risks/study notes:** Orientation validation guards only horizontal/vertical.

### `sources/desktop/gtk/gtk/gtkgesturepanprivate.h`
- **Purpose:** Internal pan struct/class.
- **Key symbols/config:** class callback `pan`.
- **Dependencies:** `gtkgesturedragprivate.h`.
- **Integration role:** Internal vfunc/signal layout.
- **Risks/study notes:** Keep internal ABI shape stable.

### `sources/desktop/gtk/gtk/gtkgestureprivate.h`
- **Purpose:** Internal base-class layout and private helper APIs for gesture engine.
- **Key symbols/config:** vfuncs `check/begin/update/end/cancel/sequence_state_changed`; helpers like `_gtk_gesture_check`, `_gtk_gesture_cancel_sequence`, last-update-time, pointer-emulating sequence.
- **Dependencies:** `gtkeventcontrollerprivate.h`, `gtkgesture.h`.
- **Integration role:** Core internal dispatch/state machine contract for all gesture subclasses.
- **Risks/study notes:** Central correctness surface; helper semantics must stay consistent with public gesture state APIs.

### `sources/desktop/gtk/gtk/gtkgesturerotate.c`
- **Purpose:** Implements two-point rotation gesture (touch + touchpad pinch angle delta path).
- **Key symbols/config:** Constructor forces `n-points=2`; tracks `initial_angle` and `accum_touchpad_angle`; emits `angle-changed(angle, delta)`.
- **Dependencies:** `GtkGesture`, math (`atan2`, `fmod`), GDK touchpad pinch events/phases.
- **Integration role:** Rotation recognizer for transform UIs.
- **Risks/study notes:** Angle normalization and touchpad phase handling are precision-sensitive; cancellation phase is explicitly ignored.

### `sources/desktop/gtk/gtk/gtkgesturerotate.h`
- **Purpose:** Public rotate API.
- **Key symbols/config:** constructor and `gtk_gesture_rotate_get_angle_delta()`.
- **Dependencies:** `GtkGesture`.
- **Integration role:** Consumer access to rotation delta.
- **Risks/study notes:** Returns `0` when inactive; caller should gate by gesture activity if needed.

### `sources/desktop/gtk/gtk/gtkgesturerotateprivate.h`
- **Purpose:** Internal struct/class definition for rotate.
- **Key symbols/config:** callback `angle_changed`.
- **Dependencies:** `gtkgestureprivate.h`.
- **Integration role:** Internal type ABI.
- **Risks/study notes:** Padding reserved for future internal evolution.

### `sources/desktop/gtk/gtk/gtkgesturesingle.c`
- **Purpose:** Base class for single-sequence/button gestures; arbitrates mouse/touch sequence ownership.
- **Key symbols/config:** Properties `touch-only`, `exclusive`, `button`; runtime state `current_sequence/current_button`; complex `handle_event()` filtering for touch, mouse, motion, hold/swipe/grab-broken paths.
- **Dependencies:** `GtkGesture`, GDK event/device/input-source APIs, modifier masks.
- **Integration role:** Shared policy layer for click/drag/swipe/long-press/stylus classes.
- **Risks/study notes:** Event-routing logic is dense; edge cases around motion/button masks and exclusive touch emulation are high-regression areas.

### `sources/desktop/gtk/gtk/gtkgesturesingle.h`
- **Purpose:** Public API for single-gesture behavior toggles and current interaction info.
- **Key symbols/config:** get/set touch-only, exclusive, button; getters for current button/sequence.
- **Dependencies:** `GtkGesture`.
- **Integration role:** Config surface used by many gesture subclasses and applications.
- **Risks/study notes:** `current_sequence` meaningful only when active.

### `sources/desktop/gtk/gtk/gtkgesturesingleprivate.h`
- **Purpose:** Internal single-gesture type/class layout.
- **Key symbols/config:** no extra vfuncs, only inheritance/padding.
- **Dependencies:** `gtkgestureprivate.h`.
- **Integration role:** Internal inheritance anchor.
- **Risks/study notes:** Minimal but ABI-sensitive.

### `sources/desktop/gtk/gtk/gtkgesturestylus.c`
- **Purpose:** Stylus-oriented gesture relay with stylus-specific data access helpers.
- **Key symbols/config:** Property `stylus-only` (since 4.10, default true); signals `proximity/down/motion/up`; helper APIs for axes, axis arrays, backlog history, and current `GdkDeviceTool`.
- **Dependencies:** `GtkGestureSingle`, GDK event/tool/axis/history APIs, `GtkNative` coordinate transforms.
- **Integration role:** Tablet/stylus integration point with richer motion telemetry.
- **Risks/study notes:** Many getters require being called during signal handling with current event present; backlog ownership/lifetime (`g_array_free` result) must be handled carefully by callers.

### `sources/desktop/gtk/gtk/gtkgesturestylus.h`
- **Purpose:** Public stylus gesture API declarations.
- **Key symbols/config:** constructor; stylus-only get/set (4.10+); axis/axes/backlog/device-tool methods.
- **Dependencies:** `GtkGesture`, GDK axis/timecoord types.
- **Integration role:** Public stylus data retrieval interface.
- **Risks/study notes:** Versioned availability matters for downstream compatibility.

### `sources/desktop/gtk/gtk/gtkgesturestylusprivate.h`
- **Purpose:** Internal stylus type/class definitions.
- **Key symbols/config:** class callbacks for `proximity/down/motion/up`.
- **Dependencies:** `gtkgesturesingleprivate.h`.
- **Integration role:** Internal signal slot layout.
- **Risks/study notes:** Internal ABI padding required.

### `sources/desktop/gtk/gtk/gtkgestureswipe.c`
- **Purpose:** Swipe recognizer computing end-velocity from recent motion history.
- **Key symbols/config:** `CAPTURE_THRESHOLD_MS=150`; per-event backlog array (`evtime,x,y`), `swipe` signal, `gtk_gesture_swipe_get_velocity()`.
- **Dependencies:** `GtkGestureSingle`, private gesture time helper, GArray, touchpad filter by `n-points`.
- **Integration role:** Kinetic gesture primitive (direction/speed at release).
- **Risks/study notes:** Velocity quality depends on timestamp fidelity and backlog pruning; denied sequence and active-state checks prevent premature emission.

### `sources/desktop/gtk/gtk/gtkgestureswipe.h`
- **Purpose:** Public swipe API.
- **Key symbols/config:** constructor and velocity getter.
- **Dependencies:** `GtkGestureSingle`.
- **Integration role:** App-facing access to swipe velocity.
- **Risks/study notes:** Getter only meaningful when recognized.

### `sources/desktop/gtk/gtk/gtkgestureswipeprivate.h`
- **Purpose:** Internal swipe type/class definitions.
- **Key symbols/config:** callback `swipe(velocity_x, velocity_y)`.
- **Dependencies:** `gtkgesturesingleprivate.h`.
- **Integration role:** Internal ABI scaffolding.
- **Risks/study notes:** Keep layout stable.

### `sources/desktop/gtk/gtk/gtkgesturezoom.c`
- **Purpose:** Two-point pinch/zoom recognizer with scale factor output.
- **Key symbols/config:** Constructor sets `n-points=2`; tracks `initial_distance`; emits `scale-changed(scale)`; supports touchpad pinch scale and touch-point distance.
- **Dependencies:** `GtkGesture`, math (`sqrt`), GDK touchpad pinch phases.
- **Integration role:** Core zoom primitive for gesture-driven scaling UIs.
- **Risks/study notes:** Division by zero guarded; cancellation phases ignored; mixed touch vs touchpad paths require consistent expectations.

### `sources/desktop/gtk/gtk/gtkgesturezoom.h`
- **Purpose:** Public zoom API.
- **Key symbols/config:** constructor and `gtk_gesture_zoom_get_scale_delta()`.
- **Dependencies:** `GtkGesture`.
- **Integration role:** Public accessor for current zoom scale factor.
- **Risks/study notes:** Returns `1.0` when inactive.

### `sources/desktop/gtk/gtk/gtkgesturezoomprivate.h`
- **Purpose:** Internal zoom type/class definitions.
- **Key symbols/config:** callback `scale_changed`.
- **Dependencies:** `gtkgestureprivate.h`.
- **Integration role:** Internal class contract.
- **Risks/study notes:** ABI padding conventions apply.

### `sources/desktop/gtk/gtk/gtkgizmo.c`
- **Purpose:** Lightweight internal widget helper (`GtkGizmo`) delegating widget vfunc behavior to function pointers.
- **Key symbols/config:** Delegated hooks for measure/allocate/snapshot/contains/focus/grab-focus; constructors with CSS name and accessible role; finalize unparents children.
- **Dependencies:** `GtkWidget`, private widget child traversal helpers.
- **Integration role:** Internal composition utility for custom widget pieces without full subclass boilerplate each time.
- **Risks/study notes:** Caller-provided callbacks define behavior; missing callbacks fallback variably (some to parent vfunc, some return `FALSE`).

### `sources/desktop/gtk/gtk/gtkgizmoprivate.h`
- **Purpose:** Internal declaration of `GtkGizmo` and callback typedefs.
- **Key symbols/config:** struct stores callback pointers; constructors include role-aware variant.
- **Dependencies:** `gtkwidget.h`, `gtkenums.h`.
- **Integration role:** Private API contract used within GTK internals.
- **Risks/study notes:** Not public/stable; incorrect callback implementations can violate widget invariants.

### `sources/desktop/gtk/gtk/gtkglarea.c`
- **Purpose:** Full `GtkGLArea` implementation: GL context lifecycle, framebuffer/texture management, rendering signal integration, and snapshot compositing.
- **Key symbols/config:** Properties (`auto-render`, `has-depth-buffer`, `has-stencil-buffer`, deprecated `use-es`, `allowed-apis`, `api`, `context`); signals (`render`, `resize`, `create-context`); manages FBO, renderbuffers, GL textures, optional dmabuf export path, resize/render flags.
- **Dependencies:** `GtkWidget` lifecycle, GDK GL context/texture/dmabuf internals, `epoxy/gl.h`, snapshot/CSS/layout internals, GLib signal/property system.
- **Integration role:** Primary GTK OpenGL widget bridge between user rendering code and GTK scene graph.
- **Risks/study notes:** Resource lifetime is complex (context, sync objects, textures, dmabuf fds); realization constraints on API/version setters; fallback/error rendering path is important for robustness.

### `sources/desktop/gtk/gtk/gtkglarea.h`
- **Purpose:** Public API for `GtkGLArea`.
- **Key symbols/config:** lifecycle/render helpers (`make_current`, `attach_buffers`, `queue_render`), context/error accessors, version/API configuration, depth/stencil/auto-render settings; deprecations for `use-es` in favor of `allowed-apis`.
- **Dependencies:** `GtkWidget`, `GdkGLContext`, `GdkGLAPI`.
- **Integration role:** App-facing contract for GL rendering in GTK.
- **Risks/study notes:** Many configuration APIs must be called pre-realize; deprecation migration needed for modern usage.

### `sources/desktop/gtk/gtk/gtkgraphicsoffload.c`
- **Purpose:** Implements `GtkGraphicsOffload`, a wrapper that can push child rendering to compositor subsurface for efficient video-like content paths.
- **Key symbols/config:** Properties `child`, `enabled` (`ENABLED`/`DISABLED`), `black-background`; subsurface created/cleared on realize/unrealize or enabled changes; snapshot uses `gtk_snapshot_push_subsurface`.
- **Dependencies:** `GtkWidget`, `GtkBinLayout`, GDK subsurface/surface internals, snapshot internals.
- **Integration role:** Performance/power optimization widget for dmabuf-heavy dynamic content.
- **Risks/study notes:** Offload availability is platform/situation dependent; behavior still falls back to normal rendering; black background option targets compositor-efficient letterboxing.

### `sources/desktop/gtk/gtk/gtkgraphicsoffload.h`
- **Purpose:** Public API/type declaration for graphics offload widget.
- **Key symbols/config:** final type declaration, child setters/getters, enabled enum/property, black-background APIs (4.16+).
- **Dependencies:** `GtkWidget`.
- **Integration role:** Public switch to request compositor offload optimizations.
- **Risks/study notes:** `enabled` is a request, not a guarantee of offload success.

### `sources/desktop/gtk/gtk/gtkgrid.c`
- **Purpose:** `GtkGrid` container implementation on top of `GtkGridLayout`, with attach/remove/reflow APIs and buildable integration.
- **Key symbols/config:** Properties for spacing/homogeneity/baseline/orientation; attach helpers (`attach`, `attach_next_to`, `find_attach_position`), row/column insert/remove logic, buildable `add_child`, request-mode/expand computation.
- **Dependencies:** `GtkWidget`, `GtkGridLayout`/`GtkGridLayoutChild`, `GtkBuildable`, `GtkOrientable`, internal widget/layout helpers.
- **Integration role:** Core layout container for row/column-based UI composition.
- **Risks/study notes:** Overlapping-child behavior explicitly undefined; row/column mutation methods can remove children when span collapses to zero; orientation affects buildable auto-placement semantics.

### `sources/desktop/gtk/gtk/gtkgrid.h`
- **Purpose:** Public `GtkGrid` API declarations.
- **Key symbols/config:** construction, attach/remove, insert/remove row/column, spacing/homogeneous controls, baseline APIs, child query.
- **Dependencies:** `GtkWidget`, baseline/position enums.
- **Integration role:** Stable container API widely used by GTK apps/UI builders.
- **Risks/study notes:** Public API assumes caller maintains valid parentage and positive spans; `gtk_grid_get_child_at()` returns first covering child when spans overlap (but overlap semantics overall are undefined).

