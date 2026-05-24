# Research: sources/desktop/mutter/src/backends/meta-backlight-ref-white-private.h

Source group: `group-011621-b001b4998a40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/backends/edid-parse.c`
- **Purpose:** Parses raw EDID bytes into Mutter’s `MetaEdidInfo` using `libdisplay-info`.
- **Important symbols/config:** `meta_edid_info_new_parse()`, descriptor tag switch (`PRODUCT_SERIAL`, `PRODUCT_NAME`, `RANGE_LIMITS`), `meta_edid_info_free()`.
- **Dependencies:** `libdisplay-info` (`di_info_*`, `di_edid_*`), GLib allocation helpers.
- **Integration role:** Supplies monitor identity/color/HDR metadata used by monitor/color/backends code.
- **Risks:** Assumes several `libdisplay-info` getters return non-NULL before `memcpy`; sparse validation; `default_gamma` comment in header suggests semantic drift.

## FILE: `sources/desktop/mutter/src/backends/edid.h`
- **Purpose:** Defines the `MetaEdidInfo` data model and parse/free API.
- **Important symbols/config:** `MetaEdidInfo` fields for vendor/product/serial, color primaries, gamma, min vertical rate, signal colorimetry, HDR metadata.
- **Dependencies:** `libdisplay-info/info.h`, GLib autoptr cleanup macro.
- **Integration role:** Shared contract consumed by monitor/color/backlight paths.
- **Risks:** Optional/invalid EDID values are represented in plain fields (few invariants enforced here).

## FILE: `sources/desktop/mutter/src/backends/gsm-inhibitor-flag.h`
- **Purpose:** Defines inhibitor bit flags for session actions.
- **Important symbols/config:** `GsmInhibitorFlag` enum (`LOGOUT`, `SWITCH_USER`, `SUSPEND`, `IDLE`, `AUTOMOUNT`).
- **Dependencies:** GLib type conventions only.
- **Integration role:** Common bitmask vocabulary for inhibitor-related backend/session logic.
- **Risks:** None in file; correctness depends on consistent bitmask interpretation elsewhere.

## FILE: `sources/desktop/mutter/src/backends/meta-a11y-manager.c`
- **Purpose:** Implements the `org.freedesktop.a11y.Manager` D-Bus service for keyboard monitor and pointer locator.
- **Important symbols/config:** `MetaA11yManager`, per-client `MetaA11yKeyGrabber`, `a11y-modifiers-changed` signal, access gate `check_access()`, methods `grab/watch/set-key-grabs/query-pointer`.
- **Dependencies:** GDBus skeletons (`meta-dbus-a11y`), compositor pointer query, backend/context/debug control, access checker.
- **Integration role:** Bridges input/compositor events to assistive tech clients; `meta_a11y_manager_notify_clients()` participates in key event routing.
- **Risks:** State-heavy key grabbing logic (modifier tracking + per-client rules) is easy to regress; exact modifier matching may surprise clients; lifecycle coupling to bus-name watchers is critical.
- **Study notes:** Trace flow: D-Bus method -> grabber state update -> `meta_a11y_manager_notify_clients()` key filtering -> `KeyEvent`/`PointerPositionChanged` emission.

## FILE: `sources/desktop/mutter/src/backends/meta-a11y-manager.h`
- **Purpose:** Public interface for `MetaA11yManager`.
- **Important symbols/config:** constructor, key event notification entrypoint, pointer motion notifier, modifier keysym exporter.
- **Dependencies:** `MetaBackend` forward types, Clutter events.
- **Integration role:** Backend-owned manager API used by core input/event loop.
- **Risks:** `get_modifier_keysyms()` ownership contract must be respected by callers.

## FILE: `sources/desktop/mutter/src/backends/meta-backend-private.h`
- **Purpose:** Internal backend class/vfunc contract plus internal accessor API.
- **Important symbols/config:** `MetaBackendClass` vfunc table (init phases, renderer/input/monitor creation, keymap ops, pause/resume, constraints, capabilities).
- **Dependencies:** broad backend subsystem headers (renderer, monitor manager, input settings/mapper, context, XKB, EGL, etc.).
- **Integration role:** Central polymorphic seam between generic backend core and platform-specific backends.
- **Risks:** Large surface area with compile-time feature flags; init/order assumptions across vfuncs are non-trivial.

## FILE: `sources/desktop/mutter/src/backends/meta-backend-types.h`
- **Purpose:** Forward declarations and small shared structs/enums for backend domain types.
- **Important symbols/config:** opaque type declarations, `MetaCtm`, `MetaGammaLut`.
- **Dependencies:** basic stdint/stddef.
- **Integration role:** Reduces include coupling across backend modules.
- **Risks:** Mostly none; stale forward declarations can cause ABI/API drift if not kept aligned.

