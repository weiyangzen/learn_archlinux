# Research: sources/desktop/xdg-desktop-portal-gnome/src/screencastgeometrycontainer.h

Source group: `group-017663-fd37e13630a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-gnome/src/inputcapture.c`
- **Purpose:** Implements GNOME’s InputCapture portal backend (session lifecycle, consent flow, runtime control, and D-Bus signal forwarding).
- **Important symbols/configuration:** `InputCaptureSession` (`Session` subclass), `BarrierInfo`, `InputCaptureDialogHandle`, portal handlers (`handle_create_session`, `handle_enable/disable`, `handle_get_zones`, `handle_set_pointer_barriers`, `handle_connect_to_eis`), capability mask (`INPUT_CAPTURE_CAPABILITY_*`).
- **Dependencies & integration role:** Uses `GnomeInputCapture`/`GnomeInputCaptureSession`, `Request`, `Session`, GTK dialog (`input_capture_dialog_new`), and generated `XdpImplInputCapture` skeleton; translates Mutter/gnome-input-capture events into portal signals (`Activated`, `Deactivated`, `ZonesChanged`, `Disabled`).
- **Risks:** Heavy global singleton state (`impl`, `impl_connection`, `gnome_input_capture`); several operations trust session handle lookup only; barrier mapping relies on runtime correspondence and hard-fails (`g_return_if_fail`) on mismatch.
- **Study notes:** Trace with `gnomeinputcapture.c` and `session.c` to verify close/export ordering and peer/session authorization semantics.

## `sources/desktop/xdg-desktop-portal-gnome/src/inputcapture.h`
- **Purpose:** Public minimal API/types for input capture module init and zone representation.
- **Important symbols/configuration:** `InputCaptureZone` (`width/height/x/y`), `G_DEFINE_AUTOPTR_CLEANUP_FUNC`, `input_capture_init`.
- **Dependencies & integration role:** Consumed by backend/session code and GNOME input-capture bridge.
- **Risks:** Header is intentionally thin; no validation helpers for zone data.
- **Study notes:** Cross-check where `InputCaptureZone` ownership is transferred (`g_autolist(InputCaptureZone)` call sites).

## `sources/desktop/xdg-desktop-portal-gnome/src/inputcapturedialog.c`
- **Purpose:** Consent dialog logic for input capture permission.
- **Important symbols/configuration:** `InputCaptureDialog` template bindings, custom `"done"` signal, `set_app_id`, accept-button gating via switch state.
- **Dependencies & integration role:** GTK4 + libadwaita UI template, `g_desktop_app_info_new` for app display name; called by `inputcapture.c` before creating backend session.
- **Risks:** App-name fallback path assigns heap string to `const gchar *display_name` without free (small leak); callback parameter types are broader than widget-specific signal source.
- **Study notes:** Review i18n copy and a11y labels in `.ui` alongside this code.

## `sources/desktop/xdg-desktop-portal-gnome/src/inputcapturedialog.h`
- **Purpose:** Type declaration and constructor for input capture consent window.
- **Important symbols/configuration:** `INPUT_CAPTURE_TYPE_DIALOG`, `G_DECLARE_FINAL_TYPE`, `input_capture_dialog_new`.
- **Dependencies & integration role:** Imported by portal handler (`inputcapture.c`) to instantiate dialog.
- **Risks:** None beyond standard GTK type wiring.
- **Study notes:** Keep synchronized with template child IDs/signals in `.ui`.

## `sources/desktop/xdg-desktop-portal-gnome/src/inputcapturedialog.ui`
- **Purpose:** Visual structure for input-capture consent dialog.
- **Important symbols/configuration:** Header buttons (`_Cancel`, `_Share`), `GtkSwitch` (`allow_input_capture_switch`), `AdwActionRow`, initial `accept_button` sensitivity `0`.
- **Dependencies & integration role:** Loaded by `inputcapturedialog.c` template API; drives signal callbacks and permission UX.
- **Risks:** Uses `AdwActionRow` while `<requires>` only lists GTK; runtime still depends on libadwaita availability.
- **Study notes:** Confirm mnemonic/underline behavior and switch-row activation flow in accessibility testing.

