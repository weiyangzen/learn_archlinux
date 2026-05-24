# Research: sources/base-system/systemd/src/network/netdev/wireguard.h

Source group: `group-008748-14311ccdcca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/network/netdev/tunnel.c`
- **Purpose:** Implements networkd tunnel netdev behavior for IPIP/SIT/GRE/GRETAP/IP6GRE/IP6GRETAP/VTI/VTI6/IP6TNL/ERSPAN, including creation netlink payloads, validation, and config parsing.
- **Important symbols/config:** `TunnelMode` mapping (`tunnel_mode_to_proto`), DHCP 6rd helpers (`dhcp4_pd_create_6rd_tunnel*`), per-kind message fillers (`netdev_*_fill_message_create`), validation (`netdev_tunnel_verify`), dynamic-local-address handling (`tunnel_get_local_address`), parser entry points (`config_parse_tunnel_*`, `config_parse_ipv6_flowlabel`, ERSPAN parsers).
- **Dependencies:** Heavy use of `sd-netlink` + rtnetlink attrs (`IFLA_IPTUN_*`, `IFLA_GRE_*`, `IFLA_VTI_*`), `Link` address resolution (`link_get_local_address`), DHCP lease APIs, and utility parsing/address helpers.
- **Integration role:** Exposes per-kind `NetDevVTable`s wiring init/verify/create/readiness/reconfigure behavior into networkd’s generic netdev state machine.
- **Risks:** Many mode-dependent branches; `external` mode intentionally short-circuits most attrs; `pmtudisc`/`ignore_df` conflict; family consistency across local/remote must match; mutable `t->flags` writes during create can be easy to overlook.
- **Study notes:** Trace `NetDevVTable.fill_message_create` call path to understand when each attr is sent versus skipped for existing interfaces.

## `sources/base-system/systemd/src/network/netdev/tunnel.h`
- **Purpose:** Declares tunnel data model and parser/vtable interfaces.
- **Important symbols/config:** `TunnelMode`, `IPv6FlowLabel`, `Tunnel` struct (keys, flags, endpoint addresses, local address type, FoU, ERSPAN, 6rd), `TUNNEL()` kind-dispatch helper, parser prototypes.
- **Dependencies:** `netdev.h`, `networkd-link.h`, FoU types.
- **Integration role:** Shared contract between parser/config layer and `tunnel.c` runtime behavior.
- **Risks:** Field interactions are non-trivial (`family`, `local_type`, `independent`, `external`, key precedence).
- **Study notes:** Map each struct field to its netlink attribute in `tunnel.c` for quick auditing.

## `sources/base-system/systemd/src/network/netdev/tuntap.c`
- **Purpose:** Creates/configures TUN/TAP devices via `/dev/net/tun` ioctls and manages optional FD persistence across daemon lifecycle.
- **Important symbols/config:** FD map helpers (`manager_add_tuntap_fd*`, `netdev_take/push_tuntap_fd`), creation path (`netdev_create_tuntap` with `TUNSETIFF`, `TUNSETQUEUE`, `TUNSETOWNER/GROUP`, `TUNSETPERSIST`), cleanup (`manager_clear_unmanaged_tuntap_fds`).
- **Dependencies:** ioctl interface (`if_tun.h`), manager hashmap, user/group resolution APIs, notification FD passing.
- **Integration role:** Implements `create/drop/done/verify` hooks for `tun_vtable` and `tap_vtable`.
- **Risks:** Multi-queue requires detach to avoid packet blackholing on unmanaged queue; ownership by non-system users/groups is deprecated; invalid preserved FDs can drift if names mismatch.
- **Study notes:** Review `keep_fd` semantics together with manager reload flow to understand persistence boundaries.

## `sources/base-system/systemd/src/network/netdev/tuntap.h`
- **Purpose:** Declares TUN/TAP netdev structure and manager FD APIs.
- **Important symbols/config:** `TunTap` fields (`user_name/uid`, `group_name/gid`, `multi_queue`, `packet_info`, `vnet_hdr`, `keep_fd`), `TUN`/`TAP` casts.
- **Dependencies:** `netdev.h`, `shared-forward.h`.
- **Integration role:** Shared state consumed by `tuntap.c` create/verify logic.
- **Risks:** `keep_fd` changes runtime persistence behavior significantly.
- **Study notes:** Correlate config keys to these booleans in parser tables elsewhere.

