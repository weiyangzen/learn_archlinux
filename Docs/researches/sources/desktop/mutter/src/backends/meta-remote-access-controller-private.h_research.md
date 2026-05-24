# Research: sources/desktop/mutter/src/backends/meta-remote-access-controller-private.h

Source group: `group-011627-691278009e0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/backends/meta-orientation-manager.c`
- **Purpose:** `MetaOrientationManager` GObject that tracks accelerometer orientation via `net.hadess.SensorProxy` and exposes orientation/accelerometer state to Mutter.
- **Key symbols/config:** signals `orientation-changed`, `sensor-active`; property `has-accelerometer`; settings schema/key `org.gnome.settings-daemon.peripherals.touchscreen` / `orientation-lock`; conversion helper `meta_orientation_to_transform()`.
- **Dependencies:** GIO/GDBus proxy/cache, `GSettings`, backend monitor transform types.
- **Integration role:** Watches system bus name, claims/releases accelerometer based on inhibition and lock state, updates cached DBus properties, emits orientation events consumed by display/layout logic.
- **Risks/study notes:** async claim/get-property ordering is subtle; inhibition counter has no lower-bound guard (bad caller could underflow behavior); uses idle deferral to avoid inactive-session event timing issues.

### `sources/desktop/mutter/src/backends/meta-output.c`
- **Purpose:** Core abstract output object (`MetaOutput`) plus `MetaOutputInfo` boxed metadata lifecycle and output assignment/state helpers.
- **Key symbols/config:** construct properties `id`, `gpu`, `info`; runtime property `is-privacy-screen-enabled`; CRTC assignment (`meta_output_assign_crtc()`), transforms, EDID parsing, color metadata, VRR state checks.
- **Dependencies:** `MetaCrtc`, `MetaGpu`, monitor manager internals, EDID parser, monitor transform utilities, GLib object/property system.
- **Integration role:** Bridges hardware/output capabilities with monitor configuration, color/HDR state, privacy screen handling, and per-output mode lists.
- **Risks/study notes:** privacy-screen setter only updates local state (hardware application must happen in subclass); match heuristic (`gpu+name+vendor+product+serial`) may collide on unusual displays; floating-point tolerance helpers are critical for HDR metadata churn avoidance.

### `sources/desktop/mutter/src/backends/meta-output.h`
- **Purpose:** Public/private backend contract for output capabilities, metadata structs, enums, and `MetaOutput` virtual methods.
- **Key symbols/config:** `MetaOutputInfo`, `MetaOutputHdrMetadata`, `MetaColorMode`, RGB range/privacy enums, `MetaOutputClass` vfuncs (`get_privacy_screen_state`, `create_backlight`).
- **Dependencies:** backend type graph (`MetaGpu`, `MetaCrtc`, connector types, EDID info), GObject macros.
- **Integration role:** Type/ABI definition used by monitor manager, renderer, screencast, and backend-specific output implementations.
- **Risks/study notes:** large mutable `MetaOutputInfo` struct is shared by refcount, so ownership/mutation discipline matters; bitmask fields (`supported_*`) need consistent interpretation across backends.

### `sources/desktop/mutter/src/backends/meta-pointer-constraint.c`
- **Purpose:** Base data object for pointer constraints and abstract implementation class for backend-specific constrain logic.
- **Key symbols/config:** `MetaPointerConstraint` stores `MtkRegion`, origin, `min_edge_distance`; `MetaPointerConstraintImpl` vfunc dispatch for `constrain()` / `ensure_constrained()`.
- **Dependencies:** GLib object system, Clutter/MTK region types; optional native backend include path.
- **Integration role:** Common constraint model used by Wayland pointer lock/confinement paths; concrete impls enforce movement limits.
- **Risks/study notes:** no null-vfunc safety checks before calling impl vfuncs; returned region pointer is internal (caller must not free/mutate unexpectedly).

### `sources/desktop/mutter/src/backends/meta-pointer-constraint.h`
- **Purpose:** API declarations for pointer constraint objects and derivable implementation interface.
- **Key symbols/config:** constructor/getters for region/min-edge-distance; impl class vfunc signatures.
- **Dependencies:** Clutter region/point types, GObject derivable/final type macros.
- **Integration role:** Header-level contract between protocol handling and backend/native constraint implementations.
- **Risks/study notes:** interface expects subclasses to always provide both vfuncs; no explicit annotations for transfer/ownership on `get_region()`.