## `sources/desktop/xdg-desktop-portal-gnome/src/lockdown.c`
- **Purpose:** Exposes system lockdown/privacy policy values through portal D-Bus properties.
- **Important symbols/configuration:** `lockdown_init`, static `GSettings` objects (`org.gnome.desktop.lockdown`, `org.gnome.system.location`, `org.gnome.desktop.privacy`), `g_settings_bind` mappings.
- **Dependencies & integration role:** Bridges GNOME settings schemas into `XdpImplLockdown` skeleton properties at portal object path.
- **Risks:** Assumes privacy schema lookup succeeded before key checks; minimal failure handling around settings schema availability.
- **Study notes:** Verify behavior across GNOME schema versions (keys gated by `g_settings_schema_has_key`).

## `sources/desktop/xdg-desktop-portal-gnome/src/lockdown.h`
- **Purpose:** Declares lockdown module initialization entrypoint.
- **Important symbols/configuration:** `lockdown_init`.
- **Dependencies & integration role:** Called by main service startup to register portal interface.
- **Risks:** None in header itself.
- **Study notes:** N/A.

## `sources/desktop/xdg-desktop-portal-gnome/src/meson.build`
- **Purpose:** Build orchestration for `xdg-desktop-portal-gnome` binary, generated D-Bus sources, resources, dependencies, install hooks.
- **Important symbols/configuration:** `gnome.gdbus_codegen` for portal and shell interfaces; `gnome.compile_resources`; dependency floors (`glib >=2.76`, `libadwaita >=1.7.alpha`, `xdg-desktop-portal >=1.19.1`); full source list includes all portal modules.
- **Dependencies & integration role:** Central integration point joining generated DBus bindings + module implementations into installable `libexec` portal backend.
- **Risks:** Tight dependency minimums can constrain distro backports; generated interface drift is a compatibility hotspot.
- **Study notes:** Regeneration inputs are in `data/*.xml`; inspect when interface behavior changes.

## `sources/desktop/xdg-desktop-portal-gnome/src/notification.c`
- **Purpose:** Implements portal Notification backend by forwarding add/remove to GNOME Shell notifications service and relaying action events.
- **Important symbols/configuration:** `gtk_notifications` proxy (`org.gtk.Notifications`), handlers `handle_add_notification`, `handle_remove_notification`, `handle_action_invoked`, helper `app_path_for_id`.
- **Dependencies & integration role:** Connects `XdpImplNotification` API to shell notifications; also invokes `org.freedesktop.Application.Activate` with activation token propagation.
- **Risks:** Limited error recovery if proxy creation fails; action handling assumes app bus/object path can be derived from `app_id`.
- **Study notes:** Verify token propagation compatibility for GTK<4.10 and Qt paths.

## `sources/desktop/xdg-desktop-portal-gnome/src/notification.h`
- **Purpose:** Notification module init declaration.
- **Important symbols/configuration:** `notification_init`.
- **Dependencies & integration role:** Startup registration hook.
- **Risks:** None in header.
- **Study notes:** N/A.

## `sources/desktop/xdg-desktop-portal-gnome/src/print.c`
- **Purpose:** Implements Print portal (`PreparePrint` and `Print`) including dialog UX, deferred token flow, print preview launching, and FD-based document handling.
- **Important symbols/configuration:** `PrintParams` cache with 300s timeout token; `PrintDialogHandle`; capability derivation (`print_capabilities_from_options`); preview discovery (`can_preview`, `launch_preview`); core `print_file`.
- **Dependencies & integration role:** GTK Unix print dialog/job APIs, `Request` lifecycle, external-parent windowing via `libgxdp`, optional Flatpak/Papers/Evince previewers.
- **Risks:** Complex FD/tempfile lifecycle; shelling out to external preview commands; weak validation around token replay semantics across callers.
- **Study notes:** Step through `prepare-print` token path and cleanup (`print_params_free`) to ensure no stale entries or double-removal edge cases.

## `sources/desktop/xdg-desktop-portal-gnome/src/print.h`
- **Purpose:** Declares print module initialization.
- **Important symbols/configuration:** `print_init`.
- **Dependencies & integration role:** Service startup registration.
- **Risks:** None in header.
- **Study notes:** N/A.