## FILE: `sources/desktop/mutter/src/backends/meta-backend.c`
- **Purpose:** Core abstract backend implementation: lifecycle, subsystem wiring, event dispatch, device handling, power/session integration, cursor policy, keymap and GPU signaling.
- **Important symbols/config:** `MetaBackendPrivate`, `meta_backend_initable_init()`, custom Clutter event source, signals (`keymap-changed`, `gpu-added`, `prepare-shutdown`, etc.), cursor inhibition and pointer visibility heuristics.
- **Dependencies:** Clutter, GObject/GInitable, UPower/login1 D-Bus, monitor/renderer/input/color/a11y/remote-desktop subsystems.
- **Integration role:** Orchestrator that instantiates and connects most compositor backend services.
- **Risks:** High complexity and initialization ordering risk; many async/system bus watchers and feature-flag branches; subtle event-path behavior changes can affect input/cursor/render stability.
- **Study notes:** Read in sequence: class init -> initable init pipeline -> event dispatch/update path (`dispatch_clutter_event`/`meta_backend_update_from_event`) -> subsystem getters/signals.

## FILE: `sources/desktop/mutter/src/backends/meta-backlight-private.h`
- **Purpose:** Internal abstract base class contract for backlight implementations.
- **Important symbols/config:** async vfuncs `set_brightness` and `set_brightness_finish`; helpers for backend/name/target tracking.
- **Dependencies:** `MetaBacklight` public type + GLib async patterns.
- **Integration role:** Common backend-independent brightness state machine API.
- **Risks:** Subclasses must obey async contract (single in-flight semantics expected by base class).

## FILE: `sources/desktop/mutter/src/backends/meta-backlight-ref-white-private.h`
- **Purpose:** Declares a `MetaBacklight` subclass that controls brightness via reference-white scaling.
- **Important symbols/config:** `meta_backlight_ref_white_new()`, getter for `original_ref_white`.
- **Dependencies:** monitor/backend types, output headers.
- **Integration role:** Alternate brightness backend for color-managed luminance scaling paths.
- **Risks:** Semantic mapping differs from sysfs brightness (percent-like factor, not hardware level).

## FILE: `sources/desktop/mutter/src/backends/meta-backlight-ref-white.c`
- **Purpose:** Implements reference-white backlight by adjusting `MetaColorDevice` reference luminance factor.
- **Important symbols/config:** idle-applied async setter (`on_change_ref_white`), factor mapping `brightness_target / 100.f`, ctor min/max = 10..210.
- **Dependencies:** `MetaColorManager`/`MetaColorDevice`, backend color manager accessors.
- **Integration role:** Connects shell brightness controls to color pipeline, not to physical backlight device.
- **Risks:** Factor range allows >1.0 amplification; relies on monitor/color-device availability; monitor pointer lifetime is assumed external.

## FILE: `sources/desktop/mutter/src/backends/meta-backlight-sysfs-private.h`
- **Purpose:** Declares sysfs-backed `MetaBacklight` subclass.
- **Important symbols/config:** `meta_backlight_sysfs_new()` with `MetaOutputInfo` matching.
- **Dependencies:** backend types + output metadata.
- **Integration role:** Entrypoint for hardware backlight implementation.
- **Risks:** Construction may fail at runtime depending on sysfs/udev environment.

## FILE: `sources/desktop/mutter/src/backends/meta-backlight-sysfs.c`
- **Purpose:** Implements hardware brightness through sysfs, preferring login1 `SetBrightness` and falling back to `pkexec mutter-backlight-helper`.
- **Important symbols/config:** `meta_backlight_sysfs_update()`, `get_backlight_info()` min/max heuristics, async setter path (`on_login1_brightness_set` / helper subprocess), udev change listener.
- **Dependencies:** GUdev, login1 D-Bus proxy, launcher/udev backend services, subprocess/pkexec.
- **Integration role:** Concrete bridge between Mutter brightness API and kernel backlight interfaces.
- **Risks:** Privilege path split (login1 vs pkexec) is operationally sensitive; static `GOnce` session-proxy lookup can freeze first-result behavior across backend lifetime; sysfs value clamping may hide firmware quirks.
- **Study notes:** Verify behavior on systems without login1 `SetBrightness` (fallback helper path).

## FILE: `sources/desktop/mutter/src/backends/meta-backlight.c`
- **Purpose:** Base brightness state machine with async convergence and property API.
- **Important symbols/config:** `brightness_target`, `pending` flag, `meta_backlight_set_brightness()`, callback `on_brightness_set()` retry-on-race logic.
- **Dependencies:** backend context shutdown signal, subclass vfuncs.
- **Integration role:** Ensures uniform behavior across sysfs/ref-white subclasses.
- **Risks:** Correctness depends on subclasses returning actual applied value; repeated target churn during pending ops can cause frequent retries.

