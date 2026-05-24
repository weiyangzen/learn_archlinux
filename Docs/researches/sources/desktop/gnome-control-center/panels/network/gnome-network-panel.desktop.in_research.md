# Research: sources/desktop/gnome-control-center/panels/network/gnome-network-panel.desktop.in

Source group: `group-010054-fe3ed2f8fc71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-net-proxy-page.blp`
- **Purpose:** Blueprint UI for the Proxy subpage (`CcNetProxyPage`) inside Network settings.
- **Important symbols/config:** `enable_proxy_row` binds to `template.enabled`; `proxy_type_row` selects Automatic/Manual; `main_stack` switches between `automatic_view` and `manual_view`; Save/Cancel buttons shown only when `template.modified`.
- **Dependencies:** GTK4, libadwaita (`Adw.NavigationPage`, `Adw.Preferences*`, `Adw.ComboRow`, `Adw.SwitchRow`).
- **Integration role:** Declarative UI bound to C callbacks/properties in `cc-net-proxy-page.c`; surfaced from Network panel navigation.
- **Risks:** Row ordering in `proxy_type_row` is contract-sensitive (comment says C code must match); text-entry format for “Ignored Hosts” depends on C mapping.
- **Study notes:** Verify widget IDs/types align with template-child bindings in C, especially warning label and stack child mapping.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-net-proxy-page.c`
- **Purpose:** Implements proxy page behavior, GSettings binding, delayed apply/revert, and state text for summary row.
- **Important symbols/config:** `ProxyMode`/`RowValue`; properties `modified`, `state-text`, `enabled`; `g_settings_delay/apply/revert`; `get_ignore_hosts`/`set_ignore_hosts` mapping for `ignore-hosts`.
- **Dependencies:** GLib/GObject, GTK/libadwaita, `org.gnome.system.proxy` schema (+ child schemas `http/https/ftp/socks`).
- **Integration role:** Backend for proxy UI; exposes `state-text` consumed by `cc-network-panel.blp` proxy row secondary label.
- **Risks:** `state_text` points to translated string literals (safe) but not duplicated; `proxy_warning_label` is declared `GtkEntry *` though template is `Label` (type mismatch risk); split/join logic for ignored hosts is delimiter-sensitive.
- **Study notes:** Disabled mode is applied immediately (`set_enabled` calls save), while other edits stay unapplied until Save.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-net-proxy-page.h`
- **Purpose:** Public type/API for proxy page widget.
- **Important symbols/config:** `CC_TYPE_NET_PROXY_PAGE`; getters/setters for `enabled`, dirty-state helpers, save/cancel methods.
- **Dependencies:** libadwaita (`AdwNavigationPage` base).
- **Integration role:** Used by network panel and template type ensuring.
- **Risks:** API expects caller to respect delayed-apply semantics.
- **Study notes:** Minimal interface; behavior details live entirely in `.c`.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-network-panel.blp`
- **Purpose:** Main “Network” panel UI (wired/mobile/bluetooth/vpn + proxy entry).
- **Important symbols/config:** `Adw.NavigationView` with root page and pushed `proxy_page`; `stack` pages `nm-error-page`/`network-page`; `proxy_row` binds `secondary-label` to `proxy_page.state-text`.
- **Dependencies:** GTK4, libadwaita, custom `CcListRow`, `CcNetProxyPage`.
- **Integration role:** Top-level layout and navigation target for `cc-network-panel.c`.
- **Risks:** Depends on `proxy_page` property notifications for live summary text.
- **Study notes:** Proxy is separate navigation page, not inline editor.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-network-panel.c`
- **Purpose:** Controller for Network panel device/vpn discovery, dynamic rows, and command-line operations.
- **Important symbols/config:** Device arrays (`bluetooth_devices`, `ethernet_devices`, `mobile_devices`, `vpns`), `nm_device_to_device` map, argv operations (`show-device`, `connect-3g`), `manager_running`, `panel_add_device`, `add_connection`.
- **Dependencies:** NetworkManager (`NMClient`, `NMDevice*`, `NMConnection`), ModemManager (`MMManager`), custom widgets (`NetDevice*`, `NetVpn`, proxy page).
- **Integration role:** Bridges NM/MM signals to UI sections and handles panel entrypoint parameters.
- **Risks:** Device/title refresh paths are signal-heavy; unsupported device types are silently ignored; behavior depends on NM/MM availability/version.
- **Study notes:** Reuses shared `NMClient` via `cc_object_storage`; proxy subpage type is ensured at class init.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-network-panel.h`
- **Purpose:** Declares `CcNetworkPanel` final type.
- **Important symbols/config:** `CC_TYPE_NETWORK_PANEL`, `G_DECLARE_FINAL_TYPE`.
- **Dependencies:** `CcPanel` base.
- **Integration role:** Panel registration/instantiation.
- **Risks:** None beyond standard panel lifecycle.
- **Study notes:** No public methods exposed.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-qr-code-dialog.blp`
- **Purpose:** Dialog UI for sharing Wi‑Fi via QR code.
- **Important symbols/config:** QR widget (`qr_code`), title label workaround, action rows for network name/password.
- **Dependencies:** GTK4, libadwaita, `GnomeQRGtk`.
- **Integration role:** Visual shell used by `cc-qr-code-dialog.c`.
- **Risks:** Accessibility and selection workarounds rely on GTK behavior noted in comments.
- **Study notes:** Password row can be hidden from C if no password.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-qr-code-dialog.c`
- **Purpose:** Populates QR dialog from `NMConnection`, fetching secrets and generating QR payload.
- **Important symbols/config:** Construct-only `connection` property; `cc_qr_code_dialog_constructed`; uses `get_wifi_password` and `get_qr_string_for_connection`.
- **Dependencies:** NetworkManager secret APIs, `gnome-qr-gtk`, local `cc-qr-code` helpers.
- **Integration role:** Triggered from Wi‑Fi connection row “Share Network”.
- **Risks:** Secret retrieval/update failures abort population; assumes wireless setting/SSID exists.
- **Study notes:** Uses escaped markup for password subtitle to avoid auto-hyphenation.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-qr-code-dialog.h`
- **Purpose:** Public type/new-constructor for QR dialog.
- **Important symbols/config:** `cc_qr_code_dialog_new (NMConnection*)`.
- **Dependencies:** NetworkManager + libadwaita types.
- **Integration role:** Consumed by Wi‑Fi UI flow.
- **Risks:** Requires valid connection object at construction.
- **Study notes:** Connection is construct-only property.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-qr-code.c`
- **Purpose:** Utility functions for Wi‑Fi QR capability checks, password extraction, and ZXing-format payload generation.
- **Important symbols/config:** `escape_string`, `get_connection_security_type`, `is_qr_code_supported`, `get_qr_string_for_connection`.
- **Dependencies:** NetworkManager wireless/wireless-security settings.
- **Integration role:** Shared by QR dialog and hotspot QR rendering.
- **Risks:** Only supports `wpa-psk`/`sae` for secured networks; unsupported key-mgmt maps to `nopass`.
- **Study notes:** Escapes `\ ; , : "` per Wi‑Fi QR text format expectations.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-qr-code.h`
- **Purpose:** Declares QR helper APIs.
- **Important symbols/config:** `get_qr_string_for_connection`, `is_qr_code_supported`, `get_wifi_password`.
- **Dependencies:** NetworkManager, GLib, GTK headers.
- **Integration role:** Cross-file helper contract.
- **Risks:** Callers must handle nullable returns.
- **Study notes:** Pure utility surface, no object type.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-connection-list.c`
- **Purpose:** Manages list of known Wi‑Fi connections and/or discovered AP-only rows, including live NM updates.
- **Important symbols/config:** Freeze/thaw (`freeze_count`), full rebuild path `update_connections`, AP grouping via `ap_ssid_cache` + `ssid_to_row`, emitted signals `configure/forget/show_qr_code/add-row/remove-row`.
- **Dependencies:** NMClient/NMDeviceWifi/NMAccessPoint, `CcWifiConnectionRow`, Adwaita `AdwBin`.
- **Integration role:** Core model-to-view adapter for per-device Wi‑Fi pages.
- **Risks:** Rebuild-heavy strategy can be chatty; SSID-based AP grouping is intentionally lossy; lifecycle depends on correct signal disconnect in clear/dispose.
- **Study notes:** Active AP/active connection special-cases work around NM filtering gaps.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-connection-list.h`
- **Purpose:** API for creating and controlling Wi‑Fi connection list widget.
- **Important symbols/config:** constructor flags (`hide_unavailable`, `show_aps`, `checkable`, `forgettable`, `activatable`), freeze/thaw, placeholder helpers.
- **Dependencies:** NetworkManager + libadwaita.
- **Integration role:** Used by Wi‑Fi device views.
- **Risks:** Caller misuse of freeze/thaw balance can stall updates.
- **Study notes:** Exposes underlying `GtkListBox` for external customization.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-connection-row.blp`
- **Purpose:** Row UI for one Wi‑Fi entry (known connection or AP group).
- **Important symbols/config:** Prefix icons/checkbutton; suffix spinner + QR/options/forget buttons with bound callbacks.
- **Dependencies:** GTK4, libadwaita.
- **Integration role:** Template for `CcWifiConnectionRow` behavior in C.
- **Risks:** Button visibility/semantics entirely controlled in `update_ui`.
- **Study notes:** QR action is first-class row affordance.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-connection-row.c`
- **Purpose:** Implements per-row state rendering, security/signal icon logic, and row actions.
- **Important symbols/config:** `get_access_point_security`, `get_connection_security`, `cc_wifi_connection_row_best_access_point`, `update_ui`, signals `configure/forget/show-qr-code`.
- **Dependencies:** NetworkManager, `cc-qr-code` helper, GTK/libadwaita.
- **Integration role:** Building block used by `CcWifiConnectionList`.
- **Risks:** `remove_access_point` uses `g_ptr_array_remove(self->aps, g_object_ref(ap))` (extra ref path is suspicious and worth auditing); title markup path assumes SSID retrieval succeeds for connection-backed rows.
- **Study notes:** QR button shown only when connection is active/known and `is_qr_code_supported()` is true.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-connection-row.h`
- **Purpose:** Public API for Wi‑Fi row object and helpers.
- **Important symbols/config:** constructors/getters, AP add/remove/lookup, `best_access_point`, `update`.
- **Dependencies:** NetworkManager + libadwaita.
- **Integration role:** Consumed mainly by `cc-wifi-connection-list.c`.
- **Risks:** Caller must manage AP membership coherently with NM events.
- **Study notes:** API supports both connection-backed and AP-only rows.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-hotspot-dialog.blp`
- **Purpose:** UI dialog to configure and confirm enabling Wi‑Fi hotspot.
- **Important symbols/config:** `name_entry`, `password_entry`, inline error labels, generate-password icon button, Turn On action.
- **Dependencies:** GTK4/libadwaita.
- **Integration role:** Backed by hotspot dialog controller in C.
- **Risks:** Validation UX depends on callback correctness; password left empty implies auto-generation path in C.
- **Study notes:** Accessibility error-message relations are explicitly wired.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-hotspot-dialog.c`
- **Purpose:** Validates hotspot inputs, loads existing settings/secrets, constructs/upgrades NM hotspot connection, emits `hotspot-enabled`.
- **Important symbols/config:** `get_random_wpa_key`, `hotspot_entry_changed_cb`, `hotspot_update_wireless_settings`, `hotspot_update_wireless_security_settings`, signal `hotspot-enabled`.
- **Dependencies:** NetworkManager, libmm-glib, UI helper error styling.
- **Integration role:** Used from Wi‑Fi panel/device flows to start hotspot setup.
- **Risks:** Random key generation is short (8 chars) though WPA-valid; async secrets handling must survive cancellation; `strlen` used for SSID byte-length check (UTF-8 byte vs glyph expectations).
- **Study notes:** Creates missing connection/IP settings (`type=802-11-wireless`, IPv4 `shared`) before enabling hotspot.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-hotspot-dialog.h`
- **Purpose:** Public hotspot dialog API.
- **Important symbols/config:** constructor; setters for hostname/device/connection; getter for resulting connection.
- **Dependencies:** NetworkManager + libadwaita.
- **Integration role:** Called by Wi‑Fi device/panel code before activation.
- **Risks:** `set_connection` requires wireless setting present (`g_return_if_fail`).
- **Study notes:** Dialog keeps mutable `NMConnection` object for caller to consume.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-panel.blp`
- **Purpose:** Main Wi‑Fi panel UI (device switcher, RFKill row, status stacks, hotspot QR state, visible network list).
- **Important symbols/config:** `main_stack` pages (`wifi-off`, `no-wifi-devices`, `airplane-mode`, `wifi-connections`, `nm-not-running`); per-device `stack`; hotspot stop dialog.
- **Dependencies:** GTK4, libadwaita, `GnomeQRGtk`.
- **Integration role:** Template for `CcWifiPanel`.
- **Risks:** Correct page selection depends on dynamic NM/rfkill signals.
- **Study notes:** Hotspot mode overlays QR card and suppresses regular list affordances.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-panel.c`
- **Purpose:** Controller for Wi‑Fi panel device lifecycle, panel visibility, rfkill integration, hotspot QR updates, and command-line ops.
- **Important symbols/config:** static init `cc_wifi_panel_static_init_func`; argv operations (`create-wifi`, `connect-hidden-wifi`, `connect-8021x-wifi`, `show-device`); `check_main_stack_page`; `sync_airplane_mode_switch`; `wifi_panel_update_qr_image_cb`.
- **Dependencies:** NetworkManager, gnome-settings-daemon rfkill D-Bus proxy, `NetDeviceWifi`, QR helpers, shell object storage/model.
- **Integration role:** End-to-end Wi‑Fi panel orchestration in GNOME Control Center.
- **Risks:** Depends on D-Bus rfkill service shape; spinner binding must be cleared when visible device removed (handled, but fragile area); hotspot QR secret retrieval can fail.
- **Study notes:** Reuses shared `NMClient`; updates panel discoverability based on whether any Wi‑Fi device exists.

