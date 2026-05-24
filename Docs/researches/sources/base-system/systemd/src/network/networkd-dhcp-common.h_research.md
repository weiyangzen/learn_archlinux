# Research: sources/base-system/systemd/src/network/networkd-dhcp-common.h

Source group: `group-008737-ebeadbf6c20d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/network/networkd-address.c`
- **Purpose:** Core `Address` lifecycle and reconciliation engine in networkd: parse/validate static config, queue netlink add/remove requests, ingest RTM\_NEWADDR/DELADDR, and update link readiness/operstate.
- **Important symbols/config:** `ADDRESSES_PER_LINK_MAX`, `STATIC_ADDRESSES_PER_NETWORK_MAX`, flag masks (`KNOWN_FLAGS`, `IPV6ONLY_FLAGS`, `UNMANAGED_FLAGS`), `address_is_ready()`, `address_can_update()`, `address_section_verify()`, `manager_rtnl_process_address()`.
- **Dependencies:** `sd-netlink`/`sd-event`; link/request queue APIs; DHCPv6 PD, NDISC, IPv4ACD; nftables/netlabel/firewall helpers; route/link manager state.
- **Integration role:** Central join point between configured addresses (`Network`), runtime addresses (`Link`), and kernel state notifications; also triggers side effects (masquerade, nft sets, DHCP relay handling, IPv6LL gained/lost hooks).
- **Risks:** Subtle identity semantics (IPv4 hash/compare uses prefix+local; IPv6 null-address behavior), async request-vs-notification ordering, lifetime handling against `CLOCK_BOOTTIME`, null-address auto-allocation paths, DAD-related address churn/reconfigure behavior.
- **Study notes:** Trace end-to-end paths: config parse → `network_drop_invalid_addresses()` → `link_request_address()`/`address_process_request()` → RTNL ack/event → `address_update()`; and removal path through `address_remove_and_cancel()` + RTM\_DELADDR handling.

## `sources/base-system/systemd/src/network/networkd-address.h`
- **Purpose:** Public contract for address management in networkd.
- **Important symbols/config:** `Address` struct fields (identity, flags, lifetime, ownership, callbacks), `address_netlink_handler_t`, `AddressConfParserType`, `FORMAT_LIFETIME()` helper macro.
- **Dependencies:** Forward declarations for `Link`, `Network`, `Manager`, `Request`; firewall/NFT context and in-address utilities.
- **Integration role:** Exposes APIs used across link setup, DHCP/RA logic, and config parsing (`link_request_static_addresses()`, `manager_rtnl_process_address()`, lookup helpers).
- **Risks:** Bitfield/state fields are tightly coupled to implementation expectations (e.g., `requested_as_null`, `also_requested_by_dhcp6`), so misuse can desync readiness logic.
- **Study notes:** Read with `.c` to map which fields are authoritative from config vs kernel notifications.

## `sources/base-system/systemd/src/network/networkd-bridge-fdb.c`
- **Purpose:** Static bridge FDB entry parsing, validation-by-parsing, queuing, and kernel programming via neighbor netlink messages.
- **Important symbols/config:** `STATIC_BRIDGE_FDB_ENTRIES_PER_NETWORK_MAX`, `BridgeFDB` default init (`vni = VXLAN_VID_MAX+1`, `ntf_flags = SELF`), parsers for MAC/VLAN/destination/VNI/associated flags/interface.
- **Dependencies:** `sd-netlink` neighbor APIs (`RTM_NEWNEIGH`, `NDA_*` attrs), link request queue, VLAN/VXLAN and interface-name parsing.
- **Integration role:** Runs during static link config; contributes to link configured state via `static_bridge_fdb_messages` completion tracking.
- **Risks:** Outgoing interface resolution is deferred/readiness-gated; only add path is visible here (no symmetric runtime cleanup path in this file); invalid parser entries are mostly “ignore and continue”.
- **Study notes:** Follow `link_request_static_bridge_fdb()` → `bridge_fdb_process_request()` → `bridge_fdb_configure_message()` for exact emitted attributes.

