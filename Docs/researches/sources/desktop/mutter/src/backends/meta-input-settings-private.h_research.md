# Research: sources/desktop/mutter/src/backends/meta-input-settings-private.h

Source group: `group-011623-3ff603103e78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/backends/meta-egl.h`
- Purpose: Declares `MetaEgl`, a GObject wrapper around EGL that normalizes error handling (`GError`) and extension probing.
- Important symbols/config: `META_EGL_ERROR`, `meta_egl_initialize()`, `meta_egl_get_proc_address()`, config/surface/context creation helpers, dma-buf/image/stream/sync APIs.
- Dependencies: EGL core + extensions (`egl.h`, `eglext.h`, `eglmesaext.h`), GLib object/error types, Wayland types in some APIs.
- Integration role: Backend-facing abstraction layer so higher modules use consistent EGL calls without direct raw error plumbing.
- Risks/study notes: Large extension surface means feature gating must be strict; varargs extension checks are flexible but easy to misuse.

## `sources/desktop/mutter/src/backends/meta-eis-client.c`
- Purpose: Implements per-client libeis handling, translating incoming EIS events into `ClutterVirtualInputDevice` events.
- Important symbols/config: `MetaEisClient`, `MetaEisDevice`, capability-based device creation (`configure_rel`, `configure_abs`, `configure_touch`, `configure_keyboard`), viewport-aware routing, key/button bitmaps, touch slot mapping (`MAX_SLOTS`).
- Dependencies: libeis, Clutter seat/keymap APIs, `MetaEis`, `MetaEisViewport`, backend keymap/monitor internals, xkb keymap export via `MtkAnonymousFile`.
- Integration role: Core bridge between remote/libei input streams and Mutter’s internal virtual input stack, including dynamic device lifecycle on seat bind updates.
- Risks/study notes: `acquire_slot()` can return `-1` and is not checked before touch notify; `get_slot()` default `0` on missing map can misroute events; hash-table iteration + device removal requires careful reentrancy assumptions.

## `sources/desktop/mutter/src/backends/meta-eis-client.h`
- Purpose: Public interface for creating an EIS client wrapper and feeding libeis events into it.
- Important symbols/config: `MetaEisClient`, `meta_eis_client_new()`, `meta_eis_client_process_event()`.
- Dependencies: GLib GObject, libeis event/client structs, `MetaEis`.
- Integration role: Minimal API boundary used by `MetaEis` dispatcher.
- Risks/study notes: Event ownership/lifetime correctness is delegated to caller (`MetaEis` loop).

## `sources/desktop/mutter/src/backends/meta-eis-viewport.c`
- Purpose: Implements `MetaEisViewport` interface signal plumbing and virtual dispatch wrappers.
- Important symbols/config: `"viewport-changed"` signal; wrappers for `is_standalone`, mapping ID, geometry, scale, coordinate transform.
- Dependencies: GLib interface/signal system.
- Integration role: Normalizes viewport contract so EIS device region mapping can be backend-agnostic.
- Risks/study notes: All behavior is interface-implementation-defined; callers must handle `FALSE` returns robustly.

## `sources/desktop/mutter/src/backends/meta-eis-viewport.h`
- Purpose: Declares viewport interface used by EIS input mapping.
- Important symbols/config: `MetaEisViewportInterface` virtuals (`get_position`, `get_size`, `transform_coordinate`, etc.).
- Dependencies: GLib object/interface.
- Integration role: Common abstraction for monitor/logical viewport-aware absolute/touch routing.
- Risks/study notes: Interface requires consistent coordinate semantics across implementations to avoid pointer/touch drift.

## `sources/desktop/mutter/src/backends/meta-eis.c`
- Purpose: Implements `MetaEis`, owning libeis context, client registry, event source, and viewport list/signaling.
- Important symbols/config: `process_event()`, `meta_event_source_*` custom `GSource`, `"viewports-changed"` signal, optional native-backend sync path (`HAVE_EIS_EVENT_REF`).
- Dependencies: libeis server API, GLib main loop, `MetaEisClient`, backend/native seat thread hooks.
- Integration role: Top-level EIS server manager that accepts clients, dispatches events, and propagates viewport topology changes to clients.
- Risks/study notes: Event/thread sync path is conditional and complex; correctness depends on backend type and cancellation timing.