## `sources/desktop/xdg-desktop-portal-gnome/src/remotedesktop.c`
- **Purpose:** RemoteDesktop portal backend: creates Mutter remote-desktop sessions, handles device/source selection, start/restore, input event forwarding, clipboard/EIS integration.
- **Important symbols/configuration:** `RemoteDesktopSession` (`Session` subclass) with selection/shared/clipboard/persist state; restore format constants; many `handle_notify_*` methods; `start_session`, `restore_from_data`, `serialize_session_as_restore_data`.
- **Dependencies & integration role:** Strong coupling to `org.gnome.Mutter.RemoteDesktop` proxy/session, `GnomeScreenCast` for stream selection, dialog module, request/session framework, clipboard bridge signals.
- **Risks:** Multiple notify handlers dereference session without null checks after lookup; start error path uses unusual variant init type string; high lifecycle complexity around `start_invocation`, dialog close, and session stop.
- **Study notes:** Validate invariants across `select-devices` -> `select-sources` (via screencast portal) -> `start`; confirm restore-data compatibility and clipboard signal disconnection paths.

## `sources/desktop/xdg-desktop-portal-gnome/src/remotedesktop.h`
- **Purpose:** Public types/APIs for remote desktop session integration.
- **Important symbols/configuration:** `RemoteDesktopDeviceType`, `RemoteDesktopPersistMode`, helpers (`is_remote_desktop_session`, clipboard/source selection methods, mutter proxy accessor), `remote_desktop_init`.
- **Dependencies & integration role:** Shared by `screencast.c`, dialog, clipboard and session control code.
- **Risks:** Enum bitmasks are security-sensitive capability surfaces.
- **Study notes:** Keep enum values aligned with portal DBus contract and mutter mapping.

## `sources/desktop/xdg-desktop-portal-gnome/src/remotedesktopdialog.c`
- **Purpose:** UI controller for remote desktop consent/selection (interaction, optional screencast sources, clipboard, persistence).
- **Important symbols/configuration:** `RemoteDesktopDialog` fields, `"done"` signal carrying response/device types/streams/clipboard/persist, `update_button_sensitivity`.
- **Dependencies & integration role:** Embeds `ScreenCastWidget`, consumed by `remotedesktop.c` during `Start`.
- **Risks:** Acceptance criteria combine two selection dimensions; incorrect defaults could grant broader-than-expected access if not validated upstream.
- **Study notes:** Compare with portal policy expectations for “interaction-only” vs “screen+interaction” cases.

## `sources/desktop/xdg-desktop-portal-gnome/src/remotedesktopdialog.h`
- **Purpose:** Type and constructor declaration for remote desktop dialog.
- **Important symbols/configuration:** `REMOTE_DESKTOP_TYPE_DIALOG`, `remote_desktop_dialog_new(...)`.
- **Dependencies & integration role:** Instantiated by `remotedesktop.c`.
- **Risks:** Constructor argument contract is dense (device/source/clipboard/persist).
- **Study notes:** Keep signature synced with callsites when adding dialog options.

## `sources/desktop/xdg-desktop-portal-gnome/src/remotedesktopdialog.ui`
- **Purpose:** Declarative remote desktop consent UI.
- **Important symbols/configuration:** Interaction and clipboard `AdwSwitchRow`s, optional persist checkbox, embedded `ScreenCastWidget`, disabled-by-default share button.
- **Dependencies & integration role:** Template bound in `remotedesktopdialog.c`; supports combined remote control + stream selection UX.
- **Risks:** Visibility/default state of clipboard/persist controls directly affects permission clarity.
- **Study notes:** Verify keyboard shortcut (`Escape`) and focus order for accessibility.

## `sources/desktop/xdg-desktop-portal-gnome/src/request.c`
- **Purpose:** Implements generic portal request object lifecycle (`org.freedesktop.impl.portal.Request`).
- **Important symbols/configuration:** `Request` as `XdpImplRequestSkeleton`, `request_new`, `request_export`, `request_unexport`, `handle_close`.
- **Dependencies & integration role:** Shared utility used by many portal modules for cancellable dialog/action requests.
- **Risks:** Manual ref/export bookkeeping (`exported` + extra ref) is easy to misuse across modules.
- **Study notes:** Audit callsites for symmetric `request_export`/`request_unexport`.