### `sources/desktop/mutter/src/backends/meta-remote-access-controller-private.h`
- **Purpose:** Internal API for creating/controller registration and handle lifecycle notifications.
- **Key symbols/config:** `meta_remote_access_controller_add()`, `notify_new_handle()`, `handle_notify_stopped()`, animation-disable setter.
- **Dependencies:** remote-access public types + DBus session manager types.
- **Integration role:** Glue between remote desktop/screencast sessions and global controller/inhibition policy.
- **Risks/study notes:** private-only header suggests call sites must stay in backend subsystem to avoid layering leaks.

### `sources/desktop/mutter/src/backends/meta-remote-access-controller.c`
- **Purpose:** Implements `MetaRemoteAccessController` and base `MetaRemoteAccessHandle` signaling/properties/inhibition behavior.
- **Key symbols/config:** handle signal `stopped`; controller signal `new-handle`; property `is-recording`; controller tracks `session_managers` list and inhibits/uninhibits each.
- **Dependencies:** DBus session manager API; optional remote-desktop/screencast features via compile flags.
- **Integration role:** Central control plane for active remote access handles and global “block remote access” policy.
- **Risks/study notes:** finalize function name/type usage is confusing (`meta_remote_access_handle_finalize` operates on controller object); list append without dedupe can duplicate session manager refs if misused.

### `sources/desktop/mutter/src/backends/meta-remote-desktop-session.c`
- **Purpose:** Full DBus session implementation for remote desktop input injection, clipboard bridging, EIS integration, and keymap control.
- **Key symbols/config:** DBus handlers (`start/stop`, notify input, clipboard ops, `connect-to-eis`, `set-keymap`); permission check against `peer_name`; mapping-id UUID allocation; session handle subclass to stop session externally.
- **Dependencies:** `MetaDbusSessionManager`, `MetaScreenCastSession`, `MetaEis`, Clutter virtual devices, clipboard session, keymap description/owner, Linux input/xkbcommon, DBus skeleton.
- **Integration role:** Runtime per-client session object tying authorization, stream coordinate transforms, virtual input events, and remote access controller handle reporting.
- **Risks/study notes:** large stateful async surface (start/close/keymap async paths) is race-prone; slot/range validation exists but semantic ordering still caller-dependent; `SUPPORTED_KEYMAP_FORMATS` currently only allows XKB v1 despite enum listing v2.

### `sources/desktop/mutter/src/backends/meta-remote-desktop-session.h`
- **Purpose:** Type declarations and key exported helpers for remote desktop session and session handle.
- **Key symbols/config:** object path getter, screen-cast registration, mapping-id acquire/release, `get_eis()`.
- **Dependencies:** remote-desktop and screen-cast headers, DBus skeleton base type.
- **Integration role:** Public-to-backend boundary for creating/associating remote sessions with screen cast and EIS consumers.
- **Risks/study notes:** object path getter returns internal string pointer (not transfer-full semantics in signature docs), so caller lifetime assumptions should be checked.

### `sources/desktop/mutter/src/backends/meta-remote-desktop.c`
- **Purpose:** DBus session manager service object for remote desktop (`org.gnome.Mutter.RemoteDesktop`).
- **Key symbols/config:** service/path/version constants; `handle_create_session`; supported virtual device type detection from `ClutterSeat`.
- **Dependencies:** `MetaDbusSessionManager`, remote desktop session type, backend/cursor renderer headers, generated DBus interface.
- **Integration role:** Entry point service that creates per-client `MetaRemoteDesktopSession` objects and advertises API capabilities/version.
- **Risks/study notes:** create-session error path forwards generic DBus failure text; capability calculation is static-at-constructed-time.

