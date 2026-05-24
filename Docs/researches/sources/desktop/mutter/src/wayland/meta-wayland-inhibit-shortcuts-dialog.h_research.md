# Research: sources/desktop/mutter/src/wayland/meta-wayland-inhibit-shortcuts-dialog.h

Source group: `group-011715-c1b3776b8e7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/wayland/meta-wayland-fractional-scale.c`
- **Purpose:** Implements `wp_fractional_scale_manager_v1`/`wp_fractional_scale_v1` server side and pushes preferred fractional scale per surface.
- **Key symbols/config:** `meta_wayland_init_fractional_scale()`, `wp_fractional_scale_manager_get_fractional_scale()`, `meta_wayland_fractional_scale_maybe_send_preferred_scale()`, wire conversion `round(scale * 120)`, protocol version `META_WP_FRACTIONAL_SCALE_VERSION`.
- **Dependencies:** Wayland resource lifecycle APIs, `MetaWaylandSurface` destroy signal, logical monitor scale from `meta_wayland_surface_get_preferred_scale_monitor()`.
- **Integration role:** Connects monitor scale state to clients that opt into fractional scale protocol.
- **Risks:** Single fractional-scale object allowed per surface; floating-point epsilon checks can suppress near-equal updates; assumes `surface->fractional_scale.resource` lifecycle is always kept in sync with surface destruction.
- **Study notes:** Track where `meta_wayland_fractional_scale_maybe_send_preferred_scale()` is called on output/focus/monitor changes to understand update cadence.

## `sources/desktop/mutter/src/wayland/meta-wayland-fractional-scale.h`
- **Purpose:** Public Wayland-internal API for fractional scale init and preferred-scale emission.
- **Key symbols/config:** `meta_wayland_init_fractional_scale()`, `meta_wayland_fractional_scale_maybe_send_preferred_scale()`.
- **Dependencies:** `MetaWaylandCompositor`, `MetaWaylandSurface` type defs.
- **Integration role:** Minimal bridge header consumed by compositor/surface code.
- **Risks:** No contract comments on expected scale units/range.
- **Study notes:** Pair with surface struct definition for `fractional_scale` fields.

## `sources/desktop/mutter/src/wayland/meta-wayland-gtk-shell.c`
- **Purpose:** Implements GNOME/GTK-specific `gtk_shell1` + `gtk_surface1` protocol features (modal hints, present/focus requests, titlebar gestures, app-menu/a11y/dbus metadata, bell/startup notification).
- **Key symbols/config:** `MetaWaylandGtkShell` object, per-surface `MetaWaylandGtkSurface` qdata, interfaces `meta_wayland_gtk_shell_interface` and `meta_wayland_gtk_surface_interface`, capability broadcast via `gtk_shell1_send_capabilities()`.
- **Dependencies:** `MetaWindow` operations (activate, type changes, menu, minimize/maximize), startup notification APIs, prefs APIs, seat grab serial validation for gestures.
- **Integration role:** Compatibility/control channel for GTK clients beyond core xdg-shell semantics.
- **Risks:** Behavior depends on compositor prefs/state (can surprise clients); gesture handling posts protocol error on unknown gesture; modal toggling is stateful and can desync if client logic is buggy.
- **Study notes:** Follow `configure` and `configure_edges` version gates for protocol compatibility behavior.

## `sources/desktop/mutter/src/wayland/meta-wayland-gtk-shell.h`
- **Purpose:** Declares `MetaWaylandGtkShell` type and compositor init entrypoint.
- **Key symbols/config:** `META_TYPE_WAYLAND_GTK_SHELL`, `meta_wayland_init_gtk_shell()`.
- **Dependencies:** `meta-wayland.h` for compositor types.
- **Integration role:** Type exposure for internal object ownership through compositor data.
- **Risks:** No teardown API here; lifecycle is tied to compositor object data.
- **Study notes:** Check where compositor stores/retrieves `"-meta-wayland-gtk-shell"` key.

