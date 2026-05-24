# Research: sources/desktop/mutter/src/backends/meta-cursor-tracker-private.h

Source group: `group-011622-df48dba611e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/backends/meta-color-device.h`
- **Purpose:** Public/private API for per-monitor color device objects (`MetaColorDevice`) that bridge monitor state, ICC profile handling, calibration, and LUT programming.
- **Important symbols/config:** constructors/update (`meta_color_device_new`, `meta_color_device_update_monitor`, `meta_color_device_update`), readiness/profile getters, async profile generation (`generate_profile` + `finish`), calibration controls (`start/stop`, LUT size/set), reference luminance factor accessors.
- **Dependencies:** `GObject/GIO` async patterns, backend monitor types, `MetaColorProfile`, `MetaGammaLut`, `ClutterColorState`.
- **Integration role:** Central per-output unit used by `MetaColorManager` and `MetaColorStore` for color pipeline updates and generated EDID profiles.
- **Risks/study notes:** Async lifecycle and cancellation ordering are critical; calibration/LUT size must match backend CRTC capabilities; test hook (`meta_set_color_efivar_test_path`) suggests firmware/efivar integration paths worth tracing in implementation file.

### `sources/desktop/mutter/src/backends/meta-color-manager-private.h`
- **Purpose:** Internal `MetaColorManager` class surface and private helpers.
- **Important symbols/config:** monitor-change entrypoint, colord client/color store getters, readiness/device count queries, lcms context getter, current temperature getter.
- **Dependencies:** `colord`, `lcms2`, backend type graph.
- **Integration role:** Shared internal contract used by color profile/store/device code for manager-owned resources.
- **Risks/study notes:** Returned raw handles (`CdClient*`, `cmsContext`) imply ownership/lifetime coupling to manager instance.

### `sources/desktop/mutter/src/backends/meta-color-manager.c`
- **Purpose:** Implements backend-wide color orchestration: monitor-to-device mapping, colord connectivity, night-light temperature propagation, color D-Bus API/session management.
- **Important symbols/config:** `MetaColorManagerPrivate`; signals (`device-calibration-changed`, `device-color-state-changed`, `ready`); monitor ID synthesis (`v/p/s/c` tuple); `update_devices`; D-Bus proxy callbacks; `DEFAULT_TEMPERATURE=6500`; calibrate monitor handler.
- **Dependencies:** `MetaMonitorManager`, `MetaColorDevice`, `MetaColorStore`, colord client (`CdClient`), gsd-color and gsd-power D-Bus proxies, lcms context, `MetaDbusSessionManager`.
- **Integration role:** Hub between monitor topology changes, profile store/device updates, and external clients invoking calibration sessions.
- **Risks/study notes:** Monitor ID stability affects device reuse semantics; readiness can be partial (manager constructed before colord/gsd ready); temperature validation clamps 1000–10000K; disposal must cancel async ops before clearing proxies/resources.

### `sources/desktop/mutter/src/backends/meta-color-manager.h`
- **Purpose:** External API for `MetaColorManager`.
- **Important symbols/config:** backend getter, per-monitor color-device lookup, brightness setter via gsd-power, default temperature getter.
- **Dependencies:** backend/monitor/color-device types, `GObject`.
- **Integration role:** Consumer-facing entrypoints used by other backend subsystems.
- **Risks/study notes:** API surface is intentionally small; many operational details remain private/internal.

### `sources/desktop/mutter/src/backends/meta-color-profile.c`
- **Purpose:** Implements ICC profile wrapper object with colord registration/lookup and calibration-derived LUT generation.
- **Important symbols/config:** owns `CdIcc`, raw bytes, optional `CdProfile`, calibration struct; async ready signal; temporary colord profile creation (`icc-<checksum>` id); VCCT/blackbody LUT generators; `meta_color_calibration_new/free`.
- **Dependencies:** `colord`, `lcms2` tone curves/tags, manager’s colord client, GLib async and main loop utilities.
- **Integration role:** Shared profile representation consumed by color store/devices; encapsulates colord object lifecycle and LUT derivation for Night Light + VCGT.
- **Risks/study notes:** Finalizer may synchronously query colord (`find_profile_sync`) for owned-but-not-ready profiles; LUT generation assumes nonzero sizes and valid calibration arrays; color temperature fallback to white on blackbody failures.

