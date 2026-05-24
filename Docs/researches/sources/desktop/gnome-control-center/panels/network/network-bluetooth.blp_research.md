# Research: sources/desktop/gnome-control-center/panels/network/network-bluetooth.blp

Source group: `group-010055-3e2c609f198f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/gnome-control-center/panels/network/net-device-wifi.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/net-device-wifi.c)
- **Purpose:** Main Wi‑Fi device UI/controller (`NetDeviceWifi`) for GNOME Control Center network panel: visible AP list, hotspot mode/details, saved networks, hidden network flow, and periodic scan orchestration.
- **Important symbols/config:** `NetDeviceWifi` fields (UI template children + NM objects), `PERIODIC_WIFI_SCAN_TIMEOUT=15`, `PROP_SCANNING`, scan loop (`request_scan`/`update_scanning`), hotspot flow (`start_hotspot`, `stop_shared_connection`), row sorters (`ap_sort`, `history_sort`), undo-forget toast pipeline.
- **Dependencies:** GTK4/Adwaita, `libnm` (`NMClient`, `NMDeviceWifi`, `NMConnection`…), Polkit permission check, local helpers (`panel-common`, `network-dialogs`, `cc-wifi-*`, `net-connection-editor`, hostname helpers).
- **Integration role:** Core per-device Wi‑Fi page widget instantiated by higher network panel code; consumes NM state/signals and drives panel parameters for 802.1x handoff.
- **Risks:** Async/state complexity (timeouts + cancellable + NM signal races); possible null-safety gap (`strcmp(key_mgmt, "wpa-psk")` without explicit null guard); deletion/undo relies on row visibility and deferred free-func behavior; per-signal string naming consistency (`show-qr-code` vs `show_qr_code`) is easy to regress.
- **Study notes:** Good place to trace end-to-end user actions: row activate -> connect/activate, hotspot dialog -> commit/add+activate, saved-network forget -> toast undo/commit-delete.

### [sources/desktop/gnome-control-center/panels/network/net-device-wifi.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/net-device-wifi.h)
- **Purpose:** Public API for `NetDeviceWifi` widget type.
- **Important symbols/config:** `NET_TYPE_DEVICE_WIFI`, ctor `net_device_wifi_new`, accessors (`get_device`, `get_header_widget`, `get_title_widget`), title setter, hotspot-off API.
- **Dependencies:** `NetworkManager.h`, `CcPanel` API, Adwaita `AdwBin` base via type declaration.
- **Integration role:** Used by panel composition code to embed/control Wi‑Fi UI.
- **Risks:** Thin API; behavior depends heavily on internal C implementation.
- **Study notes:** Entry point for locating callers when tracing panel assembly.

### [sources/desktop/gnome-control-center/panels/network/net-vpn.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/net-vpn.c)
- **Purpose:** `NetVpn` row widget to represent one VPN profile with on/off switch and options editor.
- **Important symbols/config:** `nm_device_refresh_vpn_ui`, `device_off_toggled`, `edit_connection`, `nm_is_wireguard_connection`; tracks `active_connection` and uses `updating_device` guard.
- **Dependencies:** GTK/Adwaita row template, `libnm`, shared `net-connection-editor`.
- **Integration role:** Reusable row likely inserted into VPN list in network panel.
- **Risks:** WireGuard state handling is special-cased but signal subscription is `notify::vpn-state`; non-VPN/non-WireGuard active connection types fall through as unhandled.
- **Study notes:** Refresh logic is UUID-based against `nm_client_get_active_connections`, so UUID correctness is central.

### [sources/desktop/gnome-control-center/panels/network/net-vpn.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/net-vpn.h)
- **Purpose:** Public type/API for VPN row component.
- **Important symbols/config:** `NET_TYPE_VPN`, `net_vpn_new`, `net_vpn_get_connection`, `nm_is_wireguard_connection`.
- **Dependencies:** GTK/Adwaita + `NetworkManager`.
- **Integration role:** Interface boundary for VPN UI embedding.
- **Risks:** Utility `nm_is_wireguard_connection` exposed publicly; callers may duplicate logic inconsistently.
- **Study notes:** Minimal header; behavior is implementation-driven.

### [sources/desktop/gnome-control-center/panels/network/network-bluetooth.blp](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/network-bluetooth.blp)
- **Purpose:** Blueprint template for Bluetooth network row (`NetDeviceBluetooth`) with active switch + options button.
- **Important symbols/config:** `device_off_switch`, `options_button`, callbacks `device_off_switch_changed_cb` / `options_button_clicked_cb`.
- **Dependencies:** GTK4 Blueprint, Adwaita `ActionRow`.
- **Integration role:** UI resource compiled into `network-bluetooth.ui`, loaded by corresponding C class.
- **Risks:** Title is `_('Wired')` in a Bluetooth template, likely copy/paste label bug.
- **Study notes:** Good quick check target for localization/UI consistency audits.

### [sources/desktop/gnome-control-center/panels/network/network-dialogs.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/network-dialogs.c)
- **Purpose:** Shared dialog/wizard flows for creating/connecting Wi‑Fi (including hidden and 802.1x) and mobile broadband (GSM/CDMA).
- **Important symbols/config:** `cc_network_panel_create_wifi_network`, `cc_network_panel_connect_to_hidden_network`, `cc_network_panel_connect_to_8021x_network`, `cc_network_panel_connect_to_3g_network`; closure structs for async lifetime; fuzzy connection matching; manual bootstrap of 802.1x settings.
- **Dependencies:** `libnm`, `nma-wifi-dialog`, `nma-mobile-wizard`, GTK.
- **Integration role:** Invoked by panel/device widgets (notably Wi‑Fi code) to offload credential and provisioning UX.
- **Risks:** Early-return wizard construction failure paths (`wizard == NULL`) can leak `MobileDialogClosure`; 802.1x bootstrap uses fixed defaults (`ttls`, `mschapv2`) that may not match enterprise environments.
- **Study notes:** Central handoff layer between panel widgets and NetworkManager add/activate APIs.

### [sources/desktop/gnome-control-center/panels/network/network-dialogs.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/network-dialogs.h)
- **Purpose:** Declarations for network dialog entry points.
- **Important symbols/config:** Four exported `cc_network_panel_*` connect/create functions.
- **Dependencies:** GTK + `NetworkManager`.
- **Integration role:** Cross-file contract used by device widgets/panel controller.
- **Risks:** No explicit error-reporting API; failures are warning-log driven.
- **Study notes:** Stable facade for UI-triggered connection workflows.

### [sources/desktop/gnome-control-center/panels/network/network-ethernet.blp](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/network-ethernet.blp)
- **Purpose:** Ethernet section template (`NetDeviceEthernet`) including add-profile action, connection list, and details row with enable switch/options.
- **Important symbols/config:** `connection_stack` with `connection_list` and `details_listbox`; callbacks `add_profile_button_clicked_cb`, `connection_list_row_activated_cb`, `device_off_switch_changed_cb`, `details_button_clicked_cb`.
- **Dependencies:** GTK4 Blueprint + Adwaita preferences widgets.
- **Integration role:** Resource-driven UI skeleton for Ethernet device class.
- **Risks:** UI logic depends on runtime switching between empty/list/detail states; callback mismatch will break interaction silently.
- **Study notes:** Accessibility labels are explicitly set for list boxes.

### [sources/desktop/gnome-control-center/panels/network/network-mobile.ui](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/network-mobile.ui)
- **Purpose:** Legacy GtkBuilder XML template for mobile broadband device details and controls.
- **Important symbols/config:** `mobile_connections_list_store`, `network_combo`, many status labels (`imei`, `provider`, `ipv4/6`, `dns`, route), `device_off_switch`, `options_button`.
- **Dependencies:** GTK UI XML (comment indicates GTK+3-era format).
- **Integration role:** Backing UI for `NetDeviceMobile` class (not included here), still packaged in resources.
- **Risks:** Mixed old/new UI stack (XML + Blueprint elsewhere) increases maintenance friction; some property naming appears inconsistent (`mnemonic_label` vs `mnemonic_widget`) and is worth verification.
- **Study notes:** Contains placeholder sample label values; runtime code must fully overwrite.

### [sources/desktop/gnome-control-center/panels/network/network-vpn.blp](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/network-vpn.blp)
- **Purpose:** Blueprint template for `NetVpn` row UI.
- **Important symbols/config:** `device_off_switch` bound to `device_off_toggled`, options button bound to `edit_connection`.
- **Dependencies:** GTK4 Blueprint + Adwaita.
- **Integration role:** Visual contract for `net-vpn.c` template child/callback bindings.
- **Risks:** Any callback signature drift in C will fail at runtime template binding.
- **Study notes:** Simple two-control suffix row; behavior complexity is entirely in C.

### [sources/desktop/gnome-control-center/panels/network/network-wifi.blp](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/network-wifi.blp)
- **Purpose:** Full Wi‑Fi panel template: AP list stack, hotspot details stack page, header/title widgets, control rows, saved-networks dialog with toast overlay.
- **Important symbols/config:** `stack` (`listbox_box` vs `hotspot_box`), `device_enable_row`, `saved_network_row`, `connect_hidden_row`, `hotspot_row`, `saved_networks_dialog`, `saved_networks_stack` pages.
- **Dependencies:** GTK4 Blueprint, Adwaita, custom `CcListRow`.
- **Integration role:** Template consumed by `NetDeviceWifi` C class via bound children/callbacks.
- **Risks:** UI state relies on exact stack page names (`saved-networks-page`, `no-saved-networks-page`); string mismatch breaks state transitions.
- **Study notes:** Declares most of the user-facing Wi‑Fi action entry points used in code.

### [sources/desktop/gnome-control-center/panels/network/network.gresource.xml](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/network.gresource.xml)
- **Purpose:** GResource manifest for network panel UI files and Wi‑Fi icon assets.
- **Important symbols/config:** Prefixes `/org/gnome/control-center/network` and `/org/gnome/Settings`; includes `network-*.ui`, `cc-*` dialogs, and symbolic SVGs.
- **Dependencies:** GLib resource compiler pipeline; build must generate `.ui` from `.blp` before packaging.
- **Integration role:** Runtime resource lookup backbone for `gtk_widget_class_set_template_from_resource`.
- **Risks:** Manifest drift (missing/renamed UI/icon files) causes runtime template load failures.
- **Study notes:** Canonical inventory of panel UI assets.

### [sources/desktop/gnome-control-center/panels/network/panel-common.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/panel-common.c)
- **Purpose:** Shared network-panel helpers for localized device status text, connection selection/filtering, and IPv6 address formatting.
- **Important symbols/config:** `panel_device_status_to_localized_string`, `net_device_get_find_connection`, `net_device_get_valid_connections`, `net_device_get_ip6_addresses`; state/reason translation tables.
- **Dependencies:** `libnm`, GLib i18n.
- **Integration role:** Utility layer used by Wi‑Fi/Ethernet/mobile/VPN code for consistent status and connection heuristics.
- **Risks:** Connection resolution heuristic may pick wrong profile in multi-profile scenarios (single-or-MAC match fallback); reason mapping is selective and can lag new NM reasons.
- **Study notes:** Good reference for user-visible status semantics and why some failures show detailed reason text.

### [sources/desktop/gnome-control-center/panels/network/panel-common.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/panel-common.h)
- **Purpose:** Public declarations for common network helper utilities.
- **Important symbols/config:** Exposes status, connection-finding/filtering, IPv6-string helpers.
- **Dependencies:** `NetworkManager.h`.
- **Integration role:** Shared include across panel modules.
- **Risks:** API is low-level and NM-centric; callers must manage ownership conventions correctly.
- **Study notes:** Keep aligned with implementation if helper semantics evolve.

### [sources/desktop/gnome-control-center/panels/network/ui-helpers.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/ui-helpers.c)
- **Purpose:** Generic widget validation-state helpers.
- **Important symbols/config:** `widget_set_error`, `widget_unset_error`; toggles CSS class `error`, accessibility invalid state, and entry error icon.
- **Dependencies:** GTK accessibility and entry APIs.
- **Integration role:** Reusable UI feedback primitive for forms/dialogs in network panel.
- **Risks:** Assumes theme has meaningful `error` styling; overuse could produce noisy UX.
- **Study notes:** Accessibility update calls are a positive pattern to replicate.

### [sources/desktop/gnome-control-center/panels/network/ui-helpers.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/network/ui-helpers.h)
- **Purpose:** Header for UI error-state helper functions.
- **Important symbols/config:** `widget_set_error`, `widget_unset_error`.
- **Dependencies:** GTK.
- **Integration role:** Lightweight shared declaration.
- **Risks:** None beyond caller misuse on non-widget pointers (guarded at runtime).
- **Study notes:** Small but useful utility boundary for consistent validation visuals.