## `sources/base-system/systemd/src/network/networkd-bridge-fdb.h`
- **Purpose:** Type/API definitions for bridge FDB support.
- **Important symbols/config:** `NeighborCacheEntryFlags`, `BridgeFDB` schema, parser prototypes.
- **Dependencies:** Linux neighbor flags and Ethernet/in-address types.
- **Integration role:** Shared interface for `.network` parser and FDB apply stage.
- **Risks:** `vni`, `outgoing_ifname/ifindex`, and `family/destination_addr` combinations require caller discipline.
- **Study notes:** Keep in sync with `.c` parser expectations and netlink encoding rules.

## `sources/base-system/systemd/src/network/networkd-bridge-mdb.c`
- **Purpose:** Static multicast database (MDB) entry management for bridges.
- **Important symbols/config:** `STATIC_BRIDGE_MDB_ENTRIES_PER_NETWORK_MAX`, `BridgeMDBEntryType` handling (L2 MAC vs L3 IP multicast), `bridge_mdb_verify()`, master/bridge readiness checks.
- **Dependencies:** `sd-netlink` MDB APIs (`RTM_NEWMDB`, `MDBA_SET_ENTRY`), bridge kernel struct `br_mdb_entry`, VLAN parsing, link/master lookup.
- **Integration role:** Applies configured multicast memberships once link and bridge master are ready; ties into link configured gating.
- **Risks:** Master relationship state is a hard precondition; multicast address validity checks are strict (local/all-nodes reserved cases rejected); state differs for master vs port (`MDB_TEMPORARY` vs `MDB_PERMANENT`).
- **Study notes:** Key flow is parse → verify/drop invalid → queue request → build `br_mdb_entry` by type/family.

## `sources/base-system/systemd/src/network/networkd-bridge-mdb.h`
- **Purpose:** Public MDB types and parser/apply entry points.
- **Important symbols/config:** `BridgeMDBEntryType`, `BridgeMDB` fields (`type`, `l2_addr`, `group_addr`, `vlan_id`).
- **Dependencies:** Ethernet + generic in-address helpers.
- **Integration role:** Connects parser and runtime apply logic.
- **Risks:** `family` must match `type=L3`; `type` must be set by parser before verification.
- **Study notes:** Review alongside `bridge_mdb_verify()` for accepted combinations.

## `sources/base-system/systemd/src/network/networkd-bridge-vlan.c`
- **Purpose:** Encode/decode bridge VLAN membership and PVID state between networkd bitmaps and netlink `IFLA_BRIDGE_VLAN_INFO`.
- **Important symbols/config:** bitmap helpers (`is_bit_set`, `set_bit`), `link_get_pvid()`, `bridge_vlan_append_set_info()`, `bridge_vlan_append_del_info()`, `link_update_bridge_vlan()`.
- **Dependencies:** bridge netlink attrs, VLAN parsing utilities, link/network bridge fields.
- **Integration role:** Used when configuring or reconciling bridge VLAN filters on bridge masters/ports.
- **Risks:** Range packing logic is stateful (`begin` sentinel); PVID must be emitted as singleton; semantics depend on special PVID values (keep/remove).
- **Study notes:** Validate understanding with cases: only PVID set, mixed tagged/untagged contiguous ranges, and delete-diff behavior vs current kernel bitmap.

## `sources/base-system/systemd/src/network/networkd-bridge-vlan.h`
- **Purpose:** Constants and APIs for bridge VLAN bitmap model.
- **Important symbols/config:** `BRIDGE_VLAN_BITMAP_MAX/LEN`, `BRIDGE_VLAN_KEEP_PVID`, `BRIDGE_VLAN_REMOVE_PVID`.
- **Dependencies:** VLAN ID limits (`VLANID_MAX`).
- **Integration role:** Shared definitions used by parser, state sync, and netlink message builders.
- **Risks:** Off-by-one boundaries matter (`4096` bitmap vs valid VLAN IDs up to `4094` plus special handling).
- **Study notes:** `assert_cc(BRIDGE_VLAN_REMOVE_PVID > VLANID_MAX)` documents sentinel safety.