### `sources/desktop/mutter/src/backends/meta-color-profile.h`
- **Purpose:** Declares `MetaColorProfile` and `MetaColorCalibration` APIs.
- **Important symbols/config:** constructors from ICC bytes or existing `CdProfile`, byte equality/data access, readiness/id/path accessors, brightness-profile metadata, gamma LUT generation, calibration extraction.
- **Dependencies:** `colord`, `lcms2`, backend type defs.
- **Integration role:** Contract between store/device/manager for profile data and calibration artifacts.
- **Risks/study notes:** Calibration struct embeds owned tone-curve pointers; callers must respect `meta_color_calibration_free`.

### `sources/desktop/mutter/src/backends/meta-color-store.c`
- **Purpose:** Tracks local ICC files and cached device/colord-backed profiles; provides async profile ensure flows.
- **Important symbols/config:** hash tables (`profiles`, `device_profiles`, pending sets); `$XDG_DATA_HOME/icc` directory monitor/enumeration; ignore `edid-*` local files; async device profile generation + completion caching; colord profile content loading path.
- **Dependencies:** `GFile` monitoring/loading, `colord` ICC parsing, `MetaColorDevice` profile generation API, `MetaColorProfile`.
- **Integration role:** Profile repository layer under `MetaColorManager`; resolves both generated EDID and externally assigned colord profiles into unified `MetaColorProfile`.
- **Risks/study notes:** Pending-set bookkeeping prevents duplicate generation but returns immediate error for concurrent callers; content-type checks can reject unconventional ICC files; symlink handling trusts target path existence.

### `sources/desktop/mutter/src/backends/meta-color-store.h`
- **Purpose:** API for profile store creation, ensuring profiles, cache lookup, and pending-state query.
- **Important symbols/config:** async `ensure_device_profile`/`ensure_colord_profile` with corresponding `finish` methods; direct get by profile ID.
- **Dependencies:** `GIO` async API, colord `CdProfile`, backend color types.
- **Integration role:** Access point for higher layers needing ready-to-use `MetaColorProfile`.
- **Risks/study notes:** Caller must follow GLib async contract and handle transient “generation already in progress” failures.

### `sources/desktop/mutter/src/backends/meta-connector.c`
- **Purpose:** Maps `MetaConnectorType` enum values to human-readable short names.
- **Important symbols/config:** `meta_connector_type_get_name` switch covering DRM-style and Mutter-specific connector types.
- **Dependencies:** enum definition in companion header.
- **Integration role:** Utility for logging/UI/debug and identifier formatting.
- **Risks/study notes:** Unknown values return `NULL` after `g_warn_if_reached`; consumers should null-check.

### `sources/desktop/mutter/src/backends/meta-connector.h`
- **Purpose:** Defines connector type enum aligned with DRM values (first block) plus Mutter extension (`META=1000`).
- **Important symbols/config:** numeric mapping and name getter declaration.
- **Dependencies:** minimal (`util-private.h` export macro).
- **Integration role:** Shared connector taxonomy across backend display code.
- **Risks/study notes:** Numeric compatibility note is important for KMS interop assumptions.

### `sources/desktop/mutter/src/backends/meta-crtc-mode.c`
- **Purpose:** Implements display mode object (`MetaCrtcMode`) and refcounted info payload (`MetaCrtcModeInfo` boxed type).
- **Important symbols/config:** construct-only properties (`id`, `name`, `info`), boxed ref/unref helpers, getters.
- **Dependencies:** `GObject`, custom boxed type registration.
- **Integration role:** Immutable-ish mode descriptors attached to CRTCs/outputs/config paths.
- **Risks/study notes:** `MetaCrtcModeInfo` lifetime is manual via `grefcount`; wrong ref handling can leak or UAF.

### `sources/desktop/mutter/src/backends/meta-crtc-mode.h`
- **Purpose:** Declares mode flags/refresh policy and `MetaCrtcModeInfo` schema.
- **Important symbols/config:** KMS/RandR-compatible `MetaCrtcModeFlag` bitmask; refresh rate mode fixed/variable; timing fields (`vblank_duration_us`, `pixel_clock_khz`), optional preferred scale.
- **Dependencies:** `glib-object`, stdint.
- **Integration role:** Shared data model for mode negotiation/configuration.
- **Risks/study notes:** Flags mask (`0x3fff`) implies accepted bit range; variable refresh mode needs backend support in downstream logic.