## FILE: `sources/desktop/gnome-control-center/panels/network/cc-wifi-panel.h`
- **Purpose:** Declares Wi‑Fi panel type and static init hook.
- **Important symbols/config:** `cc_wifi_panel_static_init_func` for visibility monitoring setup.
- **Dependencies:** `CcPanel`.
- **Integration role:** Panel registration and startup plumbing.
- **Risks:** Static init must run to keep panel visibility in sync.
- **Study notes:** No additional public runtime API.

## FILE: `sources/desktop/gnome-control-center/panels/network/gnome-network-panel.desktop.in`
- **Purpose:** Desktop metadata entry for Network panel launcher/integration.
- **Important symbols/config:** `Exec=gnome-control-center network`, icon, categories, hidden-from-app-grid (`NoDisplay=true`), search keywords.
- **Dependencies:** Desktop entry/i18n merge at build/install.
- **Integration role:** Enables shell/discoverability of Network panel endpoint.
- **Risks:** Keyword quality affects settings search recall.
- **Study notes:** `OnlyShowIn=GNOME;Unity;` limits desktop environments.

## FILE: `sources/desktop/gnome-control-center/panels/network/gnome-wifi-panel.desktop.in`
- **Purpose:** Desktop metadata for Wi‑Fi-specific panel endpoint.
- **Important symbols/config:** `Exec=gnome-control-center wifi`, Wi‑Fi icon, keywords including Hotspot.
- **Dependencies:** Desktop entry infrastructure + translation merge.
- **Integration role:** Separate launch target for Wi‑Fi panel.
- **Risks:** Same discoverability/keyword maintenance concerns as network desktop file.
- **Study notes:** Also hidden (`NoDisplay=true`) and intended for shell settings integration.