## `sources/desktop/xdg-desktop-portal-gnome/src/request.h`
- **Purpose:** Struct/API declaration for request helper object.
- **Important symbols/configuration:** `Request` fields (`exported`, `sender`, `app_id`, `id`), autoptr cleanup, export/unexport APIs.
- **Dependencies & integration role:** Foundation header for dialog-driven portals.
- **Risks:** Public struct exposure allows direct field access; invariants are convention-based.
- **Study notes:** If refactoring, consider encapsulating exported state.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencast.c`
- **Purpose:** ScreenCast portal backend: session creation, source selection, start flow, signal bridging, restore-data persistence.
- **Important symbols/configuration:** `ScreenCastSession`, restore constants (`RESTORE_VARIANT_TYPE`), stream serialization/restoration helpers, handlers `handle_create_session/select_sources/start`.
- **Dependencies & integration role:** Uses `GnomeScreenCast`, `ScreenCastDialog`, `ScreenCastWidget`, `DisplayStateTracker`, `ShellIntrospect`, and `Session`/`Request` framework.
- **Risks:** `handle_select_sources` mixes screencast and remote-desktop session paths; later cast/write to `ScreenCastSession` after accepting remote-desktop session is structurally risky and should be reviewed.
- **Study notes:** Validate cross-portal contract where RemoteDesktop reuses `SelectSources`; inspect close handling for `dialog_handle` and `start_invocation`.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencast.h`
- **Purpose:** Shared screencast enums/types/helpers for source selection, cursor mode, persistence, and stream restore structures.
- **Important symbols/configuration:** `ScreenCastSourceType` flags, `ScreenCastSelection`, `ScreenCastStreamInfo`, `SCREEN_CAST_STREAMS_VARIANT_TYPE`, restore helper declarations.
- **Dependencies & integration role:** Consumed by screencast, remote desktop, and widget/dialog modules.
- **Risks:** Variant type strings and enum values are wire-format critical.
- **Study notes:** Keep serialization/deserialization code and constants strictly in sync.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastdialog.c`
- **Purpose:** Dialog controller for screen-sharing consent and stream selection.
- **Important symbols/configuration:** `"done"` signal carrying `(response, persist_mode, streams)`, selection-sensitive accept-button enabling, close-request override.
- **Dependencies & integration role:** Wraps `ScreenCastWidget`; invoked by `screencast.c` when start cannot be auto-restored.
- **Risks:** Response path is simple but relies on widget emitting reliable selection state.
- **Study notes:** Cross-check persist-mode behavior with portal `persist_mode` negotiation logic.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastdialog.h`
- **Purpose:** Type/constructor declaration for screencast dialog.
- **Important symbols/configuration:** `SCREEN_CAST_TYPE_DIALOG`, `screen_cast_dialog_new`.
- **Dependencies & integration role:** Used by screencast backend start flow.
- **Risks:** None in header.
- **Study notes:** N/A.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastdialog.ui`
- **Purpose:** UI template for screen-share dialog shell.
- **Important symbols/configuration:** Header buttons, `ScreenCastWidget` content, `Escape` shortcut, fixed-ish default size.
- **Dependencies & integration role:** Template bound to `ScreenCastDialog`; main user-facing prompt for source choice.
- **Risks:** Dialog ergonomics (size, scroll behavior) affect multi-monitor/window discoverability.
- **Study notes:** Verify behavior under very large window lists and HiDPI scaling.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastgeometrycontainer.c`
- **Purpose:** Custom GTK widget/layout manager that places children by fixed geometry and scales to fit container.
- **Important symbols/configuration:** `ScreenCastGeometryContainer`, geometry hash table, bounds cache, custom layout callbacks (`layout_measure`, `layout_allocate`), optional placement hint (`HINT_BOTTOM`).
- **Dependencies & integration role:** Used by `ScreenCastWidget` to render monitor topology/virtual monitor tile layout.
- **Risks:** Geometry assumptions (`width/height > 0`) enforced via asserts; extreme monitor layouts may stress sizing math.
- **Study notes:** Good target for focused tests: min-size negotiation, singular monitor centering, and hint positioning.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastgeometrycontainer.h`
- **Purpose:** Public API for custom geometry container widget.
- **Important symbols/configuration:** type declaration, add/remove APIs, child-count API, hint enum.
- **Dependencies & integration role:** Consumed primarily by screencast widget code and UI template.
- **Risks:** Caller must provide stable geometry values and explicit widget lifecycle coordination.
- **Study notes:** Validate external callers don’t pass zero-size rects (asserted).

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastwidget-dark.css`
- **Purpose:** Dark-scheme color tokens for monitor tiles.
- **Important symbols/configuration:** `@monitor_button_bg`, hover/active shades.
- **Dependencies & integration role:** Loaded dynamically by `ScreenCastWidget` via style-manager dark mode signal.
- **Risks:** Uses derived shades; contrast can drift with theme changes.
- **Study notes:** Run contrast/a11y checks under multiple GNOME themes.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastwidget-light.css`
- **Purpose:** Light-scheme color tokens for monitor tiles.
- **Important symbols/configuration:** Same token names as dark variant with light-biased shades.
- **Dependencies & integration role:** Runtime-swapped by `adjust_to_color_scheme`.
- **Risks:** Small shade deltas may be subtle for low-vision users.
- **Study notes:** Compare hover/active perceptibility with keyboard focus styles.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastwidget.c`
- **Purpose:** Core source-selection widget (monitor/window/virtual monitor selection, persistence toggle, dynamic window and monitor models).
- **Important symbols/configuration:** `ScreenCastWidget` state (`allow_multiple`, `source_types`, `persist_mode`), signal `has-selection-changed`, selection helpers, monitor-button geometry rendering, filtered shell-window list.
- **Dependencies & integration role:** Integrates `DisplayStateTracker`, `ShellIntrospect`, `ScreenCastGeometryContainer`, CSS resources, and dialog modules.
- **Risks:** Complex UI state machine (stack switching resets selection); selection is tracked partly via row data/visible check icons; relies on shell introspection freshness.
- **Study notes:** Test transitions: source-type switch, monitor hotplug, dark/light switch, single vs multi-select, and virtual monitor selection behavior.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastwidget.css`
- **Purpose:** Base styling for monitor/window selection presentation.
- **Important symbols/configuration:** `.monitor-selection-container`, `.monitor` states, `.window-selected`, geometry-container singular padding.
- **Dependencies & integration role:** Always loaded by widget `map`; color variables supplemented by dark/light token files.
- **Risks:** Fixed paddings/margins may be brittle under localization/scaling.
- **Study notes:** Validate with large font scaling and RTL.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastwidget.h`
- **Purpose:** Public widget API for configuring and extracting screencast selection.
- **Important symbols/configuration:** setters (`set_app_id`, `set_allow_multiple`, `set_source_types`, `set_persist_mode`), getters (`get_selected_streams`, `get_persist_mode`).
- **Dependencies & integration role:** Used by screencast and remote-desktop dialogs.
- **Risks:** Ownership expectations for returned `GPtrArray` must stay clear.
- **Study notes:** Review callers for correct free semantics of stream arrays.