## `sources/desktop/mutter/src/backends/meta-eis.h`
- Purpose: Public API for constructing/managing `MetaEis`.
- Important symbols/config: `MetaEisDeviceTypes` flags, viewport add/remove/take/peek APIs, `meta_eis_add_client_get_fd()`.
- Dependencies: backend type headers and viewport interface.
- Integration role: Entry point for backend components exposing EIS sockets and viewport updates.
- Risks/study notes: `peek_viewports()` exposes internal list directly (caller must treat as non-owning, mutable-by-owner).

## `sources/desktop/mutter/src/backends/meta-fd-source.c`
- Purpose: Generic helper to create a pollable `GSource` around an fd with custom prepare/dispatch callbacks.
- Important symbols/config: `meta_create_fd_source()`, `MetaFdSource`, automatic `close(fd)` in source finalize.
- Dependencies: GLib main loop, POSIX `close`.
- Integration role: Reused for fd-driven subsystems (notably EIS in input capture session).
- Risks/study notes: Source finalizer closes fd unconditionally; callers must transfer ownership and avoid double-close elsewhere.

## `sources/desktop/mutter/src/backends/meta-fd-source.h`
- Purpose: Header for fd source constructor helper.
- Important symbols/config: `meta_create_fd_source(...)`.
- Dependencies: GLib core.
- Integration role: Utility API for backend event loop integration.
- Risks/study notes: API contract implicitly includes fd ownership transfer.

## `sources/desktop/mutter/src/backends/meta-gles3-table.h`
- Purpose: Declares dynamically-loaded GLES extension function table.
- Important symbols/config: `MetaGles3Table.glEGLImageTargetTexture2DOES`.
- Dependencies: GLES2/GLES3 headers and extension typedefs.
- Integration role: Keeps extension entrypoints off static link path and loaded at runtime.
- Risks/study notes: Table currently small; adding extensions requires synchronized loader usage.

## `sources/desktop/mutter/src/backends/meta-gles3.c`
- Purpose: Implements `MetaGles3` helper for GL error validation, extension checks, and lazy proc loading via `MetaEgl`.
- Important symbols/config: `meta_gles3_ensure_loaded()`, `meta_gles3_validate()`, `meta_gles3_has_extensions()`, `get_gl_error_str()`.
- Dependencies: OpenGL ES APIs, GLib errors/warnings, `MetaEgl` proc resolver.
- Integration role: Safety wrapper used by rendering/backend code to reduce repetitive GL error boilerplate.
- Risks/study notes: `meta_gles3_ensure_loaded()` hard-fails via `g_error` if symbol missing; extension probing uses `glGetString(GL_EXTENSIONS)` (context/state assumptions matter).

## `sources/desktop/mutter/src/backends/meta-gles3.h`
- Purpose: Public API/macros for `MetaGles3`.
- Important symbols/config: `GLBAS` and `GLEXT` macros wrap calls then validate GL errors; constructor `meta_gles3_new()`.
- Dependencies: GLib + `MetaEgl`.
- Integration role: Provides uniform call-site pattern for base and extension GL entrypoints.
- Risks/study notes: Macro-based wrappers can hide control-flow side effects and are harder to debug at call sites.

## `sources/desktop/mutter/src/backends/meta-gpu.c`
- Purpose: Base `MetaGpu` object managing backend reference plus output/CRTC/mode lists.
- Important symbols/config: virtual `read_current`, list “take” APIs, `meta_gpu_has_hotplug_mode_update()`, `meta_gpu_find_output()`.
- Dependencies: backend private API, output/mode object types, GObject properties.
- Integration role: Shared GPU abstraction superclass for backend-specific GPU implementations.
- Risks/study notes: Ownership transitions rely on callers supplying correctly ref-owned lists.

## `sources/desktop/mutter/src/backends/meta-gpu.h`
- Purpose: API and derivable class declaration for GPU backends.
- Important symbols/config: `MetaGpuClass.read_current`, getters/take-setters, `meta_gpu_has_hotplug_mode_update()`.
- Dependencies: backend types, export macros.
- Integration role: Defines extension point for concrete GPU backends.
- Risks/study notes: ABI-sensitive virtual contract; subclasses must implement `read_current` consistently.