## `sources/base-system/systemd/src/network/netdev/vcan.c`
- **Purpose:** Minimal vCAN netdev registration.
- **Important symbols/config:** `vcan_vtable` only sets object size, sections, create type, ARP type.
- **Dependencies:** `if_arp.h`.
- **Integration role:** Enables virtual CAN device kind in generic netdev framework.
- **Risks:** No extra validation/options in this file.
- **Study notes:** Behavior is mostly inherited from generic netdev core.

## `sources/base-system/systemd/src/network/netdev/vcan.h`
- **Purpose:** Declares `VCan` type and vtable.
- **Important symbols/config:** `VCan` only embeds `NetDev`.
- **Dependencies:** `netdev.h`.
- **Integration role:** Type identity for `VCAN` kind.
- **Risks:** None local.
- **Study notes:** Useful as baseline for “simple netdev kind” patterns.

## `sources/base-system/systemd/src/network/netdev/veth.c`
- **Purpose:** Implements veth pair creation details and dual-ifindex lifecycle tracking.
- **Important symbols/config:** Peer container writing (`VETH_INFO_PEER`), peer name + MAC generation, validation (`ifname_peer` required and distinct), attach/detach name tracking, custom `set_ifindex/get_ifindex`.
- **Dependencies:** `sd-netlink`, hwaddr/netlink helpers, netdev name registry.
- **Integration role:** Coordinates readiness only when both ends’ ifindex are known; sets `keep_existing=true`.
- **Risks:** Name collisions or unexpected netlink name events can stall readiness; peer MAC generation depends on naming.
- **Study notes:** Compare with `vxcan.c`; same dual-end lifecycle model minus MAC/MTU handling.

## `sources/base-system/systemd/src/network/netdev/veth.h`
- **Purpose:** Declares veth-specific state.
- **Important symbols/config:** `ifname_peer`, `hw_addr_peer`, `ifindex_peer`.
- **Dependencies:** `netdev.h`.
- **Integration role:** Backing state for veth attach/ifindex logic.
- **Risks:** Peer ifindex mismatch guarded but can indicate races/external changes.
- **Study notes:** Watch how `ifindex_peer` transitions gate `netdev_enter_ready`.

## `sources/base-system/systemd/src/network/netdev/vlan.c`
- **Purpose:** Implements VLAN creation attributes, VLAN flags, and ingress/egress QoS mappings.
- **Important symbols/config:** `netdev_vlan_fill_message_create`, QoS map set/hash ops, parser `config_parse_vlan_qos_maps`, verify `id != VLANID_INVALID`.
- **Dependencies:** VLAN rtnetlink attrs, set/hashmap infra, parse helpers.
- **Integration role:** Stacked netdev kind with config-time normalization and runtime netlink encoding.
- **Risks:** Parser tolerates partial invalid QoS tokens (continues), so config may be partially applied; protocol/flags defaults matter.
- **Study notes:** Confirm parser delimiter/escaping behavior (`extract_first_word`, `parse_range`) for complex QoS map strings.

## `sources/base-system/systemd/src/network/netdev/vlan.h`
- **Purpose:** Declares VLAN state and parser prototype.
- **Important symbols/config:** VLAN `id`, `protocol`, flag tristates (`gvrp/mvrp/loose_binding/reorder_hdr`), QoS sets.
- **Dependencies:** `Set` via forward includes.
- **Integration role:** Shared struct for create/verify/done paths.
- **Risks:** Tristate ints require careful init (`-1`) to avoid unintended attribute writes.
- **Study notes:** Map each field to corresponding `IFLA_VLAN_*` attr.

## `sources/base-system/systemd/src/network/netdev/vrf.c`
- **Purpose:** Implements VRF table parsing and create payload.
- **Important symbols/config:** `config_parse_vrf_table` via named route table resolver, `IFLA_VRF_TABLE` append.
- **Dependencies:** route table resolver (`manager_get_route_table_from_string`), `sd-netlink`.
- **Integration role:** Independent netdev kind with generated MAC support and keep-existing behavior.
- **Risks:** Invalid table names are soft-failed at parse time; no extra verify here.
- **Study notes:** Check how route table names are sourced (manager config) for deployment portability.