### `sources/desktop/mutter/src/backends/meta-remote-desktop.h`
- **Purpose:** Public declarations for remote desktop manager object and device-type bitmask enum.
- **Key symbols/config:** `MetaRemoteDesktopDeviceTypes` bit flags; constructor and `is_enabled()` query.
- **Dependencies:** DBus session manager/watcher types and generated DBus API.
- **Integration role:** Shared contract for backend components needing remote desktop service state.
- **Risks/study notes:** enum values map directly into DBus capability signaling, so compatibility expectations are strict.

### `sources/desktop/mutter/src/backends/meta-renderdoc.c`
- **Purpose:** Optional RenderDoc capture integration to grab frames from stage views.
- **Key symbols/config:** dynamic API discovery via `dlopen(..., RTLD_NOLOAD)` + `RENDERDOC_GetAPI`; queue table `queued_views`; capture hooks on stage `before-update`/`after-update`.
- **Dependencies:** RenderDoc app API header, Cogl onscreen window handles, native stage type (if native backend).
- **Integration role:** Debug tooling path to queue per-view captures and start/end frame capture around update cycle.
- **Risks/study notes:** requires preloaded `librenderdoc.so`; only native stage capture supported; hash-table keying by raw view pointer assumes view lifetime stability during queued capture window.

### `sources/desktop/mutter/src/backends/meta-renderdoc.h`
- **Purpose:** Minimal API for RenderDoc helper object.
- **Key symbols/config:** constructor with backend and `meta_renderdoc_queue_capture_all()`.
- **Dependencies:** backend private header, GObject.
- **Integration role:** Exposes capture queue trigger to debug/control surfaces.
- **Risks/study notes:** no API to query readiness; callers rely on internal no-op behavior when API unavailable.

### `sources/desktop/mutter/src/backends/meta-renderer-view.c`
- **Purpose:** `MetaRendererView` implementation (subclass of `MetaStageView`) binding a CRTC/backend and optional color device.
- **Key symbols/config:** construct-only properties `backend`, `crtc`, `color-device`; `set_color_states()` computes blending/output color states, with debug logging.
- **Dependencies:** Clutter stage/color state, color device, backend context/debug control.
- **Integration role:** Per-view render configuration node used by renderer and screencast paths for geometry + color pipeline correctness.
- **Risks/study notes:** assumes color device is valid if provided; color-state updates are signal-driven, so missed signal connections would cause stale output transforms.

### `sources/desktop/mutter/src/backends/meta-renderer-view.h`
- **Purpose:** Renderer-view type declaration and CRTC accessor.
- **Key symbols/config:** derivable type over `MetaStageView`; `meta_renderer_view_get_crtc()`.
- **Dependencies:** monitor/stage private headers.
- **Integration role:** Shared interface for renderer/screencast modules to map stage views back to CRTCs.
- **Risks/study notes:** thin API, but uses private headers, signaling backend-internal coupling.

### `sources/desktop/mutter/src/backends/meta-renderer.c`
- **Purpose:** Core renderer base class managing view list lifecycle and abstract Cogl renderer/view creation hooks.
- **Key symbols/config:** vfuncs `create_cogl_renderer`, `create_view`, `rebuild_views`, `resume`, `get_views_for_monitor`; pause/resume inhibits frame clocks; hardware acceleration query through Cogl driver.
- **Dependencies:** backend, monitor manager/logical monitor traversal, Clutter frame clocks/stage views, Cogl context/driver.
- **Integration role:** Central orchestrator that rebuilds render topology from monitor state and exposes lookup utilities used by screencast and capture paths.
- **Risks/study notes:** ownership semantics of views differ in rebuild (`clutter_stage_view_destroy`) vs dispose (`g_object_unref`), so subclass/view lifecycle must remain consistent; view rebuild is unconditional and may be expensive on frequent topology changes.

### `sources/desktop/mutter/src/backends/meta-renderer.h`
- **Purpose:** Base class API for renderer implementations.
- **Key symbols/config:** class vfunc contract, view management APIs, pause/resume and acceleration query methods.
- **Dependencies:** monitor manager, renderer view, Clutter/Cogl.
- **Integration role:** Defines extensibility surface used by native/other backend renderer implementations.
- **Risks/study notes:** vfunc contract assumes subclass implements `create_cogl_renderer`/`create_view`; missing implementations would fail at runtime.