## `sources/desktop/mutter/src/backends/meta-idle-manager.c`
- Purpose: D-Bus service manager for Mutter idle monitor interface.
- Important symbols/config: Bus name `org.gnome.Mutter.IdleMonitor`, DBus handlers for add/remove watch, get/reset idletime, `DBusWatch` lifecycle.
- Dependencies: `MetaIdleMonitor`, generated DBus skeletons, GLib DBus APIs.
- Integration role: Exposes idle monitoring to clients and ties watch lifecycle to D-Bus name ownership.
- Risks/study notes: `reset-idletime` intentionally gated by env var for testing; `meta_idle_manager_free()` doesn’t unref `core_monitor` in shown code (possible lifetime leak unless external ownership handles it).

## `sources/desktop/mutter/src/backends/meta-idle-manager.h`
- Purpose: Public manager API for idle monitoring.
- Important symbols/config: `meta_idle_manager_new/free`, `get_core_monitor`, `reset_idle_time`.
- Dependencies: backend types, forward declarations.
- Integration role: Backend-owned utility for exposing idle state externally.
- Risks/study notes: Manual alloc/free style (not GObject) requires disciplined ownership at call sites.

## `sources/desktop/mutter/src/backends/meta-idle-monitor-private.h`
- Purpose: Private internals for idle monitor implementation.
- Important symbols/config: `MetaIdleMonitorWatch` struct fields (timeout source, inhibitable flags, callback metadata), constructor/reset/get_manager declarations.
- Dependencies: display private + public idle monitor API.
- Integration role: Internal contract shared by manager and implementation.
- Risks/study notes: Watch bookkeeping fields imply complex source lifecycle; misuse can leak/double-remove sources.

## `sources/desktop/mutter/src/backends/meta-idle-monitor.c`
- Purpose: Implements idle time tracking, watch scheduling, inhibitor-aware behavior, and user-active notifications.
- Important symbols/config: `meta_idle_monitor_add_idle_watch(_full)`, `meta_idle_monitor_add_user_active_watch()`, `meta_idle_monitor_reset_idletime()`, inhibitor updates via SessionManager `InhibitedActions`.
- Dependencies: GLib hash/source APIs, DBus proxy to GNOME SessionManager, backend flags (`GSM_INHIBITOR_FLAG_IDLE`).
- Integration role: Core timing engine behind idle D-Bus service and internal idle consumers.
- Risks/study notes: Uses custom `GSource` ready-time logic; correctness depends on monotonic clock and inhibitor transitions.

## `sources/desktop/mutter/src/backends/meta-input-capture-private.h`
- Purpose: Private activation/deactivation hooks for input capture manager.
- Important symbols/config: `meta_input_capture_activate()`, `meta_input_capture_deactivate()`.
- Dependencies: public input capture/session types.
- Integration role: Allows session code to trigger router state changes without exposing internals publicly.
- Risks/study notes: Thin API; sequencing must stay aligned with session state machine.

## `sources/desktop/mutter/src/backends/meta-input-capture-session.c`
- Purpose: Implements per-client input capture session: D-Bus protocol, barrier setup, EIS socket/server handling, event forwarding, and activation lifecycle.
- Important symbols/config: state machine (`INIT/ENABLED/ACTIVATED/CLOSED`), barrier validation (`check_barrier`), EIS setup (`setup_client`, `ensure_eis_*`), remote-access handle integration, monitor/keymap change handlers.
- Dependencies: libeis, DBus session manager/skeletons, monitor/logical monitor APIs, `MetaBarrier`, `MetaClipboardSession`, `MetaInputCapture`, `MetaFdSource`.
- Integration role: Central implementation of compositor-side capture sessions that hand input out via EIS once activation barriers are hit.
- Risks/study notes: Notable edge cases include repeated horizontal flag check in scroll handling (`stop_y` appears gated by horizontal flag), and delicate state transitions around cancellation/pressed-key counters.

## `sources/desktop/mutter/src/backends/meta-input-capture-session.h`
- Purpose: Public-ish API for session object and event ingestion.
- Important symbols/config: `MetaInputCaptureSession`, `MetaInputCaptureSessionHandle`, `meta_input_capture_session_process_event()`, cancel notify.
- Dependencies: DBus skeleton parent type, viewport info, remote access controller types.
- Integration role: Connects manager/event router with per-session logic.
- Risks/study notes: Event processing assumes active session semantics managed externally.