## `sources/base-system/systemd/src/network/netdev/vrf.h`
- **Purpose:** Declares VRF state and parser prototype.
- **Important symbols/config:** single `table` field.
- **Dependencies:** `netdev.h`.
- **Integration role:** Minimal state carrier for VRF create.
- **Risks:** `table` must be set correctly upstream.
- **Study notes:** Good example of thin netdev wrapper around one kernel attribute.

## `sources/base-system/systemd/src/network/netdev/vxcan.c`
- **Purpose:** Implements vxcan paired-device behavior (CAN analogue of veth).
- **Important symbols/config:** peer container (`VXCAN_INFO_PEER`), peer-name validation, attach/detach, dual-ifindex setters/getters, readiness when both ends known.
- **Dependencies:** `sd-netlink`, netdev name tracking.
- **Integration role:** Independent netdev kind with `keep_existing=true`.
- **Risks:** Same as veth: unexpected name/ifindex updates can block readiness.
- **Study notes:** Compare to veth for reusable pair-device control-flow patterns.

## `sources/base-system/systemd/src/network/netdev/vxcan.h`
- **Purpose:** Declares vxcan state.
- **Important symbols/config:** `ifname_peer`, `ifindex_peer`.
- **Dependencies:** `netdev.h`.
- **Integration role:** Backing storage for vxcan pair lifecycle.
- **Risks:** Peer identity consistency is critical.
- **Study notes:** Minimal and parallel to `veth.h`.

## `sources/base-system/systemd/src/network/netdev/vxlan.c`
- **Purpose:** Handles VXLAN config parsing, validation, and netlink attribute construction, including mutable-vs-immutable attribute split for existing links.
- **Important symbols/config:** DF enum table/parser, local dynamic address resolver (`vxlan_get_local_address`), create payload (`IFLA_VXLAN_*` attrs), parsers for `Local/Remote/Group`, port range, flow label, TTL/inherit, verify rules (`External`, `VNIFilter`, `VNI`, `Group` vs `Remote`).
- **Dependencies:** `sd-netlink`, address/multicast helpers, local-address resolver, time parsing.
- **Integration role:** Stacked netdev with readiness tied to local address availability unless `independent`.
- **Risks:** Existing-interface updates reject immutable attrs; `External` mode changes semantics (VNI ignored, VNIFilter relevance flips); multicast validation is strict by field.
- **Study notes:** Distinguish “always set” attrs vs “create-only” attrs in `netdev_vxlan_fill_message_create` for troubleshooting update failures.

## `sources/base-system/systemd/src/network/netdev/vxlan.h`
- **Purpose:** Declares VXLAN state and parser interfaces.
- **Important symbols/config:** `VxLan` struct (VNI, address families/types, TOS/TTL/label, UDP ports/range, feature flags), `VxLanDF`, constants `VXLAN_VID_MAX` and flow-label mask.
- **Dependencies:** kernel `if_link` VXLAN structs.
- **Integration role:** Contract for VXLAN parser/create/verify paths.
- **Risks:** Many boolean feature flags map directly to kernel toggles; defaults are meaningful.
- **Study notes:** Start from init defaults in `vxlan_init` to understand effective behavior when options omitted.

## `sources/base-system/systemd/src/network/netdev/wireguard.c`
- **Purpose:** Full WireGuard netdev management: parse keys/peers/endpoints, verify material, push interface/peer config via generic netlink, async DNS endpoint resolution with retry, and optional route synthesis from allowed IPs.
- **Important symbols/config:** Peer lifecycle (`wireguard_peer_new_static/free` keyed by config section), batched message builders (`wireguard_set_interface`, `wireguard_set_peer_one`, `wireguard_set_ipmask_one`), endpoint resolver (`peer_resolve_endpoint`, callback + exponential jitter retry), key decoding (`wireguard_decode_key_and_warn`), default credential fallback (`wireguard_read_default_key_cred`), route generation in `wireguard_verify`.
- **Dependencies:** `sd-netlink` genl + WireGuard UAPI attrs, `sd-resolve`, event loop/timers, credential/file IO, route utilities and route validation.
- **Integration role:** Independent netdev kind with `post_create` hook to apply peers and start endpoint resolution after device creation.
- **Risks:** Secret-handling correctness is critical (world-readable warnings, zeroization paths); partial peer invalidation removes misconfigured sections; resolver backoff and ENOBUFS behavior can delay endpoint application; large peer/allowed-IP sets rely on chunked netlink messages.
- **Study notes:** Follow config parse → `wireguard_verify` → `post_create` to understand when routes are materialized and when endpoint DNS results are applied incrementally.