### `sources/desktop/mutter/src/backends/meta-screen-cast-area-stream-src.c`
- **Purpose:** Stream-source implementation for arbitrary rectangular screencast areas, including cursor metadata and frame scheduling.
- **Key symbols/config:** cursor modes (`METADATA/HIDDEN/EMBEDDED`) alter paint flags and HW cursor inhibition; watches on overlapping stage views; idle-based deferred frame recording.
- **Dependencies:** screen-cast stream/session classes, backend cursor tracker/renderer, stage watch API, PipeWire cursor metadata (`spa_meta_cursor`).
- **Integration role:** Produces area-frame content and cursor metadata, with follow-up damage/redraw triggering for continued stream updates.
- **Risks/study notes:** heavy reliance on stage watch reattachment and idle callbacks can race with monitor/view topology changes; `last_cursor_matadata` typo is cosmetic but recurring.

### `sources/desktop/mutter/src/backends/meta-screen-cast-area-stream-src.h`
- **Purpose:** Type declaration and constructor for area stream source.
- **Key symbols/config:** final type over `MetaScreenCastStreamSrc`; `_new(area_stream, error)`.
- **Dependencies:** generic screencast stream source base.
- **Integration role:** Factory API used by `MetaScreenCastAreaStream` when creating capture backend.
- **Risks/study notes:** narrow interface; behavior mostly defined in `.c` via virtual overrides.

### `sources/desktop/mutter/src/backends/meta-screen-cast-area-stream.c`
- **Purpose:** Screencast stream object representing a fixed screen area with scale-aware coordinate transform and EIS viewport implementation.
- **Key symbols/config:** fields `area`, `scale`, `stage`; `calculate_scale()` ensures area overlaps at least one stage view; EIS viewport methods (`get_size`, `transform_coordinate`).
- **Dependencies:** stream base class, EIS viewport interface, area stream src.
- **Integration role:** Owns area geometry/session metadata and creates `MetaScreenCastAreaStreamSrc` for actual recording.
- **Risks/study notes:** creation fails for off-screen area only at init-time; no dynamic rescale logic here, so monitor changes are handled downstream in source/watches.

### `sources/desktop/mutter/src/backends/meta-screen-cast-area-stream.h`
- **Purpose:** Public declarations for area stream object and geometry/scale getters.
- **Key symbols/config:** constructor parameters include `cursor_mode` and stream flags; getters for stage/area/scale.
- **Dependencies:** screen-cast stream/session types.
- **Integration role:** API surface used by DBus/session management when creating area capture streams.
- **Risks/study notes:** getters return internal pointers (`MtkRectangle*`) requiring caller discipline.

### `sources/desktop/mutter/src/backends/meta-screen-cast-monitor-stream-src.c`
- **Purpose:** Stream-source implementation for monitor-based screencast with optimized paint-phase capture paths, cursor metadata, and format/color-state negotiation.
- **Key symbols/config:** fast paths for `PRE_PAINT` scanout copy and `PRE_SWAP_BUFFER` blit; fallback stage paint with optional blending pipeline; cursor metadata and HW cursor inhibition; dynamic format list including HDR formats when BT.2020 PQ is active.
- **Dependencies:** backend renderer/color manager/cursor subsystems, monitor/logical monitor, Clutter/Cogl, stage watch API, PipeWire metadata.
- **Integration role:** High-performance monitor capture engine used by screencast sessions, balancing quality (color transforms/HDR) and efficiency (scanout/blit shortcuts).
- **Risks/study notes:** many conditional fast paths mean correctness depends on color-state equality and backend feature detection; blending resources cached and reused, so size/format changes need careful invalidation; watch reattachment on monitor changes is critical.

### `sources/desktop/mutter/src/backends/meta-screen-cast-monitor-stream-src.h`
- **Purpose:** Type declaration and constructor for monitor stream source.
- **Key symbols/config:** final type over `MetaScreenCastStreamSrc`; constructor from monitor stream.
- **Dependencies:** monitor manager private API + screencast source base.
- **Integration role:** Factory entry used by monitor stream objects to instantiate recording backend.
- **Risks/study notes:** minimal API; most behavior hidden in complex `.c` implementation.