## `sources/desktop/mutter/src/backends/meta-input-capture.c`
- Purpose: Session manager for input capture D-Bus service and event-router integration.
- Important symbols/config: D-Bus name/path (`org.gnome.Mutter.InputCapture`), `meta_input_capture_set_event_router()`, activation/deactivation + active session tracking.
- Dependencies: DBus session-manager base class, Clutter seat virtual device capability query, session type.
- Integration role: Top-level object created by backend to expose capture API and route compositor events to active session.
- Risks/study notes: `handle_create_session` ignores requested `capabilities`; enum sets `NONE = 1<<0` (nonzero “none” bit), which may be intentional protocol-wise but deserves verification.

## `sources/desktop/mutter/src/backends/meta-input-capture.h`
- Purpose: Public API for input capture manager.
- Important symbols/config: enable/disable callback typedefs, constructor, router setup, cancellation/event processing functions.
- Dependencies: session manager base, Clutter events, generated D-Bus type headers.
- Integration role: Backend-facing contract for integrating capture with compositor event flow.
- Risks/study notes: Requires router callbacks to be set exactly once before activation paths are used.

## `sources/desktop/mutter/src/backends/meta-input-device-private.h`
- Purpose: Declares abstract `MetaInputDevice` (subclass of `ClutterInputDevice`) with backend linkage and optional libwacom accessor.
- Important symbols/config: `meta_input_device_get_backend()`, `meta_input_device_get_wacom_device()` under `HAVE_LIBWACOM`.
- Dependencies: Clutter input types, backend types, optional libwacom.
- Integration role: Internal base for backend-specific input device objects with metadata extensions.
- Risks/study notes: Conditional libwacom API means call sites must be build-flag aware.

## `sources/desktop/mutter/src/backends/meta-input-device.c`
- Purpose: Implements abstract `MetaInputDevice` storage for backend and optional wacom-device object.
- Important symbols/config: construct-only `backend` property, readable `wacom-device` property, libwacom probing in `constructed`.
- Dependencies: backend private API for wacom DB, libwacom (optional), Clutter device node path.
- Integration role: Adds compositor/backend context to low-level input device instances.
- Risks/study notes: Wacom lookup depends on valid device node and database availability; failure leaves `wacom_device` null.

## `sources/desktop/mutter/src/backends/meta-input-mapper-private.h`
- Purpose: Internal API for device-to-monitor mapping service.
- Important symbols/config: add/remove device, map queries by monitor/device, tablet settings accessor.
- Dependencies: backend types, Clutter devices, DBus input mapping skeleton.
- Integration role: Contract consumed by backend/input-settings code for mapping updates.
- Risks/study notes: API assumes mapper maintains synchronized device/output registries.

## `sources/desktop/mutter/src/backends/meta-input-mapper.c`
- Purpose: Implements mapping heuristics from input devices (touch/tablet/etc.) to logical monitors, plus DBus query service.
- Important symbols/config: score-based matching (`MetaOutputMatchType` bits), EDID/size/builtin/config matching, emitted signals (`device-mapped`, `device-enabled`, `device-aspect-ratio`), settings schema paths.
- Dependencies: monitor manager/logical monitor APIs, device metadata, optional libwacom, GSettings, DBus skeleton export.
- Integration role: Drives transform matrix/aspect ratio updates for mapped devices and exposes mapping lookup over D-Bus.
- Risks/study notes: `get_device_settings()` may return `NULL` for unsupported types but code connects signals without null check; candidate ordering logic is subtle and worth targeted tests with multi-monitor ambiguity.

## `sources/desktop/mutter/src/backends/meta-input-settings-private.h`
- Purpose: Declares backend-abstract input settings interface and wide set of virtual setters for device behavior/a11y.
- Important symbols/config: `MetaInputSettingsClass` virtuals (send-events, matrix, accel profiles, tablet/stylus/touchpad behavior, keyboard repeat), `MetaKbdA11ySettings`, helper entry points for device add/remove and matrix/enabled/aspect updates.
- Dependencies: gdesktop enums, Clutter input/tool types, backend/display types, optional libwacom.
- Integration role: Central policy abstraction between settings storage/signals and backend-specific device configuration implementation.
- Risks/study notes: Large virtual surface increases backend implementation burden; incomplete subclass implementations can silently omit behavior.