### `sources/desktop/mutter/src/backends/meta-crtc.c`
- **Purpose:** Base abstract CRTC class with config management and gamma/CTM utility functions.
- **Important symbols/config:** construct-only properties (`id`, `backend`, `gpu`, `all-transforms`); virtuals for gamma LUT operations and config hooks; helper API for LUT allocation/copy/identity/equality; CTM allocation/copy/equality; lease query hook.
- **Dependencies:** backend/GPU/output abstractions, monitor transform enums, memory utilities.
- **Integration role:** Core abstraction between high-level display config and backend-specific KMS/native implementations.
- **Risks/study notes:** `meta_gamma_lut_is_identity` divides by `(size-1)` and assumes meaningful LUT sizes; `meta_crtc_set_config` owns `MetaCrtcConfig*` via raw `g_free`, so external ownership must transfer cleanly.

### `sources/desktop/mutter/src/backends/meta-crtc.h`
- **Purpose:** Public interface for `MetaCrtc`, `MetaCrtcConfig`, gamma LUT and CTM helpers.
- **Important symbols/config:** virtual class contract, output assignment APIs, config setters/getters, gamma/CTM constructors and equality helpers.
- **Dependencies:** backend types, mode types, geometry/transform types (`graphene`, `mtk`).
- **Integration role:** Common API used by monitor manager and backend drivers.
- **Risks/study notes:** Non-exported helper behavior (e.g., LUT resize semantics) should be validated when used for hardware LUT programming.

### `sources/desktop/mutter/src/backends/meta-cursor-renderer.c`
- **Purpose:** Renders and updates cursor presentation, including software overlay path and cursor-painted signaling per stage view/frame.
- **Important symbols/config:** `MetaCursorRenderer` private state (position, sprite, displayed/overlay cursor, overlay object); `MetaHwCursorInhibitor` interface; geometry/scale calculations; `after-paint` emission path; class virtual `update_cursor`.
- **Dependencies:** backend stage/monitor manager, Clutter/Cogl, monitor transform utilities.
- **Integration role:** Bridge between cursor tracker/sprite state and actual per-frame cursor rendering path (HW cursor vs overlay).
- **Risks/study notes:** Correct per-view snapping (`floorf` with view scale) is crucial for crisp cursor; overlay visibility tied to virtual update result; frequent updates on motion can be performance-sensitive.

### `sources/desktop/mutter/src/backends/meta-cursor-renderer.h`
- **Purpose:** Declares cursor renderer and hardware-cursor inhibitor interfaces.
- **Important symbols/config:** setter/getters for cursor and sprite, position/force updates, overlay updates, rect calculation, painted signal emitter.
- **Dependencies:** backend types and Clutter cursor/sprite/view types.
- **Integration role:** API consumed by backend cursor paths and higher-level pointer components.
- **Risks/study notes:** Implementers overriding virtuals must preserve base expectations around overlay synchronization.

### `sources/desktop/mutter/src/backends/meta-cursor-tracker-private.h`
- **Purpose:** Private class contract for cursor tracker internals.
- **Important symbols/config:** virtual `get_sprite` (returns `ClutterCursor*`), mutators for current cursor and invalidation, backend getter, destroy helper.
- **Dependencies:** cursor renderer/tracker types.
- **Integration role:** Internal seam for specialized tracker implementations.
- **Risks/study notes:** `destroy` unrefs object directly; callers must not use tracker afterwards.

### `sources/desktop/mutter/src/backends/meta-cursor-tracker.c`
- **Purpose:** Tracks active cursor object, pointer visibility inhibition state, cursor preference changes, and pointer queries.
- **Important symbols/config:** signals (`cursor-changed`, `position-invalidated`, `visibility-changed`, `cursor-prefs-changed`); listener to prefs changes; visibility inhibitor counter; seat unfocus inhibit toggling in `set_pointer_visible`.
- **Dependencies:** backend/clutter seat/stage APIs, sprite sync helper, prefs subsystem.
- **Integration role:** Core pointer abstraction feeding cursor renderer and sprite backend paths.
- **Risks/study notes:** Inhibitor count must stay balanced; visibility toggling has side effects on seat behavior and sprite sync; cursor texture-changed handlers are dynamically rebound.

