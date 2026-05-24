# Research: sources/base-system/networkmanager/src/nmtui/nmt-wireguard-peer-editor.c

Source group: `group-004152-ffad1f956541`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-mac-entry.c`
- **Purpose:** `NmtNewtEntry` subclass for MAC/hardware-address input with format filtering and validity checks.
- **Important symbols/configuration:** `NmtMacEntryPrivate` (`mac_length`, `mac_str_length`, `entry_type`); properties `mac-length`, `mac-address`, `entry-type`; `mac_filter()` and `mac_validator()`.
- **Dependencies:** GLib/GObject, `libnmt-newt`, Linux `ETH_ALEN`/`INFINIBAND_ALEN`, NetworkManager macros (`NM_CLONED_MAC_IS_SPECIAL`, `NM_IN_SET`).
- **Integration role:** Reused by multiple editor pages (wired/wifi/vlan/veth/bond) for normal and cloned MAC fields.
- **Risks & study notes:** Validator mutates text during validation and triggers rebuild (`FIXME` notes widget behavior issue); cloned-MAC special keywords are accepted conditionally by entry type.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-mac-entry.h`
- **Purpose:** Public API/type declarations for `NmtMacEntry`.
- **Important symbols/configuration:** `NmtMacEntryType` enum (`MAC`, `CLONED_ETHERNET`, `CLONED_WIFI`), type macros, `nmt_mac_entry_new()`.
- **Dependencies:** `nm-utils.h`, `libnmt-newt`.
- **Integration role:** Shared header for all pages needing MAC input widgets.
- **Risks & study notes:** Entry type drives validation semantics; callers must pass matching MAC length and type.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-mtu-entry.c`
- **Purpose:** Composite MTU widget (`entry + unit label`) with “default” behavior for zero/empty.
- **Important symbols/configuration:** Property `mtu`; `mtu_validator()`; transform `mtu_transform_to_text()`; numeric range `0..65535`.
- **Dependencies:** GLib binding API, `libnmt-newt`.
- **Integration role:** Reused by wired/wifi/ib/tunnel/veth/vlan/wireguard/loopback pages.
- **Risks & study notes:** Uses `atoi()` (non-strict parsing); validator clears `0` typed as text to represent default MTU.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-mtu-entry.h`
- **Purpose:** Type/API declarations for `NmtMtuEntry`.
- **Important symbols/configuration:** Type macros and `nmt_mtu_entry_new()`.
- **Dependencies:** `libnmt-newt`.
- **Integration role:** Include point for all MTU-capable page implementations.
- **Risks & study notes:** Property semantics are numeric, but UI is text-bound via binding transforms.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-bond-port.c`
- **Purpose:** Editor page for `NMSettingBondPort`.
- **Important symbols/configuration:** Single numeric field bound to `NM_SETTING_BOND_PORT_QUEUE_ID` (`0..63`).
- **Dependencies:** `NmtEditorPage`, `NMSettingBondPort`, `nm-libnm-core-utils` for ensure-setting helper.
- **Integration role:** Port-side configuration page for connections enslaved to a bond.
- **Risks & study notes:** Minimal surface area; validation mostly delegated to numeric entry widget and NM setting constraints.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-bond-port.h`
- **Purpose:** Type/API declarations for bond-port page.
- **Important symbols/configuration:** Type macros, `nmt_page_bond_port_new(NMConnection*)`.
- **Dependencies:** `nmt-editor-page-device.h` (even though class derives from `NmtEditorPage` in C file include chain).
- **Integration role:** Factory for constructing this specialized editor page.
- **Risks & study notes:** Keep connection object non-null and mutable before constructing page.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-bond.c`
- **Purpose:** Full bond controller page with ports list and bond option editing.
- **Important symbols/configuration:** `NmtPageBondPrivate`; monitoring mode enum; option sync functions (`bond_options_changed`, `_bond_add_option`, widget-changed handlers); option lists (`mode`, monitoring, ARP targets, “other options”).
- **Dependencies:** `NMSettingBond`, `NMSettingWired`, `NmtPortList`, `NmtList`, `NmtMacEntry`, NM bond utility helpers.
- **Integration role:** Central UI for bond connection behavior plus slave/port membership management.
- **Risks & study notes:** Complex bidirectional sync guarded by `priv->updating`; easy regression area for option precedence (MII vs ARP) and mode-specific UI sensitivity/visibility.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-bond.h`
- **Purpose:** Type/API declarations for bond page.
- **Important symbols/configuration:** Type macros, constructor with `NMConnection` and `NmtDeviceEntry`.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Instantiation entry for bond editor workflows.
- **Risks & study notes:** Page logic assumes both connection and device-entry are available.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-bridge-port.c`
- **Purpose:** Editor for bridge port settings.
- **Important symbols/configuration:** Binds `priority`, `path-cost`, and `hairpin-mode`.
- **Dependencies:** `NMSettingBridgePort`, editor grid/section widgets.
- **Integration role:** Port-specific options for bridge-member connections.
- **Risks & study notes:** Numeric ranges are enforced by entry widgets; no extra custom validation here.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-bridge-port.h`
- **Purpose:** Declarations for bridge-port page type.
- **Important symbols/configuration:** Type macros, `nmt_page_bridge_port_new()`.
- **Dependencies:** `nmt-editor-page.h`.
- **Integration role:** Public constructor for bridge-port editing.
- **Risks & study notes:** None beyond standard GObject lifecycle expectations.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-bridge.c`
- **Purpose:** Bridge controller editor (ports + STP/multicast/timers).
- **Important symbols/configuration:** `bridge_connection_type_filter`; bindings for `ageing-time`, `multicast-snooping`, `stp`, `priority`, `forward-delay`, `hello-time`, `max-age`, `group-forward-mask`.
- **Dependencies:** `NMSettingBridge`, `NmtPortList`, `NmtList` include.
- **Integration role:** Main page for bridge topology and bridge-level behavior.
- **Risks & study notes:** STP-sensitive field enabling relies on one-way `sensitive` binding to `STP`; saved hook recommits port list.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-bridge.h`
- **Purpose:** Bridge page declarations.
- **Important symbols/configuration:** Type macros and constructor signature.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Used by editor dispatcher when connection type is bridge.
- **Risks & study notes:** None specific.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-dsl.c`
- **Purpose:** DSL page composition (PPPoE credentials + reused Ethernet + PPP sections).
- **Important symbols/configuration:** `build_dsl_section()` binds PPPoE username/password/service; private refs to embedded ethernet/ppp pages.
- **Dependencies:** `NMSettingPppoe`, `nmt-page-ethernet`, `nmt-page-ppp`, `nmt-password-fields`.
- **Integration role:** Aggregates multiple subpages into one DSL editing flow.
- **Risks & study notes:** Manually reuses sections from child pages; ownership/finalize handling (`g_clear_object`) is important to avoid leaks.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-dsl.h`
- **Purpose:** DSL page declarations.
- **Important symbols/configuration:** Type macros, constructor API.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Entry point for DSL connection editing.
- **Risks & study notes:** None unique.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-ethernet.c`
- **Purpose:** Ethernet editor including cloned MAC, MTU, optional 802.1X.
- **Important symbols/configuration:** `checkbox_8021x_changed()` toggles presence of `NMSetting8021x`; binds device MAC, cloned MAC, MTU; initializes default EAP method (`TLS`) when creating temporary 802.1X setting.
- **Dependencies:** `NMSettingWired`, `NMSetting8021x`, `NmtMacEntry`, `NmtMtuEntry`, `nmt_8021x_fields`.
- **Integration role:** Base page reused directly and indirectly (e.g., DSL composition).
- **Risks & study notes:** Keeps a referenced 802.1X setting object even when not attached to connection; finalize properly clears it.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-ethernet.h`
- **Purpose:** Ethernet page declarations.
- **Important symbols/configuration:** Opaque struct typedefs, constructor API.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Public interface for ethernet editor page.
- **Risks & study notes:** Opaque struct limits external coupling; good API hygiene.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-infiniband.c`
- **Purpose:** InfiniBand editor for transport mode and MTU.
- **Important symbols/configuration:** Initializes default transport mode to `"datagram"` if unset; binds MAC to device-entry.
- **Dependencies:** `NMSettingInfiniband`, `NmtMtuEntry`.
- **Integration role:** Device-specific page for IB connections.
- **Risks & study notes:** Defaults are applied during construction, so creation order may affect perceived “user-set vs default” state.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-infiniband.h`
- **Purpose:** InfiniBand page declarations.
- **Important symbols/configuration:** Type macros and constructor.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Factory for IB page construction.
- **Risks & study notes:** None unique.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-ip-tunnel.c`
- **Purpose:** IP tunnel page with mode-specific key visibility and core tunnel parameters.
- **Important symbols/configuration:** `mode_changed()` toggles GRE key fields; `tunnel_mode[]` order must match `NM_IP_TUNNEL_MODE_*`; `add_offset()` maps enum (1-based) to popup index (0-based).
- **Dependencies:** `NMSettingIPTunnel`, `NmtDeviceEntry`, `NmtMtuEntry`, GLib closures for custom bindings.
- **Integration role:** Config UI for generic IP tunnel connection types.
- **Risks & study notes:** Enum/index offset binding is brittle if mode enum order changes; key fields are cleared when mode disables keys.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-ip-tunnel.h`
- **Purpose:** Declarations for IP tunnel page.
- **Important symbols/configuration:** Type macros, constructor with connection/device entry.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Public constructor used by type dispatch.
- **Risks & study notes:** None beyond normal object lifecycle.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-ip4.c`
- **Purpose:** IPv4 configuration page (method, addresses, gateway, DNS, routes, policy toggles).
- **Important symbols/configuration:** `ip4methods[]`; route summary transform; route editor launch; `may-fail` bound inverted to “Require IPv4”.
- **Dependencies:** `NMSettingIP4Config`, `nmt-list`, `nmt-ip-entry`, `nmt-route-editor`, `nm-editor-bindings`.
- **Integration role:** Standard L3 config page attached to many connection types.
- **Risks & study notes:** UI visibility/open-default heuristic depends on method and address count; route edits happen in modal dialog then copy back.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-ip4.h`
- **Purpose:** IPv4 page type declarations.
- **Important symbols/configuration:** Type macros + `nmt_page_ip4_new()`.
- **Dependencies:** `nmt-editor-page.h`.
- **Integration role:** Constructor for IPv4 section/page.
- **Risks & study notes:** None special.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-ip6.c`
- **Purpose:** IPv6 configuration page analogous to IPv4 with IPv6 methods.
- **Important symbols/configuration:** `ip6methods[]` includes `ignore`, `dhcp-only`, `disabled`; route summary transform and route editor; inverted binding for “Require IPv6”.
- **Dependencies:** `NMSettingIP6Config`, same widget/binding helpers as IPv4.
- **Integration role:** Standard IPv6 configuration UI.
- **Risks & study notes:** Very parallel to IPv4; maintenance should keep behavior consistent across both files.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-ip6.h`
- **Purpose:** IPv6 page declarations.
- **Important symbols/configuration:** Type macros + constructor.
- **Dependencies:** `nmt-editor-page.h`.
- **Integration role:** Entry point for IPv6 configuration page creation.
- **Risks & study notes:** None unique.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-loopback.c`
- **Purpose:** Loopback interface page (currently MTU-focused).
- **Important symbols/configuration:** Ensures `NMSettingLoopback`; binds `NM_SETTING_LOOPBACK_MTU` to `NmtMtuEntry`.
- **Dependencies:** `NMSettingLoopback`, `NmtMtuEntry`.
- **Integration role:** Newer device page for loopback connections.
- **Risks & study notes:** `NMT_PAGE_LOOPBACK_GET_PRIVATE` macro references `self` symbol and appears malformed/unused; worth cleanup to avoid future misuse.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-loopback.h`
- **Purpose:** Loopback page declarations.
- **Important symbols/configuration:** Type macros, constructor.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Public API for loopback editor page.
- **Risks & study notes:** None beyond keeping parity with C implementation.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-macsec.c`
- **Purpose:** MACsec page supporting PSK and EAP modes.
- **Important symbols/configuration:** `macsec_mode_changed()` toggles whether `NMSetting8021x` is attached; popup stacks for PSK (`CAK/CKN`) vs EAP (`nmt_8021x_fields_new`); validation mode popup.
- **Dependencies:** `NMSettingMacsec`, `NMSetting8021x`, `NmtDeviceEntry`, `NmtPasswordFields`, `nmt-8021x-fields`.
- **Integration role:** Full MACsec L2 security configuration UI.
- **Risks & study notes:** `priv->s_8021x` is referenced but no finalize in this file to unref it; potential leak unless managed elsewhere.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-macsec.h`
- **Purpose:** MACsec page declarations.
- **Important symbols/configuration:** Opaque type, macros, constructor.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Instantiation API for MACsec editor.
- **Risks & study notes:** Keep in sync with private-struct pattern in `.c`.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-ppp.c`
- **Purpose:** PPP configuration page (auth methods, MPPE, compression, echo packets).
- **Important symbols/configuration:** Transforms that map one checkbox to two LCP echo properties; default echo values (`30/5`) when creating new PPP setting.
- **Dependencies:** `NMSettingPpp`, newt section/grid/checkbox widgets.
- **Integration role:** Reused by DSL and potentially other PPP-based profiles.
- **Risks & study notes:** Bidirectional transform logic is subtle; toggling echo checkbox rewrites interval/failure and depends on cached defaults in private state.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-ppp.h`
- **Purpose:** PPP page declarations.
- **Important symbols/configuration:** Type macros and `nmt_page_ppp_new()`.
- **Dependencies:** `nmt-editor-page.h`.
- **Integration role:** Constructor for PPP settings UI.
- **Risks & study notes:** None specific.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-team-port.c`
- **Purpose:** Team port editor with JSON config viewer/editor.
- **Important symbols/configuration:** `edit_clicked()` opens string editor and writes `NM_SETTING_TEAM_PORT_CONFIG`; section with textbox and edit button.
- **Dependencies:** `NMSettingTeamPort`, `nmt_newt_edit_string`.
- **Integration role:** Per-port team behavior customization.
- **Risks & study notes:** Config treated as opaque string; no JSON validation in this layer.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-team-port.h`
- **Purpose:** Team-port page declarations.
- **Important symbols/configuration:** Type macros and constructor.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Public API for team-port editor page.
- **Risks & study notes:** None unique.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-team.c`
- **Purpose:** Team controller page (ports + team JSON config).
- **Important symbols/configuration:** `port_type` tracking and `team_connection_type_filter()` enforce homogeneous port media families; `edit_clicked()` for `NM_SETTING_TEAM_CONFIG`.
- **Dependencies:** `NMSettingTeam`, `NmtPortList`.
- **Integration role:** Main team connection editing and slave management.
- **Risks & study notes:** Port-type inference depends on first existing port; mixed-type transitions can be tricky if ports are removed/re-added in different order.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-team.h`
- **Purpose:** Team page declarations.
- **Important symbols/configuration:** Type macros + constructor.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Entry point for team editor.
- **Risks & study notes:** None specific.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-veth.c`
- **Purpose:** Veth page with peer name plus ethernet-like cloned MAC/MTU subsection.
- **Important symbols/configuration:** Ensures `NMSettingVeth` and `NMSettingWired`; binds `peer`, cloned MAC, MTU.
- **Dependencies:** `NmtDeviceEntry`, `NmtMacEntry`, `NmtMtuEntry`.
- **Integration role:** Container/network namespace-related L2 link configuration.
- **Risks & study notes:** `NMT_PAGE_VETH_GET_PRIVATE` macro appears malformed (`self` token), currently unused but risky if later used.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-veth.h`
- **Purpose:** Veth page declarations.
- **Important symbols/configuration:** Type macros and constructor.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Public constructor for veth editor.
- **Risks & study notes:** None unique.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-vlan.c`
- **Purpose:** VLAN page (parent, VLAN ID, cloned MAC, MTU).
- **Important symbols/configuration:** `vlan_device_filter()` currently accepts only ethernet (`FIXME`); binds VLAN parent/id; `nm_editor_bind_vlan_name()` derives connection name behavior.
- **Dependencies:** `NMSettingVlan`, `NMSettingWired`, `NmtDeviceEntry`, `NmtMacEntry`, `NmtMtuEntry`, `nm-editor-bindings`.
- **Integration role:** L2 VLAN configuration with parent linkage.
- **Risks & study notes:** Parent filter is intentionally incomplete (`FIXME`); may exclude valid non-ethernet parent scenarios.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-vlan.h`
- **Purpose:** VLAN page declarations.
- **Important symbols/configuration:** Type macros + constructor.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Factory for VLAN editing page.
- **Risks & study notes:** None specific.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-wifi.c`
- **Purpose:** Wi-Fi page covering wireless + wireless-security + optional 802.1X settings.
- **Important symbols/configuration:** Mode/band/security popup tables; SSID byte/string transforms; security stack (none/WPA/WEP/LEAP/EAP/OWE), WEP-index/auth handling, BSSID/cloned-MAC/MTU fields.
- **Dependencies:** `NMSettingWireless`, `NMSettingWirelessSecurity`, `NMSetting8021x`, `NmtPasswordFields`, `NmtMacEntry`, `NmtMtuEntry`, `nmt-8021x-fields`, `nm-editor-bindings`.
- **Integration role:** One of the most complex nmtui pages; central for consumer networking setups.
- **Risks & study notes:** `dynamic-wep` explicitly unsupported; environment variable `NM_ALLOW_INSECURE_WEP` mutates static menu content at class init; security-setting attach/detach logic lives in binding helpers and deserves focused tests.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-wifi.h`
- **Purpose:** Wi-Fi page declarations.
- **Important symbols/configuration:** Type macros and constructor.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Public API for Wi-Fi editor instantiation.
- **Risks & study notes:** None unique.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-wireguard.c`
- **Purpose:** WireGuard interface page including local settings and peer list.
- **Important symbols/configuration:** Binds private key, listen port, fwmark, MTU, peer-routes; embeds `NmtWireguardPeerList`.
- **Dependencies:** `NMSettingWireGuard`, `NmtMtuEntry`, `nmt-wireguard-peer-list`.
- **Integration role:** Primary WireGuard controller page; peer editing delegated to peer-list/editor components.
- **Risks & study notes:** Private key field uses plain entry (not password widget) in this file; UX/security implications depend on terminal behavior.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-page-wireguard.h`
- **Purpose:** WireGuard page declarations.
- **Important symbols/configuration:** Type macros + constructor.
- **Dependencies:** `nmt-editor-page-device.h`.
- **Integration role:** Factory for WireGuard page creation.
- **Risks & study notes:** None special.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-password-dialog.c`
- **Purpose:** Modal secret-entry form used during connection activation.
- **Important symbols/configuration:** Construct-only props (`request-id`, `prompt`, `secrets`); dynamic entry creation from `NMSecretAgentSimpleSecret`; `maybe_save_input_and_exit()` writes entered values back to secret structs.
- **Dependencies:** `nm-secret-agent-simple` types, newt form/grid/button widgets.
- **Integration role:** Runtime credential prompt bridge between NM secret agent requests and terminal UI.
- **Risks & study notes:** Success path depends on `valid` state of secret grid; mutates original secrets array values in place.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-password-dialog.h`
- **Purpose:** Password dialog declarations and accessor API.
- **Important symbols/configuration:** Constructor and getters (`succeeded`, `request_id`, `secrets`).
- **Dependencies:** `libnmt-newt`.
- **Integration role:** Interface for secret-agent workflow code.
- **Risks & study notes:** Caller must check `nmt_password_dialog_succeeded()` before trusting returned secrets.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-password-fields.c`
- **Purpose:** Reusable password UI composite with optional “show password” and secret-storage flags.
- **Important symbols/configuration:** `NmtPasswordFieldsExtras` flags; properties (`password`, `secret-flags`, `show-password`, `extras`, `width`); popup-index ↔ secret-flag converters.
- **Dependencies:** `NM_SETTING_SECRET_FLAG_*`, newt entry/popup/checkbox widgets.
- **Integration role:** Shared component used in Wi-Fi, DSL, MACsec, etc.
- **Risks & study notes:** `NMT_PASSWORD_FIELDS_NOT_EMPTY` alters getter semantics (`""` -> `NULL`); extras are construct-time behavior but also trigger rebuild if set later.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-password-fields.h`
- **Purpose:** Type/enum/API declarations for password fields widget.
- **Important symbols/configuration:** `NmtPasswordFieldsExtras` bitmask and `nmt_password_fields_new()`.
- **Dependencies:** `libnmt-newt`.
- **Integration role:** Public reusable password input component contract.
- **Risks & study notes:** Callers should choose extras carefully to match setting semantics (saved secret vs prompt-each-time).

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-port-list.c`
- **Purpose:** `NmtEditConnectionList` specialization for controller/port relationships.
- **Important symbols/configuration:** Private controller refs (`controller_type`, `controller_uuid`), `nmt_port_list_connection_filter()`, overridden add/edit/remove handlers.
- **Dependencies:** `NmtEditConnectionList`, NM connection/setting APIs, `nmtui-edit` actions (`nmt_add_connection_full`, `nmt_edit_connection`, `nmt_remove_connection`).
- **Integration role:** Reused by bond/bridge/team pages for managing member links.
- **Risks & study notes:** Filter requires `port_type` and `controller` fields to match by ifname or UUID; naming changes can impact matching behavior.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-port-list.h`
- **Purpose:** Port-list declarations.
- **Important symbols/configuration:** Type macros + `nmt_port_list_new(controller, type_filter, data)`.
- **Dependencies:** `nmt-edit-connection-list.h`, `nmtui-edit.h`.
- **Integration role:** Public constructor for any controller page needing port management.
- **Risks & study notes:** Custom type filter callback critically shapes allowed add-connection UX.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-route-editor.c`
- **Purpose:** Modal route editor form for IPv4/IPv6 routes.
- **Important symbols/configuration:** Keeps `orig_setting` + duplicated `edit_setting`; `save_routes_and_exit()` copies routes back only on OK.
- **Dependencies:** `NmtRouteTable`, `NMSettingIPConfig` route property.
- **Integration role:** Invoked by IP4/IP6 pages for route editing in a wider dialog.
- **Risks & study notes:** Cancel path preserves original settings; safe edit-isolation pattern worth reusing.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-route-editor.h`
- **Purpose:** Route editor declarations.
- **Important symbols/configuration:** `nmt_route_editor_new(NMSetting*)`.
- **Dependencies:** `libnmt-newt`.
- **Integration role:** Constructor used by IPv4/IPv6 pages.
- **Risks & study notes:** Caller should pass `NMSettingIP4Config` or `NMSettingIP6Config`; other setting types are not intended.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-route-entry.c`
- **Purpose:** Widget row for one route (destination/prefix, next-hop, metric).
- **Important symbols/configuration:** Properties `family`, widths, `route`; warnings via `valid` -> `"!"` label transform; binding through `nm_editor_bind_ip_route_to_strings`.
- **Dependencies:** `NmtIpEntry`, `NMIPRoute`.
- **Integration role:** Building block used by `NmtRouteTable`.
- **Risks & study notes:** Route object ownership uses boxed ref/unref; invalid fields remain visible with warning markers, not hard-blocked at per-field level.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-route-entry.h`
- **Purpose:** Route-entry declarations.
- **Important symbols/configuration:** Constructor with family and width controls.
- **Dependencies:** `libnmt-newt`.
- **Integration role:** Public component for route table/list UIs.
- **Risks & study notes:** Width tuning impacts form usability in narrow terminals.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-route-table.c`
- **Purpose:** Editable list of `NmtRouteEntry` rows with add/remove controls.
- **Important symbols/configuration:** Property `routes` (`GPtrArray` of `NMIPRoute`), family-dependent defaults in `add_route()`, transform helpers that map list index <-> route array element.
- **Dependencies:** `NmtWidgetList`, `NmtRouteEntry`, `NMIPRoute`.
- **Integration role:** Core data-entry widget embedded in route editor dialog.
- **Risks & study notes:** Index-based binding to mutable array is subtle; transform code swaps internal array pointers to trigger updates, which is maintenance-sensitive.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-route-table.h`
- **Purpose:** Route-table declarations.
- **Important symbols/configuration:** Type macros + `nmt_route_table_new(family)`.
- **Dependencies:** `libnmt-newt`.
- **Integration role:** Reusable route list component API.
- **Risks & study notes:** Consumers should treat `routes` as NM route array semantics, not generic strings.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-utils.c`
- **Purpose:** Synchronous wait helpers around asynchronous NM operations (`NmtSyncOp`).
- **Important symbols/configuration:** `nmt_sync_op_init`, `wait_boolean/pointer`, `complete_boolean/pointer`; internal `NmtSyncOpReal` stores result/error/completion flag.
- **Dependencies:** GLib main context iteration and error propagation.
- **Integration role:** Utility for nmtui code paths that need blocking behavior in TUI flow.
- **Risks & study notes:** Uses `g_main_context_iteration(NULL, TRUE)` loop; misuse can block UI/event processing if completion never arrives.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-utils.h`
- **Purpose:** Public declaration of `NmtSyncOp` and helper functions.
- **Important symbols/configuration:** Opaque-ish fixed-size `private[3]` storage to hold internal state.
- **Dependencies:** GLib types.
- **Integration role:** Lightweight stack-based sync primitive API.
- **Risks & study notes:** ABI relies on fixed struct size matching internal casted representation.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-widget-list.c`
- **Purpose:** Generic dynamic list widget with per-row remove and global add button.
- **Important symbols/configuration:** Properties (`length`, callbacks, `empty-widget`), signals (`add-clicked`, `remove-clicked`), `ensure_widgets()` reconciliation logic, add-button sensitivity bound to last row validity.
- **Dependencies:** `NmtNewtGrid`, buttons/forms/container APIs.
- **Integration role:** Base component for `NmtList` and `NmtRouteTable`.
- **Risks & study notes:** State reconciliation and focus movement are nontrivial; FIXME comments acknowledge UX limitations around add/remove sensitivity semantics.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-widget-list.h`
- **Purpose:** Widget-list declarations, callback signatures, and API.
- **Important symbols/configuration:** `NmtWidgetListCallback`, virtual methods/signals in class struct, length getters/setters.
- **Dependencies:** `nmt-newt-grid.h`.
- **Integration role:** Extension point for custom list-based editors.
- **Risks & study notes:** Implementers must correctly handle index semantics because row deletion is index-driven.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-wireguard-peer-editor.c`
- **Purpose:** Modal editor form for a single WireGuard peer.
- **Important symbols/configuration:** Construct-only `setting` and `peer` props; field transforms for public key, allowed IPs, endpoint, preshared key, keepalive; `save_peer_and_exit()` appends peer to original setting.
- **Dependencies:** `NMSettingWireGuard`, `NMWireGuardPeer`, peer transform helpers from `nm-editor-bindings`, newt form/grid.
- **Integration role:** Detailed peer editing UI used by WireGuard peer list workflows.
- **Risks & study notes:** No finalize cleanup for duplicated setting/peer refs in this file (possible leak); ensure caller lifecycle and repeated opens are reviewed.

## FILE: `sources/base-system/networkmanager/src/nmtui/nmt-wireguard-peer-editor.h`
- **Purpose:** Declarations for WireGuard peer editor form.
- **Important symbols/configuration:** Type macros and constructor API.
- **Dependencies:** `libnmt-newt`.
- **Integration role:** Public entry point for launching peer edit dialogs.
- **Risks & study notes:** Caller should pass valid `NMSettingWireGuard` and peer object; mutation is applied on OK via append path.