## `sources/desktop/mutter/src/wayland/meta-wayland-idle-inhibit.c`
- **Purpose:** Implements `zwp_idle_inhibit_manager_v1` and bridges inhibition requests to `org.freedesktop.ScreenSaver` DBus `Inhibit/UnInhibit`.
- **Key symbols/config:** `MetaWaylandIdleInhibitor` state machine (`INITIALIZING/UNINHIBITED/INHIBITING/INHIBITED/UNINHIBITING`), `update_inhibition()`, actor obscured checks.
- **Dependencies:** Wayland resources, `MetaWaylandSurface`/`MetaSurfaceActor` signals, GDBus async calls, session bus screensaver interface.
- **Integration role:** Prevents session idle/suspend while a visible client-requested surface is active.
- **Risks:** Async transitions are race-prone; DBus failure paths log warnings but may leave client expectations unmet; inhibition tied to actor obscuration semantics.
- **Study notes:** Verify lifetime safety around callbacks when `resource` is destroyed mid-flight (explicit handling exists via `resource=NULL` and deferred free).

## `sources/desktop/mutter/src/wayland/meta-wayland-idle-inhibit.h`
- **Purpose:** Declares idle-inhibit global initialization.
- **Key symbols/config:** `meta_wayland_idle_inhibit_init()`.
- **Dependencies:** Wayland compositor types.
- **Integration role:** Called during compositor protocol/global registration.
- **Risks:** Boolean return requires caller to decide fallback policy.
- **Study notes:** Locate init ordering relative to seat/surface setup.

## `sources/desktop/mutter/src/wayland/meta-wayland-inhibit-shortcuts-dialog.c`
- **Purpose:** Manages per-surface user dialog for keyboard-shortcuts inhibition consent and reuses prior user response.
- **Key symbols/config:** `InhibitShortcutsData` qdata, response callback `inhibit_shortcuts_dialog_response_cb()`, show/cancel helpers.
- **Dependencies:** compositor dialog factory, `MetaWaylandSurface` shortcut inhibit/restore APIs, surface destroy signal.
- **Integration role:** Policy/UI layer used by protocol-facing shortcut inhibition code.
- **Risks:** Cached `last_response` can auto-apply on future requests without re-prompt; cancel path keeps dialog visible and defers behavior.
- **Study notes:** Confirm security/UX expectations for response reuse per surface lifetime.

## `sources/desktop/mutter/src/wayland/meta-wayland-inhibit-shortcuts-dialog.h`
- **Purpose:** Exposes dialog control/init APIs for shortcut inhibition.
- **Key symbols/config:** show/cancel/init functions.
- **Dependencies:** private Wayland surface/seat types.
- **Integration role:** Internal glue between protocol handling and compositor UI.
- **Risks:** API assumes caller ensures valid surface/seat context.
- **Study notes:** Identify all callers to understand when prompts appear.

## `sources/desktop/mutter/src/wayland/meta-wayland-inhibit-shortcuts.c`
- **Purpose:** Implements `zwp_keyboard_shortcuts_inhibit_manager_v1` and per-request inhibitor objects.
- **Key symbols/config:** `MetaWaylandKeyboardShotscutsInhibit` (typo in type name retained), destructor restores shortcuts and cancels dialog, active/inactive event emission.
- **Dependencies:** surface shortcut signals, inhibit-shortcuts dialog module, Wayland protocol resource lifecycle.
- **Integration role:** Protocol-facing endpoint for applications requesting temporary shortcut capture.
- **Risks:** Depends on toplevel existence for granting; potential policy confusion if multiple inhibitors coexist per surface/seat.
- **Study notes:** Check seat scoping and whether duplicate requests are filtered elsewhere.

## `sources/desktop/mutter/src/wayland/meta-wayland-inhibit-shortcuts.h`
- **Purpose:** Declares inhibitor type macro and protocol init function.
- **Key symbols/config:** `META_TYPE_WAYLAND_KEYBOARD_SHORTCUTS_INHIBIT`, `meta_wayland_keyboard_shortcuts_inhibit_init()`.
- **Dependencies:** Wayland + window/surface types.
- **Integration role:** Header-level type/API exposure.
- **Risks:** Declared GObject type differs from plain struct usage pattern in `.c`.
- **Study notes:** Confirm whether this type is ever instantiated as real `GObject` or mostly nominal.

