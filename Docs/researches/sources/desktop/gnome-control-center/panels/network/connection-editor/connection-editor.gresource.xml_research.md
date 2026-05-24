# Research: sources/desktop/gnome-control-center/panels/network/connection-editor/connection-editor.gresource.xml

Source group: `group-010056-ea1692f79c3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/8021x-security-page.blp`
- Purpose: Blueprint UI for the wired 802.1x security page container.
- Important symbols/configuration: `template $CEPage8021xSecurity`, `enable_8021x_switch`, `security_label`, and an empty `box` slot for dynamic security widgets.
- Dependencies: GTK4 + libadwaita blueprint syntax.
- Integration role: Backing template loaded by `ce-page-8021x-security.c` via resource path `8021x-security-page.ui`.
- Risks: Fixed margins and two-column grid can be brittle on very small widths.
- Study notes: The `box` is intentionally empty in markup and populated at runtime with `NMAWs8021x`.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/bluetooth-page.blp`
- Purpose: Minimal Bluetooth identity page UI.
- Important symbols/configuration: `template $CEPageBluetooth`, single `name_entry` with mnemonic `_Name`.
- Dependencies: GTK4 blueprint.
- Integration role: Template for `CEPageBluetooth` class in `ce-page-bluetooth.c`.
- Risks: Only exposes connection name; no Bluetooth-specific advanced fields here.
- Study notes: This page is intentionally small because most Bluetooth config is elsewhere in NM profiles.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-ip-address-entry.c`
- Purpose: Custom `GtkEntry` subclass with IP validation and inline error styling.
- Important symbols/configuration: `CEIPAddressEntry`, `family` (`AF_INET`/`AF_INET6`), `ce_ip_address_entry_is_valid()`, focus-based accessibility announce.
- Dependencies: NetworkManager `nm_utils_ipaddr_valid`, GTK editable interface, `ui-helpers` error CSS helpers.
- Integration role: Reused by IPv4/IPv6 address and gateway rows in `ce-page-ip4.c` and `ce-page-ip6.c`.
- Risks: Empty text is treated as valid by design; `notify_id` field is cleared but never assigned in constructor.
- Study notes: Validation UX is split: immediate visual error on change, spoken error only on focus transitions.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-ip-address-entry.h`
- Purpose: Public API for the IP-address entry widget.
- Important symbols/configuration: `CE_TYPE_IP_ADDRESS_ENTRY`, constructor `ce_ip_address_entry_new(int family)`, `is_empty`, `is_valid`.
- Dependencies: GTK type system macros.
- Integration role: Used by IP page modules to enforce per-family validation.
- Risks: Callers must pass a correct address family or validation semantics break.
- Study notes: Header is intentionally small; all behavior is in `.c`.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-netmask-entry.c`
- Purpose: Custom `GtkEntry` for IPv4 netmask/prefix input and conversion.
- Important symbols/configuration: `parse_netmask()`, `ce_netmask_entry_is_valid()`, `ce_netmask_entry_get_prefix()`.
- Dependencies: `inet_pton`, NetworkManager `nm_utils_ip4_netmask_to_prefix`, GTK editable hooks, `ui-helpers`.
- Integration role: Used in IPv4 address/route editors to normalize netmask input into prefix length.
- Risks: Accepts both dotted masks and numeric prefixes; ambiguous/invalid netmasks depend on NM conversion behavior.
- Study notes: Like IP entry, empty input is allowed and validity announcements are focus-triggered.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-netmask-entry.h`
- Purpose: Public interface for the netmask entry widget.
- Important symbols/configuration: `CE_TYPE_NETMASK_ENTRY`, `new`, `is_empty`, `is_valid`, `get_prefix`.
- Dependencies: GTK type macros.
- Integration role: Consumed by IPv4 editor rows.
- Risks: `get_prefix()` assumes caller validated first; invalid text yields default `0`.
- Study notes: Prefix extraction API is key for converting UI text to NM route/address objects.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-8021x-security.c`
- Purpose: Implements wired 802.1x security tab with enable switch and dynamic auth widget.
- Important symbols/configuration: `CEPage8021xSecurity`, `enable_toggled`, `finish_setup`, `ce_page_8021x_security_validate`.
- Dependencies: libnma workspace widgets (`NMAWs8021x`), NM connection/settings APIs, CEPage interface.
- Integration role: Added for wired connections by `net-connection-editor.c`; reads/writes `NMSetting8021x`.
- Risks: Uses a temporary “wireless setting hack” to feed `nma_ws_fill_connection`; future libnma behavior changes could break this path.
- Study notes: On disable, it explicitly removes 802.1x setting from connection.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-8021x-security.h`
- Purpose: Type declaration for wired 802.1x page.
- Important symbols/configuration: `CE_TYPE_PAGE_8021X_SECURITY`, constructor taking `NMConnection*`.
- Dependencies: NetworkManager, GTK, libadwaita.
- Integration role: Factory entry point used by editor orchestration.
- Risks: None in header itself.
- Study notes: Class base is `AdwBin`, matching blueprint template.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-bluetooth.c`
- Purpose: Bluetooth identity page logic for connection name editing.
- Important symbols/configuration: `connect_bluetooth_page()`, `ce_page_bluetooth_validate()`.
- Dependencies: NM connection setting API, CEPage `changed` workflow.
- Integration role: Adds/validates `NM_SETTING_CONNECTION_ID` for Bluetooth profiles.
- Risks: Keeps raw `setting_connection` pointer from connection without extra ownership management.
- Study notes: Validation delegates to `nm_setting_verify()` after updating name.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-bluetooth.h`
- Purpose: Public type API for Bluetooth page.
- Important symbols/configuration: `CE_TYPE_PAGE_BLUETOOTH`, constructor signature.
- Dependencies: NetworkManager + GTK.
- Integration role: Used by page selection logic in editor.
- Risks: None in declaration.
- Study notes: Class derives directly from `GtkGrid`, unlike most `AdwBin` pages.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-details.c`
- Purpose: Read-mostly details page showing runtime link/network data plus profile toggles.
- Important symbols/configuration: `connect_details_page()`, `get_ap_security_string()`, `update_last_used()`, `all_user_changed()`, `update_restrict_data()`, `forget_cb()`.
- Dependencies: NetworkManager device/AP/IP config APIs, Adwaita dialogs, `panel-common` helpers (e.g., IPv6 formatter), editor callback `net_connection_editor_forget`.
- Integration role: Always first page in editor; mixes live device state with persistent profile flags (`autoconnect`, permissions, metered).
- Risks: Snapshot model only (no live rebind), “Today/Yesterday” is computed with UTC timestamps, and visibility logic is highly branchy.
- Study notes: Forget button label is connection-type-specific; VPN/WireGuard hide/adjust some toggles.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-details.h`
- Purpose: Declaration for details page object.
- Important symbols/configuration: constructor takes `NMConnection`, `NMDevice`, `NMAccessPoint`, `NetConnectionEditor`, `is_new_connection`.
- Dependencies: NM, GTK/Adw, editor header.
- Integration role: Bridges page with editor actions (notably “forget”).
- Risks: Strong coupling to editor type via constructor arg.
- Study notes: Constructor context explains why this page has both runtime and profile responsibilities.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-ethernet.c`
- Purpose: Ethernet identity/config page (name, device MAC, cloned MAC, MTU).
- Important symbols/configuration: `connect_ethernet_page()`, `mtu_output_cb()`, `ui_to_setting()`, `ce_page_ethernet_validate()`.
- Dependencies: NM wired/connection settings, CEPage helpers for MAC combo setup/validation.
- Integration role: Converts UI selections into `NMSettingWired` and `NMSettingConnection`.
- Risks: Validation relies on text parsing from combo entry child widgets; unusual combo state can bypass intended constraints.
- Study notes: MTU display maps default value to localized `"automatic"` text.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-ethernet.h`
- Purpose: Type declaration for Ethernet page.
- Important symbols/configuration: `CE_TYPE_PAGE_ETHERNET`, constructor with `NMConnection` + `NMClient`.
- Dependencies: NM + GTK/Adw.
- Integration role: Used by editor when connection type is wired.
- Risks: None in header.
- Study notes: `NMClient` is required to populate MAC candidate list from devices.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-ip4.c`
- Purpose: Full IPv4 method/address/DNS/routes editor with dynamic row lists.
- Important symbols/configuration: method action state (`ip4method`), `method_changed()`, row add/remove helpers, `ui_to_setting()`, DNS warning icon logic.
- Dependencies: NM IP config/address/route APIs, custom `CEIPAddressEntry`/`CENetmaskEntry`, GTK list rows and action groups.
- Integration role: Serializes UI into `NMSettingIP4Config`, including method, addresses, gateway, DNS, routes, auto flags, and DNS search domains.
- Risks: State accumulation is complex; a single `ret` flag controls many row parses, and first non-empty gateway assumption (`g_assert(default_gateway == NULL)`) is strict.
- Study notes: Always keeps a trailing empty “stub row” for address/route entry UX.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-ip4.h`
- Purpose: Public declaration for IPv4 page.
- Important symbols/configuration: `CE_TYPE_PAGE_IP4`, constructor.
- Dependencies: NM + Adwaita.
- Integration role: Instantiated for all supported connection types in editor.
- Risks: None in header.
- Study notes: IP4 page class is `AdwBin`, with behavior mostly action-driven in `.c`.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-ip6.c`
- Purpose: IPv6 equivalent of IPv4 editor, including extra methods (`automatic`, `dhcp`, `local`, `manual`, `shared`, `disabled`).
- Important symbols/configuration: action state `ip6method`, `ui_to_setting()`, prefix/metric parsing, DNS warning logic for auto modes.
- Dependencies: NM IPv6 settings/routes APIs, `CEIPAddressEntry`, GTK dynamic row lists.
- Integration role: Writes `NMSettingIP6Config` addresses/routes/DNS/search domains and policy toggles.
- Risks: Prefix/metric parsing is manual and error-prone; route/address validation paths are deep and easy to regress.
- Study notes: Uses plain `GtkEntry` for prefix fields, unlike IPv4 netmask custom widget.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-ip6.h`
- Purpose: Declaration for IPv6 page type and constructor.
- Important symbols/configuration: `CE_TYPE_PAGE_IP6`, `ce_page_ip6_new`.
- Dependencies: NM + Adwaita.
- Integration role: Added by editor alongside IPv4 page.
- Risks: None in declaration.
- Study notes: Matches `.c` action-group approach (`ip6page.*`).

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-security.c`
- Purpose: Wi‑Fi security page for selecting security mode and configuring corresponding auth widget.
- Important symbols/configuration: `get_default_type_for_security()`, combo model columns (`S_NAME_COLUMN`, `S_SEC_COLUMN`, `S_ADHOC_VALID_COLUMN`), `finish_setup()`, `ce_page_security_validate()`.
- Dependencies: NetworkManager security utils/types, libnma wireless security widgets (`NMAWs*`), CEPage signaling.
- Integration role: For Wi‑Fi profiles, this page populates/removes `NMSettingWirelessSecurity` and possibly `NMSetting8021x`.
- Risks: Device capability mask is hardcoded rather than queried from actual device; OWE path is handled manually as a workaround.
- Study notes: Ad-hoc compatibility is enforced by disabling incompatible rows and validating selected security against mode.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-security.h`
- Purpose: Type declaration for Wi‑Fi security page.
- Important symbols/configuration: `CE_TYPE_PAGE_SECURITY`, `ce_page_security_new`.
- Dependencies: NM + GTK/Adw.
- Integration role: Instantiated for Wi‑Fi connections in editor.
- Risks: None in header.
- Study notes: Security setting association is computed dynamically in `.c` based on selected/default mode.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-vpn.c`
- Purpose: VPN profile identity page plus plugin-provided editor embedding.
- Important symbols/configuration: `load_vpn_plugin()`, `vpn_gnome3ify_editor()`, `ce_page_vpn_validate()`.
- Dependencies: NM VPN editor plugin interfaces, `vpn-helpers`, CEPage.
- Integration role: Edits connection name and delegates protocol-specific fields to plugin editor widget.
- Risks: Plugin UI can fail to load (`failure_label` fallback); heterogeneous plugin widgets require recursive relabeling hack.
- Study notes: Validation short-circuits to name-only checks when plugin editor is unavailable.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-vpn.h`
- Purpose: Declaration for VPN page type.
- Important symbols/configuration: `CE_TYPE_PAGE_VPN`, constructor taking `NMConnection*`.
- Dependencies: NM + GTK.
- Integration role: Added for classic VPN connection types.
- Risks: None in header.
- Study notes: Base class is `GtkBox`, reflecting plugin-widget embedding needs.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-wifi.c`
- Purpose: Wi‑Fi identity page for SSID/BSSID/device MAC/cloned MAC editing.
- Important symbols/configuration: `connect_wifi_page()`, `ui_to_setting()`, `ce_page_wifi_class_validate()`.
- Dependencies: NM wireless setting APIs, CEPage MAC helper utilities.
- Integration role: Writes key identity fields in `NMSettingWireless` prior to security/IP validation.
- Risks: SSID is treated as UTF‑8 text bytes; binary/non-UTF8 SSID handling is limited in this UI path.
- Study notes: BSSID and MAC validation use shared MAC-address validator to prevent multicast/invalid patterns.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-wifi.h`
- Purpose: Public declaration for Wi‑Fi page type.
- Important symbols/configuration: `CE_TYPE_PAGE_WIFI`, constructor with connection/client.
- Dependencies: NM + GTK/Adw.
- Integration role: Constructed for wireless profiles.
- Risks: None in header.
- Study notes: Requires `NMClient` for runtime MAC candidate list.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-wireguard.c`
- Purpose: WireGuard editor for connection basics and peer list CRUD/configuration.
- Important symbols/configuration: `CEPageWireguard`, nested `WireguardPeer`, `ui_to_setting()`, `handle_peer_changed_cb()`, `handle_peer_add_cb()`, `ce_page_wireguard_validate()`.
- Dependencies: NM WireGuard setting/peer APIs, `nma-ui-utils` for secret flags UI integration, GTK popovers/list controls.
- Integration role: Provides first-party WireGuard editing when connection type is `wireguard`, bypassing generic VPN plugin model.
- Risks: `checkbutton_peer_routes` is populated but not written back in `ui_to_setting()`, and peer ownership/ref semantics are subtle (borrowed vs owned peer pointers).
- Study notes: Peer popover workflow supports unsaved peer rollback when closed without apply.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page-wireguard.h`
- Purpose: Declarations for WireGuard page and peer widget helpers.
- Important symbols/configuration: `CE_TYPE_PAGE_WIREGUARD`, `WIREGUARD_TYPE_PEER`, `peer_allowed_ips_to_str()`, peer-add constructor helpers.
- Dependencies: NM + GTK.
- Integration role: Exposes peer utility functions used across WireGuard implementation.
- Risks: Public helper surface is wider than typical page headers, increasing coupling.
- Study notes: Header indicates peer widgets are first-class GObject types, not just private structs.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page.c`
- Purpose: CEPage interface implementation and shared editor helper utilities.
- Important symbols/configuration: signals `changed`/`initialized`, `ce_page_complete_init()`, MAC combo helpers, address validation, cloned-MAC handling, default property helper, unique-name generator.
- Dependencies: GObject interface machinery, NetworkManager utils, GTK widgets, libc net headers.
- Integration role: Core glue used by every page and by editor initialization/secret-loading flow.
- Risks: Helper functions operate on raw widget children/text assumptions; malformed device data can propagate to UI helper paths.
- Study notes: `ce_page_complete_init()` centralizes secret fetch result handling and intentionally ignores “missing setting/no secrets” errors.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ce-page.h`
- Purpose: CEPage interface contract and shared utility declarations.
- Important symbols/configuration: virtuals `validate/get_title/get_security_setting`, helper function prototypes, `NameFormat` enum.
- Dependencies: GObject, NetworkManager, GTK.
- Integration role: Defines the minimal API all connection-editor tabs must implement.
- Risks: Interface has no lifecycle hooks besides signal-based initialization, so async init discipline is external.
- Study notes: `ce_page_complete_init()` signature shows page init is secret-aware by design.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/connection-editor.blp`
- Purpose: Top-level connection editor window layout.
- Important symbols/configuration: `NetConnectionEditor` template, toolbar/header with Cancel/Apply, `toplevel_stack` containing spinner/notebook/add-connection chooser.
- Dependencies: GTK4 + Adw blueprint.
- Integration role: Backing UI for `net-connection-editor.c`.
- Risks: Fixed `width-request`/`height-request` may constrain complex pages.
- Study notes: Spinner-first stack design aligns with async page initialization before notebook reveal.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/connection-editor.gresource.xml`
- Purpose: Registers all compiled `.ui` resources for the connection editor module.
- Important symbols/configuration: resource prefix `/org/gnome/control-center/network`, includes all page UIs and window UI.
- Dependencies: GLib GResource build pipeline.
- Integration role: Enables runtime `gtk_widget_class_set_template_from_resource()` lookups in page/editor classes.
- Risks: Missing file entry here causes runtime template load failure.
- Study notes: Matches `meson.build` blueprint compilation outputs.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/details-page.blp`
- Purpose: Blueprint for Details page visual structure.
- Important symbols/configuration: labels for strength/speed/security/IP/DNS/route/last-used, toggles (`auto_connect_check`, `all_user_check`, `restrict_data_check`), destructive `forget_button`.
- Dependencies: GTK4/Adw blueprint widgets and style classes.
- Integration role: Widgets are bound by name in `ce-page-details.c` and updated from runtime NM state.
- Risks: Placeholder default label text can mislead if runtime update paths fail.
- Study notes: Many labels are selectable, reflecting a copy-friendly diagnostics UX.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ethernet-page.blp`
- Purpose: Blueprint UI for Ethernet identity/advanced settings.
- Important symbols/configuration: `name_entry`, `mac_combo`, `cloned_mac_combo` (entry-capable), `mtu_spin` with `mtu_adjustment`.
- Dependencies: GTK4 + Adw.
- Integration role: Bound in `ce-page-ethernet.c` for data load/validate/save.
- Risks: Combo entry mode allows free-form text, making runtime validation mandatory.
- Study notes: MTU label text (“bytes”) visibility is controlled from code (`mtu_changed`).

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ip4-page.blp`
- Purpose: Blueprint for IPv4 method/address/DNS/routes UI.
- Important symbols/configuration: radio-style `CheckButton`s bound to action `ip4page.ip4method`, dynamic containers (`address_box`, `route_config_box`), auto DNS/routes switches, size groups.
- Dependencies: GTK4/Adw blueprint + action framework.
- Integration role: `ce-page-ip4.c` attaches dynamic row widgets and toggles sensitivity/visibility.
- Risks: Dense layout with many dynamic sections increases state-synchronization complexity.
- Study notes: Accessibility labels/descriptions are embedded for DNS fields and automatic switches.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/ip6-page.blp`
- Purpose: Blueprint for IPv6 settings page, parallel to IPv4.
- Important symbols/configuration: method actions `ip6page.ip6method`, address/prefix/gateway sections, auto DNS/routes controls, size groups.
- Dependencies: GTK4/Adw blueprint action system.
- Integration role: Used by `ce-page-ip6.c` for dynamic row management and setting serialization.
- Risks: Same dynamic complexity class as IPv4 page, with extra method permutations.
- Study notes: Includes explicit “Automatic, DHCP only” and “Shared to other devices” options.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/meson.build`
- Purpose: Build definition for connection-editor static library, UI compilation, and resource bundling.
- Important symbols/configuration: `ui_sources`, blueprint `custom_target`, `gnome.compile_resources`, `libconnection_editor` static library.
- Dependencies: Meson, blueprint compiler, GNOME resource tooling, module dependency set `deps`.
- Integration role: Produces compiled UI and C resources consumed by runtime classes.
- Risks: UI filename/resource path mismatches will break template loading at runtime.
- Study notes: `sources` explicitly includes page modules plus `net-connection-editor.c` and `vpn-helpers.c`.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/net-connection-editor.c`
- Purpose: Main controller window orchestrating page creation, async secret loading, validation, and apply/cancel/forget flows.
- Important symbols/configuration: `NetConnectionEditor` state fields, signals (`done`), page init pipeline (`add_page`, `page_initialized`, `ce_page_complete_init`), async apply callbacks, VPN-add chooser/fallback, CA-ignore GSettings helpers.
- Dependencies: CEPage modules, NetworkManager client/device/remote-connection APIs, Adwaita widgets/toasts, VPN helper/plugin APIs.
- Integration role: Central integration hub connecting all page modules to a single editable `NMConnection` clone and committing changes back.
- Risks: Many async branches (secrets, commit, reapply, deletion) make lifecycle/cancellation handling delicate; fallback path depends on external `nm-connection-editor`.
- Study notes: Validity is recomputed across all pages and gates Apply button; editor keeps original connection and staged clone to support safe transactional apply.

## `sources/desktop/gnome-control-center/panels/network/connection-editor/net-connection-editor.h`
- Purpose: Public API for constructing and driving the editor window.
- Important symbols/configuration: `net_connection_editor_new`, `net_connection_editor_set_title`, `net_connection_editor_forget`.
- Dependencies: NM + GTK/Adw declarations.
- Integration role: Entry point used by the network panel to launch profile editing.
- Risks: API is intentionally narrow; behavior customization is mostly internal.
- Study notes: Exposed `set_title` allows caller override of default context-derived title.