### `sources/desktop/mutter/src/backends/meta-cursor-xcursor.c`
- **Purpose:** Implements `ClutterCursor` using Xcursor themes, caching by type+scale, animated frame support, and texture upload to Cogl.
- **Important symbols/config:** cursor name maps (modern + legacy fallback), cache attached to tracker qdata, theme-scale switching, frame tick/current delay, `prepare_at` logic for scaled stage views vs logical monitor scale.
- **Dependencies:** Xcursor library, prefs (theme/size), backend monitor/scale state, Clutter/Cogl texture APIs.
- **Integration role:** Main concrete cursor asset provider used by cursor tracker/renderer.
- **Risks/study notes:** Fallback cursor path warns once then creates opaque placeholder; scale rounding/hotspot quantization may affect perceived alignment; cache invalidation on cursor prefs change is essential to avoid stale assets.

### `sources/desktop/mutter/src/backends/meta-cursor-xcursor.h`
- **Purpose:** Public API for `MetaCursorXcursor`.
- **Important symbols/config:** getter by cursor type/tracker, theme scale setter, current image/scaled size accessors, name lookup functions.
- **Dependencies:** Clutter, Xcursor third-party header, tracker type.
- **Integration role:** Interface layer for consumers needing direct cursor-theme object behavior.
- **Risks/study notes:** API exposes low-level image access (`XcursorImage*`), so callers must treat returned data as cursor-owned.

### `sources/desktop/mutter/src/backends/meta-dbus-access-checker.c`
- **Purpose:** Small ACL helper for D-Bus callers, based on allowed bus names and current name owners.
- **Important symbols/config:** `AllowedSender` with `g_bus_watch_name_on_connection`; allow-list management; unsafe-mode bypass via `MetaContext`.
- **Dependencies:** `GDBusConnection`, `MetaContext` private unsafe mode.
- **Integration role:** Gatekeeper component likely used by exported D-Bus services before honoring method calls.
- **Risks/study notes:** Authorization matches sender unique name against watched owner snapshot; races around name-owner changes are handled by watcher callbacks but still time-sensitive.

### `sources/desktop/mutter/src/backends/meta-dbus-access-checker.h`
- **Purpose:** Declares access checker type and allow/check API.
- **Important symbols/config:** constructor takes connection+context; add allowed well-known sender names; runtime `is_sender_allowed`.
- **Dependencies:** GLib/GIO and MetaContext.
- **Integration role:** Reusable D-Bus policy utility.
- **Risks/study notes:** Must be explicitly populated with allowed senders; default is deny (unless unsafe mode).

### `sources/desktop/mutter/src/backends/meta-dbus-session-manager.c`
- **Purpose:** Generic manager for per-client D-Bus “sessions” (objects implementing `MetaDbusSession`), including bus name ownership, export skeleton, creation/inhibition, and shutdown cleanup.
- **Important symbols/config:** construct-only properties (backend, service name/path, session GType, interface skeleton); signals (`enabled`, `disabled`); session hash by UUID; varargs property builder for session creation; inhibit counter closes all sessions at first inhibit.
- **Dependencies:** GDBus name ownership/export, backend session watcher, `GInitable` sessions, `MetaDbusSession` interface.
- **Integration role:** Infrastructure reused by specific subsystems (e.g., color calibration sessions) to manage lifecycle tied to D-Bus clients.
- **Risks/study notes:** Varargs/property collection relies on correct types; manager asserts sessions hash empty on finalize; when inhibited, existing sessions are force-closed.

### `sources/desktop/mutter/src/backends/meta-dbus-session-manager.h`
- **Purpose:** Public API for session manager lifecycle and querying.
- **Important symbols/config:** create/get session, inhibit/uninhibit, connection/skeleton access, enabled state and count.
- **Dependencies:** backend types, GIO.
- **Integration role:** Entrypoint for services that need managed D-Bus session objects.
- **Risks/study notes:** `create_session` varargs contract is error-prone if callers pass mismatched property names/types.

### `sources/desktop/mutter/src/backends/meta-dbus-session-watcher.c`
- **Purpose:** Defines `MetaDbusSession` interface behavior and client watcher that auto-closes sessions when D-Bus clients vanish.
- **Important symbols/config:** per-client struct with watched bus name + session list; `meta_dbus_session_queue_close` idle-close helper; helper getters for interface properties (`session-manager`, `peer-name`, `id`).
- **Dependencies:** GIO bus name watching, session manager/service skeleton connection.
- **Integration role:** Safety layer preventing orphaned long-lived sessions after client disconnect/crash.
- **Risks/study notes:** Client vanish path logs warning and destroys all associated sessions; correctness depends on each session implementation emitting `session-closed` via `meta_dbus_session_notify_closed`.