## FILE: `sources/desktop/gnome-control-center/panels/network/meson.build`
- **Purpose:** Build definition for network panel module, UI compilation, resources, and static library assembly.
- **Important symbols/config:** `panel_names = [cappletname, 'wifi']`; Blueprint batch compile target; sources list; `gnome.compile_resources`; `network_panel_lib` + `network_panel_dep`.
- **Dependencies:** Meson, blueprint compiler, gmodule, polkit, NM deps, connection-editor subdir lib.
- **Integration role:** Produces compiled UI/resources and links all network panel components into control-center.
- **Risks:** UI filename/resource path mismatches break template loading at runtime.
- **Study notes:** Blueprint `.blp` files are generated into `.ui` and included as gresource dependencies.

## FILE: `sources/desktop/gnome-control-center/panels/network/net-device-bluetooth.c`
- **Purpose:** UI row for Bluetooth network device state and settings access.
- **Important symbols/config:** on/off switch mirrors NM device state; `device_off_switch_changed_cb` activates/deactivates connection; options opens `NetConnectionEditor`.
- **Dependencies:** NetworkManager, panel-common helpers, connection-editor.
- **Integration role:** Added by `CcNetworkPanel` into Bluetooth section list.
- **Risks:** Switch behavior assumes one relevant connection from `net_device_get_find_connection`.
- **Study notes:** Uses `updating_device` guard to avoid feedback loops when syncing state.