## `sources/desktop/mutter/src/wayland/meta-wayland-input-device.c`
- **Purpose:** Base class for Wayland input devices with seat association and serial generation helper.
- **Key symbols/config:** construct-only `seat` pointer property, `meta_wayland_input_device_next_serial()`.
- **Dependencies:** `MetaWaylandSeat` (`seat->wl_display`), GObject private data.
- **Integration role:** Common superclass for keyboard/pointer/touch device abstractions.
- **Risks:** `seat` stored as raw pointer property (no ref ownership).
- **Study notes:** Verify object lifetimes guarantee seat outlives devices.

## `sources/desktop/mutter/src/wayland/meta-wayland-input-device.h`
- **Purpose:** Declares derivable `MetaWaylandInputDevice` API.
- **Key symbols/config:** `meta_wayland_input_device_get_seat()`, `meta_wayland_input_device_next_serial()`.
- **Dependencies:** GLib object system and Wayland seat types.
- **Integration role:** Shared contract for input subclasses.
- **Risks:** Limited API; subclasses rely on internal seat fields.
- **Study notes:** Inspect subclass constructors for property usage consistency.

## `sources/desktop/mutter/src/wayland/meta-wayland-input.c`
- **Purpose:** Event-handler stack/chaining framework for Wayland input routing, focus invalidation, and optional stage grab handling.
- **Key symbols/config:** `MetaWaylandInput`, `MetaWaylandEventHandler`, `MetaWaylandEventInterface`, `attach/detach`, `handle_event()`, chain-up helpers.
- **Dependencies:** Clutter stage/focus/sprite APIs, Wayland seat/compositor backend lookup, wl_list.
- **Integration role:** Central dispatcher that lets modules (pointer constraints, grabs, etc.) intercept/chain input behavior.
- **Risks:** Handler ordering is critical; first handler has special focus authority; incorrect detach/grab revocation handling can break focus sync.
- **Study notes:** Map all handler registrations to understand precedence and grab semantics.

## `sources/desktop/mutter/src/wayland/meta-wayland-input.h`
- **Purpose:** Declares input dispatcher type and event interface callback contract.
- **Key symbols/config:** `MetaWaylandEventInterface` callback set (`focus/motion/press/release/key/other`), chain-up helpers.
- **Dependencies:** Clutter event/focus types, Wayland surface types.
- **Integration role:** Shared API for all input-interception subsystems.
- **Risks:** Interface callbacks are optional; missing handlers lead to propagation by default.
- **Study notes:** Review users that rely on `other` for tablet/pad/IM events.

## `sources/desktop/mutter/src/wayland/meta-wayland-keyboard.c`
- **Purpose:** Full Wayland keyboard implementation: keymap distribution, focus enter/leave, key/modifier broadcast, repeat info, serial tracking for grabs/popups.
- **Key symbols/config:** `MetaWaylandKeyboard`, `MetaWaylandXkbInfo`, keymap ro-file via `MtkAnonymousFile`, `key_down_serials`, `last_key_up_serial`, `meta_wayland_keyboard_can_popup()`.
- **Dependencies:** xkbcommon, Clutter keymap/modifier state, backend keymap signals, GSettings (`org.gnome.desktop.peripherals.keyboard`), Wayland keyboard protocol.
- **Integration role:** Core keyboard path between compositor input and Wayland clients, including security-relevant serial checks.
- **Risks:** Complex state machine for pressed keys/modifiers/serials; mismatches can break popup/grab validation; repeated-key protocol version handling differs by client version.
- **Study notes:** Trace interaction between `meta_wayland_keyboard_update()` (state) and `meta_wayland_keyboard_handle_event()` (dispatch) to avoid ordering bugs.

