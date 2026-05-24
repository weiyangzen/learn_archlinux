# Research: sources/desktop/mutter/src/wayland/meta-selection-source-wayland-private.h

Source group: `group-011713-d10c23558317`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/wayland/meta-cursor-wayland.c`
- **Purpose:** Implements `MetaCursorWayland` (`ClutterCursor` subclass) that renders a Wayland cursor surface as a compositor cursor texture.
- **Important symbols/config:**
  - `MetaCursorWayland` fields: `surface`, `texture`, hotspot (`hot_x/hot_y`), `invalidated`, `cursor_tracker`.
  - Virtuals: `realize_texture`, `prepare_at`, `get_texture`, `invalidate`, `is_animated`.
  - `HAVE_XWAYLAND` branch uses X11 UI scaling for Xwayland cursor surfaces.
  - `ensure_default_color_state()` caches a default `ClutterColorState` via object qdata.
- **Dependencies/integration role:** Ties Wayland surface state (`viewport`, `buffer_transform`, `applied_state.scale`) to Clutter cursor rendering and monitor scale selection; updates surface monitor/output/preferred-scale metadata in `prepare_at`.
- **Risks:** Scale/viewport math is sensitive; wrong monitor scale or Xwayland scale path causes blurry/wrong-sized cursors/hotspots. Relies on direct surface internals (`applied_state`, `viewport`).
- **Study notes:** Follow call flow from `meta_cursor_wayland_set_texture()` → `clutter_cursor_emit_texture_changed()` → compositor cursor repaint.

## FILE: `sources/desktop/mutter/src/wayland/meta-cursor-wayland.h`
- **Purpose:** Public/private declaration surface for `MetaCursorWayland`.
- **Important symbols:** `G_DECLARE_FINAL_TYPE`, constructor `meta_cursor_wayland_new`, accessors `get_buffer`, `set_texture`.
- **Dependencies/integration role:** Bridges Wayland surface/cursor tracker with Clutter cursor API.
- **Risks:** Parameter names (`sprite_wayland`) are legacy naming but type-safe.
- **Study notes:** Minimal API; behavior lives in `.c`.

## FILE: `sources/desktop/mutter/src/wayland/meta-pointer-confinement-wayland.c`
- **Purpose:** Base implementation of Wayland pointer confinement (`zwp_pointer_constraints_v1`-style confinement semantics).
- **Important symbols/config:**
  - `MetaPointerConfinementWaylandPrivate`: `constraint`, `enabled`.
  - Property: construct-only `"wayland-pointer-constraint"`.
  - Virtual method `create_constraint` (default computes constrained region).
  - Signal hooks: surface `"geometry-changed"`, window `"position-changed"` trigger recomputation.
- **Dependencies/integration role:** Converts Wayland constraint region into backend `MetaPointerConstraint` and installs via `meta_backend_set_client_pointer_constraint()`.
- **Risks:** Lifetime coupling across surface/window/constraint; enable/disable asserts assume strict state transitions. Geometry scaling (`geometry_scale`) must stay consistent.
- **Study notes:** This is the extensible base used by pointer lock subclass.

## FILE: `sources/desktop/mutter/src/wayland/meta-pointer-confinement-wayland.h`
- **Purpose:** Declares derivable confinement class and API.
- **Important symbols:** `MetaPointerConfinementWaylandClass::create_constraint`, enable/disable/new/getters.
- **Dependencies/integration role:** Exposes polymorphic constraint creation for confinement vs lock.
- **Risks:** Subclasses must return valid `MetaPointerConstraint` ownership.
- **Study notes:** Key extension point is `create_constraint`.

## FILE: `sources/desktop/mutter/src/wayland/meta-pointer-lock-wayland.c`
- **Purpose:** Implements pointer lock as a specialization of pointer confinement.
- **Important symbols/config:**
  - Overrides `create_constraint`.
  - `maybe_scale_for_xwayland()` adjusts coords for Xwayland surface scale.
  - Creates zero-size region anchored at current pointer location to lock movement.
- **Dependencies/integration role:** Uses seat pointer state + surface coordinate transforms to pin pointer in compositor space.
- **Risks:** Coordinate conversion errors (relative/absolute/Xwayland scaling) can produce drift or incorrect lock point.
- **Study notes:** Behavior is “confinement with degenerate region”; base class handles lifecycle.

## FILE: `sources/desktop/mutter/src/wayland/meta-pointer-lock-wayland.h`
- **Purpose:** Type declaration and constructor for pointer lock object.
- **Important symbols:** Final type over `MetaPointerConfinementWayland`; `meta_pointer_lock_wayland_new`.
- **Integration role:** Used where pointer constraints protocol requests lock instead of confinement.
- **Risks:** None beyond inherited behavior.
- **Study notes:** Pure declaration.

## FILE: `sources/desktop/mutter/src/wayland/meta-selection-source-wayland-private.h`
- **Purpose:** Private declaration of Wayland-backed `MetaSelectionSource`.
- **Important symbols:** `MetaSelectionSourceWayland` final type; constructor from `MetaWaylandDataSource`.
- **Dependencies/integration role:** Connects compositor selection abstraction with Wayland data-source object.
- **Risks:** Private header ties internal selection and Wayland data-device modules.
- **Study notes:** Implementation details in `.c`.

## FILE: `sources/desktop/mutter/src/wayland/meta-selection-source-wayland.c`
- **Purpose:** Adapts `MetaWaylandDataSource` to generic `MetaSelectionSource` async read/mimetype API.
- **Important symbols/config:**
  - Stores `data_source` and copied mimetype list.
  - `read_async`: creates nonblocking pipe, asks data source to write to fd, returns `GUnixInputStream`.
  - `deactivated`: cancels Wayland data source.
- **Dependencies/integration role:** Clipboard/selection pipeline between Wayland offer source and Mutter’s selection subsystem.
- **Risks:** FD handling correctness is critical; nonblocking/pipe failure paths are handled but error-prone area. No explicit ref on `data_source` here (assumes external lifetime contract).
- **Study notes:** Mimelist is copied at creation from `wl_array`; later source mime changes won’t be tracked.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-activation.c`
- **Purpose:** Implements `xdg_activation_v1` token creation/validation and window activation.
- **Important symbols/config:**
  - `MetaWaylandActivation`: resource/token lists, active token table, pending activation table.
  - `MetaXdgActivationToken`: surface/seat/serial/app_id/token/startup-sequence state.
  - Token interface handlers: set serial/app_id/surface, commit, destroy.
  - Activation flow uses startup notification sequences and timestamp/workspace activation.