## `sources/desktop/xdg-desktop-portal-gnome/src/screencastwidget.ui`
- **Purpose:** Template for compositing heading, persist checkbox, source switcher, window list, and monitor topology view.
- **Important symbols/configuration:** `AdwInlineViewSwitcher` + `AdwViewStack`, `ScreenCastGeometryContainer` and `GtkListBox` IDs expected by code bindings.
- **Dependencies & integration role:** Drives structure bound in `screencastwidget.c`.
- **Risks:** Empty `<child>` node and tight coupling to code IDs can cause fragile template edits.
- **Study notes:** Keep template IDs synchronized with `gtk_widget_class_bind_template_child` list.

## `sources/desktop/xdg-desktop-portal-gnome/src/screenshot.c`
- **Purpose:** Screenshot portal backend for capture and color picking, supporting interactive shell path and custom dialog path.
- **Important symbols/configuration:** `ScreenshotDialogHandle`, handlers `handle_screenshot`/`handle_pick_color`, async callbacks for shell methods, response packing (`uri` or `(ddd)` color).
- **Dependencies & integration role:** Uses `OrgGnomeShellScreenshot` proxy, `Request` lifecycle, `screenshotdialog` UI, and portal skeleton `XdpImplScreenshot`.
- **Risks:** Shared `handle_close` always completes `Screenshot` method even for `PickColor` requests (worth verifying protocol correctness); async/error paths are numerous.
- **Study notes:** Validate cancellation semantics for both interactive screenshot and pick-color flows, including request close race.

## `sources/desktop/xdg-desktop-portal-gnome/src/screenshot.h`
- **Purpose:** Screenshot module init declaration.
- **Important symbols/configuration:** `screenshot_init`.
- **Dependencies & integration role:** Startup hook for portal registration.
- **Risks:** None in header.
- **Study notes:** N/A.