## `sources/desktop/mutter/src/wayland/meta-wayland-keyboard.h`
- **Purpose:** Declares keyboard object API and test-visible focus getter.
- **Key symbols/config:** enable/disable/update/handle/focus/resource creation and grab/popup checks.
- **Dependencies:** input-device base class, Wayland/xkb/clutter types.
- **Integration role:** Public internal interface consumed by seat/input paths.
- **Risks:** API surface is broad; misuse of update vs handle sequence can desync xkb state.
- **Study notes:** Confirm callers always invoke update before/with event handling.

## `sources/desktop/mutter/src/wayland/meta-wayland-legacy-xdg-foreign.c`
- **Purpose:** Implements legacy unstable xdg-foreign v1 exporter/importer globals.
- **Key symbols/config:** exporter/importer binders, `export/import` handlers, resource destructors delegating to `meta_wayland_xdg_foreign_*` helpers.
- **Dependencies:** `meta-wayland-xdg-foreign-private` core logic, Wayland protocol `xdg-foreign-unstable-v1`.
- **Integration role:** Backward-compat support for cross-client surface parenting/handle passing.
- **Risks:** Legacy protocol quirks; handle validity and destroyed notifications must remain consistent with helper implementation.
- **Study notes:** Compare with non-legacy xdg-foreign implementation to understand migration/support scope.

## `sources/desktop/mutter/src/wayland/meta-wayland-legacy-xdg-foreign.h`
- **Purpose:** Declares legacy xdg-foreign initialization API.
- **Key symbols/config:** `meta_wayland_legacy_xdg_foreign_init()`.
- **Dependencies:** compositor types.
- **Integration role:** Protocol registration hook.
- **Risks:** Boolean return requires caller fallback/error handling.
- **Study notes:** Check whether init is conditional on runtime feature flags.

## `sources/desktop/mutter/src/wayland/meta-wayland-linux-drm-syncobj.c`
- **Purpose:** Implements `linux-drm-syncobj-v1` explicit sync manager, per-surface syncobj objects, imported timelines, and commit-time validation.
- **Key symbols/config:** `MetaWaylandDrmSyncobjManager`, `MetaWaylandSyncobjSurface`, `MetaWaylandSyncobjTimeline`, `MetaWaylandSyncPoint`, `meta_wayland_surface_explicit_sync_validate()`.
- **Dependencies:** EGL device queries, DRM caps (`DRM_CAP_SYNCOBJ_TIMELINE`), `MetaDrmTimeline`, dmabuf buffer type checks, Wayland protocol objects.
- **Integration role:** Enables explicit GPU synchronization for Wayland surfaces using DRM syncobj timelines.
- **Risks:** Hardware/driver capability matrix is strict; partial support falls back by disabling feature; validation rejects missing/conflicting acquire/release points; fd/error handling is safety-critical.
- **Study notes:** Follow where pending state acquire/release sync points are consumed during buffer import/composition.

## `sources/desktop/mutter/src/wayland/meta-wayland-linux-drm-syncobj.h`
- **Purpose:** Declares sync point type and explicit-sync APIs.
- **Key symbols/config:** `MetaWaylandSyncPoint` struct (`timeline`, `sync_point`), init/validate/timeline I/O functions.
- **Dependencies:** `MetaDrmTimeline`, Wayland surface state types, protocol header.
- **Integration role:** Shared interface between Wayland commit path and renderer/sync code.
- **Risks:** Public struct fields allow direct mutation if misused internally.
- **Study notes:** Verify ownership rules of `timeline` refs when state is copied/applied.

## `sources/desktop/mutter/src/wayland/meta-wayland-outputs.c`
- **Purpose:** Manages `wl_output` and `zxdg_output_v1` globals/resources, tracks monitor topology/mode/scale changes, and emits protocol updates.
- **Key symbols/config:** `MetaWaylandOutput` object, signals `output-destroyed`/`output-bound`, `send_output_events()`, `send_xdg_output_events()`, Xwayland scaling adjustments, delayed old-output destruction (10s).
- **Dependencies:** monitor manager/logical monitor APIs, Wayland output + xdg-output protocols, optional Xwayland manager.
- **Integration role:** Canonical output advertisement/synchronization layer for clients.
- **Risks:** Version-gated done/event sequencing is subtle; stale resources intentionally kept inert for grace period; xwayland-specific scaling path adds branch complexity.
- **Study notes:** Inspect monitor-change signal timing (`monitors-changing`) relative to other compositor reconfiguration steps.

