# Research: sources/desktop/gtk/gdk/gdkframeclockidleprivate.h

Source group: `group-010455-10b003a7f009`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/gdkevents.h`
- **Purpose:** Public event API surface for GDK; defines event types, gesture/scroll/crossing enums, event priorities, and typed accessors for `GdkEvent`.
- **Important symbols/config:** `GdkEventType`, `GdkTouchpadGesturePhase`, `GdkScrollUnit`, `GDK_PRIORITY_EVENTS`, `GDK_PRIORITY_REDRAW`, `GDK_EVENT_PROPAGATE/STOP`, button constants, per-event `get_type()` and getter APIs.
- **Dependencies:** `gdktypes.h`, `gdkdevice.h`, `gdkdevicetool.h`, `gdkdrag.h`, GLib type system/macros.
- **Integration role:** Backend-neutral contract consumed by GTK widgets/event controllers and produced by backend event translation code.
- **Risks:** Type-specific getters assume correct event kind; mixed scroll units (`WHEEL` vs `SURFACE`) can cause wrong deltas; ref/unref ownership must be respected.
- **Study notes:** Map each public getter to corresponding concrete struct fields in `gdkeventsprivate.h` to understand true data availability per event kind.

## `sources/desktop/gtk/gdk/gdkeventsprivate.h`
- **Purpose:** Internal event object/class layout plus constructors and event-queue internals.
- **Important symbols/config:** Concrete structs (`_GdkButtonEvent`, `_GdkTouchEvent`, `_GdkScrollEvent`, etc.), `GdkEventClass` vfuncs (`get_state`, `get_position`, `get_axes`...), constructors `gdk_*_event_new(...)`, queue flags `GDK_EVENT_PENDING` / `GDK_EVENT_FLUSHED`.
- **Dependencies:** Internal use of GDK core types, devices/tools, drops, surfaces, and GLib containers (`GArray`, `GList`).
- **Integration role:** Bridges backend input translation to queued/dispatchable `GdkEvent` objects; motion/scroll compression hooks tie into main-loop event delivery.
- **Risks:** Ownership/lifetime of dynamic fields (`axes`, `history`, `compose_sequence`) is subtle; queue-flag logic is tightly coupled to frame/event flushing behavior.
- **Study notes:** Follow `_gdk_event_emit`, queue append/remove, and compression functions in implementation files to trace dispatch order guarantees.

## `sources/desktop/gtk/gdk/gdkframeclock.c`
- **Purpose:** Core abstract frame clock implementation: lifecycle, signals, frame history storage, refresh prediction, FPS metrics.
- **Important symbols/config:** Signals `flush-events`, `before-paint`, `update`, `layout`, `paint`, `after-paint`, `resume-events`; frame-history constants `FRAME_HISTORY_DEFAULT_LENGTH`, refresh defaults (`16667us`, `MAX_HISTORY_AGE`).
- **Dependencies:** `gdkframeclockprivate.h`, `gdkarrayimpl.c`-generated `Timings` array, profiler hooks.
- **Integration role:** Base class used by concrete clocks (notably idle clock) to coordinate event flushing, animation ticks, layout/paint phases, and diagnostics.
- **Risks:** Freeze-inhibitor pairing must stay balanced; timing APIs may legitimately return incomplete/zero data and callers must handle that.
- **Study notes:** `_gdk_frame_clock_begin_frame()` reuse/steal strategy is important for allocations and historical continuity.

## `sources/desktop/gtk/gdk/gdkframeclock.h`
- **Purpose:** Public `GdkFrameClock` API and phase bitmask contract.
- **Important symbols/config:** `GdkFrameClockPhase` bit flags, `request_phase()`, `begin_updating()/end_updating()`, history/timings/FPS accessors.
- **Dependencies:** `gdkframetimings.h`, GObject type macros.
- **Integration role:** Entry point for app/toolkit animation scheduling and frame-timing inspection.
- **Risks:** App code should generally use `update` timing path; handling internal phases directly can conflict with toolkit assumptions.
- **Study notes:** Treat frame-time values as monotonic-time-scale values, not direct wall-clock timestamps.

## `sources/desktop/gtk/gdk/gdkframeclockidle.c`
- **Purpose:** Main-loop-based concrete frame clock implementation (`GdkFrameClockIdle`), including scheduling, smoothing, freeze/thaw, and phase machine.
- **Important symbols/config:** `FRAME_INTERVAL=16667us`, `SmoothDeltaState`, `requested/phase` bitmasks, `updating_count`, `freeze_count`, `min_next_frame_time`, debug gates `NO_VSYNC` and `FRAMES`.
- **Dependencies:** `gdkframeclockidleprivate.h`, `gdkframeclockprivate.h`, profiler/debug/private source helpers, Win32 timer APIs (`timeBeginPeriod/timeEndPeriod`).
- **Integration role:** Default scheduler for frame phases via `g_timeout_add_full()` at `GDK_PRIORITY_EVENTS+1` and `GDK_PRIORITY_REDRAW`; coordinates event flush and paint cycle.
- **Risks:** Complex state transitions are sensitive to request/freeze ordering; layout loop hard-stops after 4 retries (warns); busy-loop/latency behavior depends on timer accuracy and thaw signals.
- **Study notes:** The smooth-time phase-adjustment logic is central to stable animation cadence when transitioning from non-vsync-triggered to vsync-related cycles.

## `sources/desktop/gtk/gdk/gdkframeclockidleprivate.h`
- **Purpose:** Internal type declaration for idle frame clock subclass.
- **Important symbols/config:** `GDK_TYPE_FRAME_CLOCK_IDLE`, private pointer in instance struct, constructor `_gdk_frame_clock_idle_new()`.
- **Dependencies:** `gdkframeclockprivate.h`.
- **Integration role:** Internal glue allowing backend/display code to instantiate the idle scheduler.
- **Risks:** Internal-only header; ABI/layout assumptions must remain synchronized with implementation.
- **Study notes:** Minimal API by design; behavior lives almost entirely in `gdkframeclockidle.c`.

## `sources/desktop/gtk/gdk/gdkframeclockprivate.h`
- **Purpose:** Internal definitions for `GdkFrameClock`, class vfuncs, and private `GdkFrameTimings` layout.
- **Important symbols/config:** `GdkFrameClockClass` vfuncs (`get_frame_time`, `request_phase`, `freeze/thaw`), timing fields (`frame_time`, `presentation_time`, `refresh_interval`, profiler marks), internal emit helpers.
- **Dependencies:** Public frame clock header + profiler internals.
- **Integration role:** Contract between abstract clock core and concrete implementations; shared timing/profiler plumbing.
- **Risks:** Internal struct-field coupling across files is high; changes require coordinated updates.
- **Study notes:** Distinguish public `GdkFrameTimings` accessors from direct internal field writes done during frame lifecycle.

## `sources/desktop/gtk/gdk/gdkframetimings.c`
- **Purpose:** Boxed type implementation and accessors for per-frame timing records.
- **Important symbols/config:** `_gdk_frame_timings_new`, `_gdk_frame_timings_steal`, ref/unref, getters for frame/presentation/predicted/refresh/complete.
- **Dependencies:** `gdkframeclockprivate.h`, GLib boxed type/runtime.
- **Integration role:** Read-only timing object passed from frame clock history to apps/toolkit logic.
- **Risks:** `ref_count` is plain integer (not atomic); intended usage is not free-threaded mutation.
- **Study notes:** `get_complete()` is required to disambiguate “not yet available” vs “never available” zero-valued timing fields.

## `sources/desktop/gtk/gdk/gdkframetimings.h`
- **Purpose:** Public declaration of `GdkFrameTimings` boxed type and accessor API.
- **Important symbols/config:** `gdk_frame_timings_get_*` family and autoptr cleanup.
- **Dependencies:** `gdktypes.h`.
- **Integration role:** Stable ABI surface for timing inspection from app/toolkit code.
- **Risks:** Callers must tolerate partial/incomplete data.
- **Study notes:** Pair with `GdkFrameClock.get_timings()`/`get_current_timings()` for practical usage.

## `sources/desktop/gtk/gdk/gdkgl.c`
- **Purpose:** Helper to draw GL content into Cairo (`gdk_cairo_draw_from_gl`), now deprecated.
- **Important symbols/config:** Supports `GL_RENDERBUFFER`/`GL_TEXTURE`; reads pixels via FBO + `glReadPixels`; honors `buffer_scale`.
- **Dependencies:** `gdkcairo.h`, GL context/surface internals, Epoxy GL, Cairo.
- **Integration role:** Bridge path for legacy GL-to-Cairo composition when direct GPU composition is unavailable or unsuitable.
- **Risks:** Expensive readback/format conversion path; modifies current GL context; function is deprecated due to complexity/output issues.
- **Study notes:** Prefer `GdkGLTexture` + `GdkTexture.download()` path as indicated by deprecation guidance.

## `sources/desktop/gtk/gdk/gdkglcontext.c`
- **Purpose:** Main GL context subsystem: realization, API selection (GL/GLES), current-context tracking, feature probing, frame begin/end, readback/export helpers.
- **Important symbols/config:** `allowed-apis`/`api` properties, thread-local current context (`GPrivate`), EGL context/surface creation, extension-derived `GdkGLFeatures`, env/debug controls (`GDK_GL_DISABLE`, `GDK_DISABLE`, GL debug flags).
- **Dependencies:** Draw-context/display/surface internals, memory-format and color-state systems, dmabuf support, Epoxy GL/EGL.
- **Integration role:** Core rendering backend interface used by GTK/GDK rendering paths, texture handling, swap/damage optimization, and GL capability negotiation.
- **Risks:** Backend/API fallback logic can alter shader/runtime expectations; correctness depends on many platform-specific branches; current-context and surface-attach semantics are easy to misuse.
- **Study notes:** Trace `gdk_gl_context_make_current()` + `gdk_gl_context_check_extensions()` + `begin_frame/end_frame` together to understand real runtime behavior.

## `sources/desktop/gtk/gdk/gdkglcontext.h`
- **Purpose:** Public `GdkGLContext` API for creation lifecycle, version/configuration, current-context control, and sharing checks.
- **Important symbols/config:** error domain `GDK_GL_ERROR`, required-version/debug/forward-compatible setters, allowed API selection, realize/make-current helpers.
- **Dependencies:** `gdktypes.h`.
- **Integration role:** App-facing GL entry point used by widgets/surfaces to configure and use GL contexts.
- **Risks:** Many setters only valid pre-realization; deprecated APIs (`get_shared_context`, `set_use_es`) should be avoided.
- **Study notes:** Prefer `set_allowed_apis()`/`get_api()` over legacy ES toggle path.

## `sources/desktop/gtk/gdk/gdkglcontextprivate.h`
- **Purpose:** Internal GL context class contract, feature/backend enums, and private utility APIs.
- **Important symbols/config:** `GdkGLFeatures`, `GdkGLBackend`, `GdkGLMemoryFlags`, `GDK_GL_MAX_TRACKED_BUFFERS`, class vfuncs (`realize`, `make_current`, `get_damage`, etc.), internal helpers for version/format/download/dmabuf.
- **Dependencies:** draw-context internals, GL version helpers, dmabuf/debug internals.
- **Integration role:** Defines backend-specific subclass responsibilities and shared GL utility surface for internal rendering code.
- **Risks:** Feature enum/count maintenance must stay coherent; internal API breadth increases coupling.
- **Study notes:** Useful map for which GL behaviors are backend-overridable vs fixed in common implementation.

## `sources/desktop/gtk/gdk/gdkglobals.c`
- **Purpose:** Defines global GDK debug flag storage.
- **Important symbols/config:** `guint _gdk_debug_flags = 0;`.
- **Dependencies:** `gdktypes.h`.
- **Integration role:** Central mutable flag read by debug-check macros throughout GDK.
- **Risks:** Global mutable state; thread-safety and initialization ordering rely on broader GDK conventions.
- **Study notes:** Minimal file but high fan-out impact through debug behavior toggles.

## `sources/desktop/gtk/gdk/gdkgltexture.c`
- **Purpose:** `GdkGLTexture` implementation wrapping external GL texture IDs as `GdkTexture`.
- **Important symbols/config:** Fields for source `GdkGLContext`, texture `id`, optional sync object, release fallback (`saved` CPU texture), builder-based creation path.
- **Dependencies:** GL context/display/memory-format/color-state internals, Epoxy GL.
- **Integration role:** Connects externally-rendered GL textures into GDK texture pipeline, including download and diff/update metadata.
- **Risks:** `gdk_gl_texture_run()` uses main-context invoke + spin-wait; can stall if main loop blocked; sharing/current-context assumptions are critical for safe GL access.
- **Study notes:** `gdk_gl_texture_release()` intentionally trades GPU resource ownership for CPU-backed persistence via memory texture snapshot.

## `sources/desktop/gtk/gdk/gdkgltexture.h`
- **Purpose:** Public API for `GdkGLTexture` type and release semantics.
- **Important symbols/config:** `gdk_gl_texture_new()` (deprecated in favor of builder), `gdk_gl_texture_release()`.
- **Dependencies:** `gdkglcontext.h`, `gdktexture.h`.
- **Integration role:** Thin ABI layer exposing GL texture wrapping to users.
- **Risks:** Deprecated constructor path lacks newer builder capabilities/metadata control.
- **Study notes:** Prefer `GdkGLTextureBuilder` for new code; keep `release()` behavior in mind for lifetime/resource management.