## FILE: `sources/desktop/gnome-control-center/panels/network/net-device-bluetooth.h`
- **Purpose:** Type/API for Bluetooth device row widget.
- **Important symbols/config:** constructor with `NMClient`/`NMDevice`; getter for backing device.
- **Dependencies:** NM, GTK, libadwaita.
- **Integration role:** Used by network panel device-management code.
- **Risks:** Minimal; lifecycle tied to parent panel.
- **Study notes:** Final type derives from `AdwActionRow`.

## FILE: `sources/desktop/gnome-control-center/panels/network/net-device-ethernet.c`
- **Purpose:** Ethernet device UI group with connection profiles, state switch, and detailed network info.
- **Important symbols/config:** `populate_ui`, `add_details`, `device_ethernet_refresh_ui`, profile add/edit paths, row activation to connect.
- **Dependencies:** NetworkManager, panel-common, connection-editor (`ce-page`, `net-connection-editor`).
- **Integration role:** Created per Ethernet/Infiniband device by `CcNetworkPanel`.
- **Risks:** UI rebuild on connection changes may be costly but simple; detail rendering assumes various NM config objects may be NULL.
- **Study notes:** Handles single-profile vs multi-profile layouts via `connection_stack`.

## FILE: `sources/desktop/gnome-control-center/panels/network/net-device-ethernet.h`
- **Purpose:** Type/API for ethernet device preferences group.
- **Important symbols/config:** constructor and `net_device_ethernet_get_device`.
- **Dependencies:** NM + GTK/libadwaita.
- **Integration role:** Interface used by network panel and title refresh logic.
- **Risks:** None notable.
- **Study notes:** Derives from `AdwPreferencesGroup`, matching grouped layout.