- **Dependencies/integration role:** Connects client-initiated activation to compositor policy (`meta_window_activate_full`, demands-attention fallback), and startup-notification lifecycle.
- **Risks:** Security-sensitive: activation eligibility checks depend on serial/focus/grab validation and sequence recency; bugs can enable focus stealing. Pending activation bookkeeping around mapped/unmanaged windows is subtle.
- **Study notes:** Distinguish two paths: in-process token object vs lookup of pre-existing startup sequence by token string.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-activation.h`
- **Purpose:** Lifecycle API for activation subsystem.
- **Important symbols:** `meta_wayland_activation_init/finalize`.
- **Integration role:** Called from compositor startup/shutdown wiring.
- **Risks:** None in header.
- **Study notes:** Protocol-facing logic entirely in `.c`.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-actor-surface.c`
- **Purpose:** Abstract Wayland surface role that owns a `MetaSurfaceActor` and syncs committed state to rendering actor/texture.
- **Important symbols/config:**
  - Private state: `actor`, destroyed handler, frame callback list.
  - Core methods: `reset_actor`, `sync_actor_state`, frame callback queue/emit, role `apply_state`.
  - Handles input/opaque regions, viewport src/dst, transform, color state, Y-inversion/snippets.
  - `HAVE_XWAYLAND` branches skip some region logic for Xwayland roles.
- **Dependencies/integration role:** Central glue between Wayland surface state and compositor scene graph (`MetaShapedTexture`, stage views, outputs).
- **Risks:** High complexity and broad side effects; ordering issues can break frame callbacks, regions, or subsurface sync. Freeze checks may hide stale state if misused.
- **Study notes:** This is foundational for non-cursor surface roles; track how subclasses override `get_geometry_scale`/`sync_actor_state`.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-actor-surface.h`
- **Purpose:** Declares abstract actor-surface role class and utility API.
- **Important symbols:** virtuals `get_geometry_scale`, `sync_actor_state`; frame callback and actor getters.
- **Integration role:** Contract used by role subclasses (toplevels, subsurfaces, etc.).
- **Risks:** Wrong subclass implementations can violate rendering invariants.
- **Study notes:** `META_EXPORT_TEST` on actor getter suggests test visibility needs.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-buffer.c`
- **Purpose:** Core wrapper for `wl_buffer` with realization, upload/attach, damage update, release, and scanout support across multiple buffer backends.
- **Important symbols/config:**
  - Buffer types: SHM, EGL image, EGL stream (optional), DMA-BUF, single-pixel.
  - Compile-time branches: `HAVE_WAYLAND_EGLSTREAM`, `HAVE_NATIVE_BACKEND`.
  - SHM format negotiation via `meta_wayland_init_shm()` and `supported_shm_formats`.
  - Use-count + `wl_buffer.release` emission; explicit sync-point handling for Linux DRM syncobj timeline.
  - Scanout path with tainting (`tainted_scanout_onscreens`) on failure.