## `sources/base-system/systemd/src/network/netdev/wireguard.h`
- **Purpose:** Declares WireGuard interface, peer, and allowed-IP structures plus parser prototypes.
- **Important symbols/config:** `WireguardIPmask`, `WireguardPeer` (keys, endpoint, retry state, per-peer route overrides), `Wireguard` (private key, listen port/fwmark, peer map/list, synthesized routes, default route policy).
- **Dependencies:** Linux WireGuard UAPI headers, list/set/hashmap infrastructure, resolver/event types.
- **Integration role:** Shared state model for parser, verifier, and runtime netlink update code.
- **Risks:** Peer state combines config, runtime DNS, and retry metadata; lifetime management must stay consistent.
- **Study notes:** Inspect `flags` defaults (`WGDEVICE_F_REPLACE_PEERS`, per-peer replace-allowed-ips) to reason about update semantics.

## `sources/base-system/systemd/src/network/netdev/wlan.c`
- **Purpose:** Creates WLAN interfaces through nl80211 generic netlink rather than rtnetlink, with wiphy targeting and interface type selection.
- **Important symbols/config:** `wlan_get_wiphy` by name/index, readiness gate on wiphy presence, message builder (`NL80211_ATTR_WIPHY/IFNAME/IFTYPE/MAC/4ADDR`), async create handler tolerating `-EEXIST/-ENFILE`, parsers `config_parse_wiphy` and `config_parse_wlan_iftype`.
- **Dependencies:** `sd-netlink` genl, manager wiphy cache (`networkd-wiphy`), nl80211 enums/string conversion.
- **Integration role:** Independent netdev kind, custom create path (`skip_netdev_kind_check=true`).
- **Risks:** Missing/invalid iftype or wiphy causes ignore; create may no-op onto existing interface without changing params.
- **Study notes:** Check how wiphy discovery/population occurs in manager to debug “not ready to create” states.

## `sources/base-system/systemd/src/network/netdev/wlan.h`
- **Purpose:** Declares WLAN state and config parser prototypes.
- **Important symbols/config:** `wiphy_name`, `wiphy_index`, nl80211 `iftype`, tristate `wds`.
- **Dependencies:** nl80211 headers, `netdev.h`.
- **Integration role:** Backing state for nl80211 create flow.
- **Risks:** Dual selector (`name` vs `index`) can be mutually overriding via parser.
- **Study notes:** Parser resets the alternate selector when one form is set; this is intentional.

## `sources/base-system/systemd/src/network/netdev/xfrm.c`
- **Purpose:** Implements XFRM interface creation attributes and basic validation.
- **Important symbols/config:** create payload writes `IFLA_XFRM_LINK` (or loopback when independent) and `IFLA_XFRM_IF_ID`; verify rejects `if_id == 0`.
- **Dependencies:** `sd-netlink`, missing-network constants, link context.
- **Integration role:** Stacked netdev kind that can operate without a lower link when `independent`.
- **Risks:** Zero `if_id` is invalid; link handling depends on correct `independent` semantics.
- **Study notes:** Pair with parser definitions elsewhere to see how `independent` is configured.

## `sources/base-system/systemd/src/network/netdev/xfrm.h`
- **Purpose:** Declares XFRM netdev state.
- **Important symbols/config:** `if_id`, `independent`.
- **Dependencies:** `netdev.h`, forward declarations.
- **Integration role:** Minimal state container for xfrm create/verify logic.
- **Risks:** `independent` toggles loopback link fallback behavior.
- **Study notes:** Simple file; most behavior is in `xfrm.c`.