## FILE: `sources/desktop/gnome-control-center/panels/network/net-device-mobile.c`
- **Purpose:** Mobile broadband device UI and controls (status, operator, IMEI, IP/DNS/route, connection switching).
- **Important symbols/config:** combo model columns (`COLUMN_ID/TITLE`), MM integration paths (new + old interfaces), `nm_device_mobile_refresh_ui`, connection activation/deactivation callbacks.
- **Dependencies:** NetworkManager, ModemManager (`libmm-glib`), mobile provider DB (`nma-mobile-providers`), panel-common/network-dialogs.
- **Integration role:** Added by `CcNetworkPanel` for modem devices not delegated to cellular panel.
- **Risks:** `self->mm_object` is used for operator/equipment reads but not obviously assigned in `net_device_mobile_new` (likely bug); mixed old/new MM codepaths increase maintenance complexity.
- **Study notes:** Includes legacy D-Bus proxy logic for old ModemManager object paths.

## FILE: `sources/desktop/gnome-control-center/panels/network/net-device-mobile.h`
- **Purpose:** Type/API for mobile device widget.
- **Important symbols/config:** constructor with optional modem object; getters; title setter.
- **Dependencies:** NetworkManager, GTK.
- **Integration role:** Consumed by network panel and title disambiguation flow.
- **Risks:** Caller must pass modem object consistently for richer metadata.
- **Study notes:** Widget base is plain `GtkBox` rather than adwaita row/group.