- **Dependencies/integration role:** Critical bridge from client buffers to `MetaMultiTexture` and direct scanout pipeline; used by surface commit/render paths.
- **Risks:** Very high: resource lifetime, GPU/CPU sync, per-format plane math, and scanout fallback correctness all affect stability/perf/security. Mismanaged use-count can leak or prematurely release client buffers.
- **Study notes:** Start with state machine: `from_resource` → `realize` → `attach/process_damage` → `inc/dec_use_count`; then study per-backend attach functions.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-buffer.h`
- **Purpose:** Public struct/API for `MetaWaylandBuffer`.
- **Important symbols:** `MetaWaylandBufferType`, exposed struct fields (internal-ish), attach/damage/scanout/shm-init functions.
- **Dependencies/integration role:** Shared by many Wayland/render modules.
- **Risks:** Header exposes many internals; tighter coupling across modules.
- **Study notes:** API consumers must respect use-count contract.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-client-private.h`
- **Purpose:** Private API for compositor-side trusted Wayland client abstraction.
- **Important symbols/config:** `MetaWaylandClientKind` (`PUBLIC/CREATED/SUBPROCESS`), caps bitmask (`X11_INTEROP`), constructors/destructor, fd transfer, window tag accessors.
- **Dependencies/integration role:** Enables internal client creation and capability tagging beyond raw `wl_client`.
- **Risks:** Private header used widely can spread assumptions about client kinds/caps.
- **Study notes:** Complements public `meta/meta-wayland-client.h`.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-client.c`
- **Purpose:** Implements lifecycle and utilities for compositor-tracked Wayland clients (existing, created socketpair, or spawned subprocess).
- **Important symbols/config:**
  - Maintains `wl_client` destroy listener and emits `client-destroyed`.
  - `meta_wayland_client_new_create()` and `new_subprocess()` create socketpairs and server-side `wl_client`.
  - Subprocess path sets `WAYLAND_SOCKET=3` and child setup (`rlimit` restoration).
  - Stores PID, caps, and optional `window_tag`.
- **Dependencies/integration role:** Used by components launching helper/trusted clients and correlating windows to client ownership.
- **Risks:** FD lifecycle and user-data replacement (`set_wayland_client`) are delicate; wrong ownership could leak refs/listeners. `new_create()` returns `FALSE` on error path despite pointer return type (works as `NULL`, but stylistically risky).
- **Study notes:** Ownership checks (`meta_wayland_client_owns_window`) only valid for Wayland windows and subprocess clients.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-color-management.c`
- **Purpose:** Implements `wp_color_manager_v1` protocol: output/surface color objects, image descriptions, ICC/parametric creators, and preferred color feedback.
- **Important symbols/config:**
  - Main object `MetaWaylandColorManager` with maps for outputs/surfaces/resources and reusable image-description IDs.
  - `MetaWaylandImageDescription` state machine (`PENDING/READY/FAILED`).
  - Conversion helpers between Wayland enum values and Clutter color primitives (primaries, transfer functions, luminance scaling).
  - Supports protocol version differences (notably TF naming and `ready` vs `ready2` IDs).
- **Dependencies/integration role:** Connects Wayland clients to Mutter/Clutter color state, monitor color devices, and per-surface pending color-state application.
- **Risks:** High complexity and protocol-version branching; errors here can mis-color content or break clients. Async ICC read path must safely swap pending image description state. Many inert-object checks rely on robust destruction ordering.
- **Study notes:** Track three data flows separately: output query, surface set/unset image description, and creator objects (ICC/params).

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-color-management.h`
- **Purpose:** Init entry point for color-management protocol global.
- **Important symbols:** `meta_wayland_init_color_management`.
- **Integration role:** Called during Wayland compositor protocol registration.
- **Risks:** None in header.
- **Study notes:** All semantics are internal in `.c`.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-color-representation.c`
- **Purpose:** Implements `wp_color_representation_manager_v1` for per-surface alpha/coefficient/chroma metadata and commit-time validity checks.
- **Important symbols/config:**
  - `supported_coeffs[]` maps protocol coefficients/range to `MetaMultiTextureCoefficients`.
  - Per-surface object stored in surface qdata `"-meta-wayland-color-repr"`.
  - `meta_wayland_color_representation_commit_check()` validates chroma-location compatibility (expects 4:2:0 when set) and RGB vs YCbCr coefficient compatibility.