## `sources/base-system/systemd/src/network/networkd-can.c`
- **Purpose:** Build CAN interface netlink payload from `Network` CAN settings and parse CAN-related config values.
- **Important symbols/config:** `CAN_TERMINATION_DEFAULT_OHM_VALUE`, `can_set_netlink_message()`, parsers for bitrate/time quanta/restart/control mode/termination.
- **Dependencies:** Linux CAN netlink attrs (`IFLA_CAN_*`), generic parse helpers (`parse_size`, `parse_nsec`, `parse_sec`, booleans/u16).
- **Integration role:** Called during link config for `kind=can`; translates high-level `.network` fields to kernel CAN timing/control structs.
- **Risks:** Unit conversion and bounds (`u32`-limited timings/bitrates), bitrate-vs-time-quanta branch precedence, `Termination=1` intentionally treated as `1Ω` (not boolean true default).
- **Study notes:** Inspect which `Network` fields are mutually exclusive and where defaults are kernel-driven vs explicitly sent.

## `sources/base-system/systemd/src/network/networkd-can.h`
- **Purpose:** Declarations for CAN config emit + parser entry points.
- **Important symbols/config:** `can_set_netlink_message()` and `config_parse_can_*` prototypes.
- **Dependencies:** forward link/network declarations.
- **Integration role:** Interface used by parser table and link configuration path.
- **Risks:** None in header; behavior constraints live in `.c`.
- **Study notes:** Minimal, but useful map of supported CAN config keys.

## `sources/base-system/systemd/src/network/networkd-conf.c`
- **Purpose:** Parse global `networkd.conf` (+ drop-ins) and apply global post-parse sanity checks.
- **Important symbols/config:** `manager_parse_config_file()`, accepted sections list (`Network`, `IPv6AcceptRA`, `DHCP*`, etc.), speed meter interval clamp.
- **Dependencies:** generic config parser framework, address-label validation cleanup, manager state.
- **Integration role:** Early manager initialization step that seeds defaults/policies before per-link `.network` handling.
- **Risks:** Invalid global values are mostly warned and clamped/dropped; behavior depends on later per-network overrides.
- **Study notes:** Check gperf lookup table (`networkd_gperf_lookup`) for exact key-to-parser bindings.

## `sources/base-system/systemd/src/network/networkd-conf.h`
- **Purpose:** Public declarations for global networkd config parsing and gperf lookup hook.
- **Important symbols/config:** `manager_parse_config_file()`, `networkd_gperf_lookup()`.
- **Dependencies:** manager forward declaration + config perf item type.
- **Integration role:** Entry point used by manager startup.
- **Risks:** None in header.
- **Study notes:** Pairs directly with `networkd-conf.c`.

## `sources/base-system/systemd/src/network/networkd-dhcp-common.c`
- **Purpose:** Shared DHCP/RA utility layer: route-table selection, DHCP enable gating, DUID resolution/product-UUID retrieval, option parsing, route metric parsing, IAID/uplink/captive portal handling.
- **Important symbols/config:** `link_get_dhcp4/6_route_table()`, `link_dhcp_enabled()`, `network_adjust_dhcp()`, `link_get_duid()`, `manager_request_product_uuid()`, `address_is_filtered()`, large `config_parse_*` family for DHCP options/DUID/IAID/routes/uplink.
- **Dependencies:** `sd-bus` (hostname `GetProductUUID`), `sd-dhcp6-*` APIs, route/link/network helpers, VRF integration, string/parse/iovec/TLV utilities.
- **Integration role:** Common policy/parsing foundation consumed by DHCPv4 client, DHCPv6 client/PD, RA/NDISC interactions, and `.network` option ingestion.
- **Risks:** Backward-compatibility paths can implicitly mirror settings (e.g., DHCPv4 to DHCPv6 IAID/DUID); async product UUID fetch has fallback behavior; parser errors are often non-fatal “ignore assignment”, which can hide misconfiguration.
- **Study notes:** Focus on precedence chains: per-network vs manager defaults, allow-list vs deny-list filtering semantics, and legacy compatibility branches.

## `sources/base-system/systemd/src/network/networkd-dhcp-common.h`
- **Purpose:** Shared DHCP constants, types, and parser/API declarations.
- **Important symbols/config:** uplink sentinel indexes (`AUTO/NONE/SELF`), default route metrics, `DHCPOptionDataType`, `DUID` struct, parser prototypes.
- **Dependencies:** DUID internals, address/set utilities, forward declarations.
- **Integration role:** Canonical interface for DHCP-related modules and config parser bindings.
- **Risks:** Constants encode policy defaults that affect routing preference and uplink behavior globally.
- **Study notes:** Useful as a quick inventory of supported DHCP-related config keys and helper entry points.