## `sources/desktop/mutter/src/wayland/meta-wayland-outputs.h`
- **Purpose:** Declares output object type, getters, and init/finalize entrypoints.
- **Key symbols/config:** `meta_wayland_output_get_resources()`, `get_monitor()`, `get_monitor_mode()`.
- **Dependencies:** monitor manager/private compositor types.
- **Integration role:** Utility access for other modules needing output resources/monitor mapping.
- **Risks:** Getter exposure to internal lists requires careful non-owning use.
- **Study notes:** Check test usage of exported resource getter.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-constraints.c`
- **Purpose:** Implements pointer lock/confine protocol (`zwp_pointer_constraints_v1`) including activation/deactivation policy, region updates, and Xwayland-specific behavior.
- **Key symbols/config:** `MetaWaylandPointerConstraint`, per-surface constraints qdata, pending region state tied to `MetaWaylandSurfaceState` “applied” signal, lifetimes `ONESHOT/PERSISTENT`.
- **Dependencies:** pointer/input event-handler chain, seat/pointer focus tracking, region math, surface/window lifecycle, optional Xwayland frame geometry.
- **Integration role:** Enforces client pointer confinement/locking while preserving compositor focus and policy.
- **Risks:** High complexity around enable conditions (focus, appears-focused, Xwayland exceptions); pending-region apply timing can be tricky; wrong disable path can leak constraints or trap pointer.
- **Study notes:** Trace state transitions for one-shot constraints and confirm cleanup on surface/resource destruction.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-constraints.h`
- **Purpose:** Declares pointer-constraint type and helper APIs.
- **Key symbols/config:** init function, effective-region calculation, surface/compositor getters.
- **Dependencies:** window/Wayland types.
- **Integration role:** Interface used by confinement backend classes and tests.
- **Risks:** Effective region logic must stay consistent with protocol semantics across Xwayland/native.
- **Study notes:** Compare with `meta-pointer-lock-wayland`/`meta-pointer-confinement-wayland` implementations.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-gesture-hold.c`
- **Purpose:** Handles `zwp_pointer_gesture_hold_v1` events (begin/end/cancel) and resource registration per pointer client.
- **Key symbols/config:** `meta_wayland_pointer_gesture_hold_handle_event()`, `broadcast_end()`, active gesture tracking via `pointer_client->active_touchpad_gesture`.
- **Dependencies:** pointer focus client/surface APIs, Clutter touchpad hold events, gesture protocol.
- **Integration role:** One part of pointer gestures extension feeding client touchpad gesture stream.
- **Risks:** Assumes focused client exists; cancellation path relies on correct serial/time source.
- **Study notes:** Check coordination with swipe/pinch so only one active touchpad gesture is reported.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-gesture-hold.h`
- **Purpose:** Declares hold gesture event handling/resource creation/cancel helpers.
- **Key symbols/config:** `handle_event`, `create_new_resource`, `cancel`.
- **Dependencies:** Clutter event and Wayland types.
- **Integration role:** Called from generic pointer gesture dispatcher and pointer lifecycle code.
- **Risks:** None beyond caller sequencing.
- **Study notes:** Verify cancel is invoked on focus loss/grab transitions.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-gesture-pinch.c`
- **Purpose:** Implements pinch gesture protocol stream (begin/update/end/cancel).
- **Key symbols/config:** sends motion deltas, scale, rotation via fixed-point conversions.
- **Dependencies:** pointer focus client APIs, Clutter pinch gesture metrics, gesture protocol.
- **Integration role:** Per-client pinch forwarding for Wayland touchpad gestures.
- **Risks:** Unit/precision mapping between Clutter doubles and wl_fixed; requires consistent phase handling.
- **Study notes:** Compare update semantics with libinput/Clutter expectations.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-gesture-pinch.h`
- **Purpose:** Declares pinch gesture helpers.
- **Key symbols/config:** event handler, resource creation, cancel.
- **Dependencies:** Wayland/Clutter/pointer types.
- **Integration role:** Shared API for gesture manager.
- **Risks:** Minimal.
- **Study notes:** Ensure caller passes correct gestures global resource version.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-gesture-swipe.c`
- **Purpose:** Implements swipe gesture protocol stream (begin/update/end/cancel).
- **Key symbols/config:** delta forwarding and active gesture bookkeeping.
- **Dependencies:** pointer focus client APIs, Clutter swipe events, gesture protocol.
- **Integration role:** Per-client swipe delivery under `zwp_pointer_gestures_v1`.
- **Risks:** Same phase/cancel correctness concerns as pinch/hold.
- **Study notes:** Confirm cancellation is emitted on compositor gesture interruption paths.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-gesture-swipe.h`
- **Purpose:** Declares swipe gesture handlers/resource creation/cancel API.
- **Key symbols/config:** three exported functions.
- **Dependencies:** Clutter + Wayland types.
- **Integration role:** Used by pointer gestures manager and pointer state cleanup.
- **Risks:** Minimal.
- **Study notes:** Keep parity with pinch/hold APIs for maintenance consistency.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-gestures.c`
- **Purpose:** Registers `zwp_pointer_gestures_v1` global and dispatches creation of swipe/pinch/hold gesture resources.
- **Key symbols/config:** `pointer_gestures_interface`, `meta_wayland_pointer_gestures_init()`, protocol version `META_ZWP_POINTER_GESTURES_V1_VERSION`.
- **Dependencies:** per-gesture modules, compositor Wayland display, protocol header.
- **Integration role:** Entry point that wires client `get_swipe/get_pinch/get_hold` requests to underlying modules.
- **Risks:** Light wrapper; correctness depends on downstream modules.
- **Study notes:** Confirm version compatibility expectations for hold (added later in protocol history).

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-gestures.h`
- **Purpose:** Declares pointer gestures global initialization.
- **Key symbols/config:** `meta_wayland_pointer_gestures_init()`.
- **Dependencies:** compositor types.
- **Integration role:** Startup hook.
- **Risks:** No explicit failure path; `wl_global_create` return not checked here.
- **Study notes:** Compare with other init modules that fail hard vs soft.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-warp.c`
- **Purpose:** Implements custom `wp_pointer_warp_v1` protocol allowing explicit pointer warp under strict checks.
- **Key symbols/config:** `MetaWaylandPointerWarp` (seat + resource list), `pointer_warp_perform()` validates `meta_wayland_pointer_can_warp()`, surface actor bounds, then warps via `clutter_seat_warp_pointer()`.
- **Dependencies:** seat/pointer/surface actor APIs, transform mapping, custom protocol header/version `META_WP_POINTER_WARP_VERSION`.
- **Integration role:** Optional extension for clients needing compositor-mediated cursor repositioning.
- **Risks:** Security-sensitive (serial/focus checks are critical); destroy path only manipulates list head and may rely on external lifecycle for global/resource cleanup.
- **Study notes:** Audit allocation/teardown ownership for global and per-client resources; verify `meta_wayland_pointer_can_warp()` policy.

## `sources/desktop/mutter/src/wayland/meta-wayland-pointer-warp.h`
- **Purpose:** Declares opaque pointer-warp manager lifecycle.
- **Key symbols/config:** `meta_wayland_pointer_warp_new()`, `meta_wayland_pointer_warp_destroy()`.
- **Dependencies:** seat type and Wayland headers.
- **Integration role:** Seat-owned extension object API.
- **Risks:** Opaque type hides cleanup details; caller must ensure destruction ordering.
- **Study notes:** Locate seat/compositor shutdown path that invokes destroy.