- **Dependencies/integration role:** Writes pending state fields (`premult`, `coeffs`, `chroma_loc`) consumed by rendering pipeline (e.g., shaped texture color representation).
- **Risks:** Validation assumptions about format classes (“simple=RGB, others=YCbCr”) are explicit and could break if format taxonomy changes.
- **Study notes:** Destructor unsets pending representation to defaults when object destroyed, preventing stale state carryover.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-color-representation.h`
- **Purpose:** Declares init and commit-check hooks for color-representation protocol.
- **Important symbols:** `meta_wayland_color_representation_commit_check`, `meta_wayland_init_color_representation`.
- **Integration role:** Commit check likely called during surface commit validation path.
- **Risks:** Header includes shaped-texture private API, indicating tight renderer coupling.
- **Study notes:** Small but policy-critical API.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-commit-timing.c`
- **Purpose:** Implements `wp_commit_timing_manager_v1` / `wp_commit_timer_v1`, allowing clients to attach target commit timestamps.
- **Important symbols/config:**
  - Per-surface timer object in qdata `"-meta-wayland-commit-timer"`.
  - `set_target_time` validates nanoseconds and single timestamp per pending commit.
  - Stores timestamp in pending state as microseconds (`target_time_us`).
- **Dependencies/integration role:** Feeds commit scheduler/throttling logic via surface pending state.
- **Risks:** Timestamp overflow/precision assumptions (sec_hi/sec_lo → usec) must align with downstream scheduling; duplicate-timestamp check enforced.
- **Study notes:** Object uniqueness is enforced per surface via protocol error.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-commit-timing.h`
- **Purpose:** Initialization API for commit timing protocol.
- **Important symbols:** `meta_wayland_commit_timing_init`.
- **Integration role:** Registered as Wayland global at compositor init.
- **Risks:** None in header.
- **Study notes:** Runtime behavior in `.c`.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-cursor-shape.c`
- **Purpose:** Implements `wp_cursor_shape_manager_v1`, allowing clients to set standard cursor shapes for pointer/tablet tool.
- **Important symbols/config:**
  - Static `shape_map[]` from protocol enum to `ClutterCursorType`, with version-gated entries (v2 adds shapes).
  - Device wrapper supports either `MetaWaylandPointer` or `MetaWaylandTabletTool`.
  - Validates serial focus before applying shape.
- **Dependencies/integration role:** Alternative to cursor-surface images; feeds pointer/tool cursor state through existing focus/serial security checks.
- **Risks:** Enum/version mismatch can reject valid shapes or accept invalid ones; weak-pointer handling differs pointer vs tool path (tool lacks weak-pointer guard).
- **Study notes:** Good example of protocol-version compatibility in enum mapping.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-cursor-shape.h`
- **Purpose:** Declares cursor-shape protocol init function.
- **Important symbols:** `meta_wayland_init_cursor_shape`.
- **Integration role:** Global registration hook.
- **Risks:** None in header.
- **Study notes:** Minimal wrapper.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-cursor-surface.c`
- **Purpose:** Wayland cursor surface role implementation, managing cursor texture/hotspot/frame callbacks and renderer hookup.
- **Important symbols/config:**
  - Private state: hotspot, `MetaCursorWayland` sprite, `MetaCursorRenderer`, tracked `MetaWaylandBuffer`, frame-callback list.
  - Applies pending state: buffer use-counting, callback migration, texture refresh on damage/attach, hotspot delta adjustments (`pending->dx/dy`).
  - Renderer integration: listens to `"cursor-painted"` to send frame callbacks and presentation-time events.
- **Dependencies/integration role:** Connects client-provided cursor surface commits to actual displayed cursor and presentation timing subsystem.
- **Risks:** Buffer use-count correctness is critical; callback scheduling tied to stage view updates can starve callbacks if monitor/view selection fails.
- **Study notes:** Compare with `meta-cursor-wayland.c`: this file manages role/commit lifecycle; `MetaCursorWayland` handles Clutter cursor rendering details.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-cursor-surface.h`
- **Purpose:** Declares cursor-surface role class and API.
- **Important symbols:** access to `ClutterCursor`, hotspot getters/setters, renderer setters/getters.
- **Integration role:** Used by pointer/tablet code to bind a cursor surface to a renderer.
- **Risks:** Callers must set renderer appropriately; otherwise no texture update/display path.
- **Study notes:** Derivable type but no extra class virtuals currently.