## FILE: `sources/desktop/mutter/src/backends/meta-barrier-private.h`
- **Purpose:** Internal abstraction for backend-specific pointer barrier implementation.
- **Important symbols/config:** `MetaBarrierImplClass` vfuncs (`is_active`, `release`, `destroy`), helpers to emit hit/left and access barrier config.
- **Dependencies:** `MetaBorder`, public barrier API.
- **Integration role:** Separates policy/object model from backend-specific barrier mechanics.
- **Risks:** Impl must preserve object lifetime and event refcount rules.

## FILE: `sources/desktop/mutter/src/backends/meta-barrier.c`
- **Purpose:** Implements generic `MetaBarrier` object, signals, properties, initable setup, and `MetaBarrierEvent` boxed type.
- **Important symbols/config:** property-backed geometry/direction/flags, `meta_barrier_release()`, `meta_barrier_destroy()`, `hit`/`left` signals, native impl creation when available.
- **Dependencies:** GLib object/initable, backend-native impl under `HAVE_NATIVE_BACKEND`.
- **Integration role:** Public pointer-barrier API façade used by higher-level input confinement logic.
- **Risks:** Backend impl absence yields init failure; active-barrier destruction is treated as bug; manual extra ref/unref lifecycle is subtle.

## FILE: `sources/desktop/mutter/src/backends/meta-clipboard-session.c`
- **Purpose:** Per-peer clipboard mediation session over D-Bus, including ownership updates and data transfer plumbing via Unix FDs.
- **Important symbols/config:** permission check by sender name, enable/disable/set-selection handlers, transfer request serial table, read/write pipe-based transfer, 15s cleanup timeout.
- **Dependencies:** DBus-generated clipboard skeleton, `MetaSelection` + remote source, gio unix fd/stream APIs.
- **Integration role:** Core remote clipboard bridge (likely remote desktop/session watcher integration path).
- **Risks:** Protocol/state complexity (serial tracking, cancellation, single-read constraint); incorrect peer identity handling would be security-sensitive; `selection_write_done` currently acknowledges without validating serial/success semantics.
- **Study notes:** Follow ownership flow (`current_source`) and transfer lifecycle (`request_transfer` -> write/read -> completion/cancel).

## FILE: `sources/desktop/mutter/src/backends/meta-clipboard-session.h`
- **Purpose:** Declares clipboard session API and constructor.
- **Important symbols/config:** enable/disable/set-selection/read/write/request-transfer functions.
- **Dependencies:** backend types + generated D-Bus header.
- **Integration role:** Interface used by session manager/watcher and selection-source code.
- **Risks:** Caller must obey stateful method ordering (enable before transfer methods).

## FILE: `sources/desktop/mutter/src/backends/meta-color-calibration-session.c`
- **Purpose:** D-Bus calibration session for one monitor; starts calibration mode, accepts LUT updates, and stops/tears down session.
- **Important symbols/config:** `meta_color_calibration_session_initable_init()`, `handle_set_crtc_gamma_lut`, `handle_stop`, `MetaDbusSession` close integration.
- **Dependencies:** color manager/device, monitor, D-Bus session manager/watcher, generated color manager D-Bus API.
- **Integration role:** Session-scoped calibration control plane between client tooling and monitor gamma pipeline.
- **Risks:** No per-method access checks in this file (assumed handled by session framework); global session ID counter is process-local and non-persistent.

## FILE: `sources/desktop/mutter/src/backends/meta-color-calibration-session.h`
- **Purpose:** Declares calibration session type and object-path accessor.
- **Important symbols/config:** `meta_color_calibration_session_get_object_path()`.
- **Dependencies:** generated color manager D-Bus API.
- **Integration role:** Lightweight public/internal header for session orchestration.
- **Risks:** Minimal; object-path uniqueness depends on static counter behavior.

## FILE: `sources/desktop/mutter/src/backends/meta-color-device.c`
- **Purpose:** Full monitor color-device pipeline: colord device lifecycle, profile generation/assignment, white-point and gamma LUT updates, calibration mode, color-state publication.
- **Important symbols/config:** `MetaColorDevice` state (`pending_state`, assigned/device profiles, `reference_luminance_factor`, `is_calibrating`), async colord create/find/connect, profile generation from EFI panel ICC or EDID/sRGB fallback, `meta_color_device_update()` / `update_white_point()` / `update_color_state()`.
- **Dependencies:** colord (`CdClient/CdDevice/CdIcc`), LCMS, monitor/color manager/color store/profile objects, debug control, clutter color-state primitives, filesystem async I/O.
- **Integration role:** Central glue between hardware monitor metadata, colord profile management, compositor color transforms, and brightness/color calibration behavior.
- **Risks:** Very stateful async logic (pending bits + cancellables) is race-prone; synchronous lookup in dispose (`find_device_sync`) can block; profile generation paths depend on external firmware/EDID quality; brightness side-effects from profile metadata can surprise.
- **Study notes:** Map transitions: creation -> pending flags -> ready signal; then runtime update paths (temperature/calibration/reference luminance/HDR force).