### `sources/desktop/mutter/src/backends/meta-dbus-session-watcher.h`
- **Purpose:** Interface declarations for session watcher/session abstraction and utility helpers.
- **Important symbols/config:** session property indices, `close` virtual, watch/install/notify/queue-close/getter APIs.
- **Dependencies:** backend forward types.
- **Integration role:** Common contract shared by manager and concrete session object implementations.
- **Risks/study notes:** Header contains a likely typo in `meta_dbus_session_manager (MetaDbusSessionManager *session)` signature naming; worth verifying intended type in call sites.

### `sources/desktop/mutter/src/backends/meta-dbus-utils.c`
- **Purpose:** Escapes arbitrary strings into valid D-Bus path components and builds full object paths.
- **Important symbols/config:** `_esc_ident_bad` predicate; hex escaping as `_<xx>`; empty-name fallback `_`; `get_escaped_dbus_path`.
- **Dependencies:** GLib strings.
- **Integration role:** Utility for safe dynamic object paths.
- **Risks/study notes:** Escaping uses byte-wise lowercase hex; callers should not assume reversibility without matching decode logic.

### `sources/desktop/mutter/src/backends/meta-dbus-utils.h`
- **Purpose:** Declaration for D-Bus path escaping helper.
- **Important symbols/config:** `get_escaped_dbus_path(prefix, component)`.
- **Dependencies:** none beyond C runtime/GLib allocation conventions.
- **Integration role:** Shared helper interface.
- **Risks/study notes:** Returns heap string; caller-owned free required.

### `sources/desktop/mutter/src/backends/meta-display-config-shared.h`
- **Purpose:** Shared enum definitions between Mutter and gnome-desktop for power-save states.
- **Important symbols/config:** `MetaPowerSave` values including `UNSUPPORTED=-1`.
- **Dependencies:** intentionally none (explicit comment forbids includes).
- **Integration role:** ABI-compatible cross-project contract for display power states.
- **Risks/study notes:** Because shared externally, enum changes are compatibility-sensitive.

### `sources/desktop/mutter/src/backends/meta-dnd-private.h`
- **Purpose:** Private declarations for Wayland drag-and-drop handling hooks.
- **Important symbols/config:** begin/end modal handlers; motion-event handler.
- **Dependencies:** backend private compositor/DnD types and `ClutterEvent`.
- **Integration role:** Internal entrypoints likely invoked by compositor/input event pipeline.
- **Risks/study notes:** Only declarations here; behavior/race concerns (modal transitions during DnD) must be inspected in implementation files.

### `sources/desktop/mutter/src/backends/meta-egl-ext.h`
- **Purpose:** Compatibility extension header filling missing EGL extension constants/prototypes across vendor/older stacks.
- **Important symbols/config:** conditional definitions for `EGL_WL_bind_wayland_display` gaps, stream acquire mode, NV output/stream attrib, wayland eglstream constants.
- **Dependencies:** EGL core + Khronos ext headers + Mesa ext header.
- **Integration role:** Normalizes compile-time EGL symbols so backend can use newer APIs even on incomplete headers.
- **Risks/study notes:** Conditional redefinitions must match driver ABI; comments mention legacy Mesa quirks and eventual removal targets.

### `sources/desktop/mutter/src/backends/meta-egl.c`
- **Purpose:** `MetaEgl` wrapper around EGL API/extension function pointers with consistent GLib error handling.
- **Important symbols/config:** function pointer table loaded in `constructed`; `META_EGL_ERROR` quark; wrappers for init/config/surface/context/image/dmabuf/stream/sync/device query APIs; extension-string checker utilities.
- **Dependencies:** EGL core/ext APIs, GLib/GObject, Wayland/EGL interop types.
- **Integration role:** Central backend abstraction for EGL operations, isolating direct EGL calls and extension resolution from higher rendering code.
- **Risks/study notes:** Many wrappers require proc pointer validity checks; error mapping relies on `eglGetError` timing; `meta_egl_choose_all_configs` returns `EGLConfig*` (caller must free); dmabuf attrib builder currently handles up to 3 planes explicitly.

