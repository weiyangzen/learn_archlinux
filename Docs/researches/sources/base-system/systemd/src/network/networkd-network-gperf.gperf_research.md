# Research: sources/base-system/systemd/src/network/networkd-network-gperf.gperf

Source group: `group-008741-ec10136dfbec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/network/networkd-ndisc.c`

- **Purpose**: Core IPv6 Router Discovery (RA/NDP) engine for `systemd-networkd`; consumes RA/Redirect/Neighbor events and reconciles SLAAC addresses, routes, nexthops, DNS/domain info, captive portal, PREF64, encrypted DNS, and DHCPv6 triggering.
- **Important symbols/configuration**: `link_ndisc_enabled()`, `ndisc_router_handler()`, `ndisc_router_process_*()` option handlers, `ndisc_drop_outdated()`, `ndisc_setup_expire()`, `ndisc_start()/stop()/flush()`, `link_drop_ndisc_config()`. Limits: `NDISC_*_MAX` guard set sizes against OOM from malformed RAs.
- **Dependencies**: `sd-ndisc` APIs, route/address/nexthop managers, request queue, sysctl writers, DHCPv6 hooks, state-dirtying/persistence paths, hash/set/map infra.
- **Integration role**: Sits between kernel/user-space NDP events and networkd object model (`Link`, `Network`, `Manager`), ensuring RA-derived state is applied, refreshed, and garbage-collected with lifetimes and policy filters.
- **Risks**: High state complexity (multiple stores + async requests), subtle lifetime semantics (absolute BOOTTIME timestamps), race/conflict handling between static/DHCP/RA routes, redirect trust logic correctness, potential drift if router address changes are partially propagated.
- **Study notes**: Read execution path in order: `ndisc_handler()` -> router/neighbor/redirect handlers -> per-option processors -> request enqueue handlers -> expiration cleanup. Pay attention to source precedence (`STATIC` vs `NDISC` vs `DHCP6`) and allow/deny list behavior.

## FILE: `sources/base-system/systemd/src/network/networkd-ndisc.h`

- **Purpose**: Public/internal interface for NDisc subsystem types and entry points.
- **Important symbols/configuration**: `IPv6AcceptRAStartDHCP6Client` enum (`no/always/yes`), RA-derived record structs (`NDiscRDNSS`, `NDiscDNSSL`, `NDiscCaptivePortal`, `NDiscPREF64`, `NDiscDNR`), lifecycle APIs (`ndisc_start/stop/flush`), reconfigure hook, config parser prototype.
- **Dependencies**: `dns-resolver-internal.h`, `networkd-forward.h`, shared `usec_t`/address types.
- **Integration role**: Contract layer used by parser, link orchestration, and RA processing implementation.
- **Risks**: Lifetime fields are absolute timestamps; misuse as durations would cause expiry bugs.
- **Study notes**: Map each struct to its set/hash handling in `networkd-ndisc.c`.

## FILE: `sources/base-system/systemd/src/network/networkd-neighbor.c`

- **Purpose**: Manages static neighbor entries (`[Neighbor]`) and synchronization with kernel neighbor table via rtnetlink.
- **Important symbols/configuration**: object lifecycle (`neighbor_new/free/detach`), identity/hash by destination address, request path (`link_request_neighbor`, `neighbor_process_request`, `neighbor_configure`), event ingest (`manager_rtnl_process_neighbor`), cleanup (`link_drop_unmanaged_neighbors`, `link_drop_static_neighbors`), parser (`config_parse_neighbor_section`).
- **Dependencies**: rtnetlink message builders/parsers, request queue, `Link`/`Network` stores (`set`, `ordered_hashmap`), config section infra.
- **Integration role**: Converts config sections into permanent kernel neighbors and keeps internal state aligned with kernel add/del notifications.
- **Risks**: Dual ownership model (`network` template vs `link` runtime) can be error-prone; dedup/mark/remove logic depends on strict hash equality; unsupported families intentionally ignored.
- **Study notes**: Trace static config flow: parse -> verify/dedup -> enqueue -> netlink ACK -> state transitions.

## FILE: `sources/base-system/systemd/src/network/networkd-neighbor.h`

- **Purpose**: Neighbor object definition and exported APIs.
- **Important symbols/configuration**: `Neighbor` struct fields (source/state/refcount, dst + ll addr), management APIs (`neighbor_get/remove`, drop/request helpers), parser enum (`NeighborConfParserType`).
- **Dependencies**: address/hw helpers, forward declarations, config-state macros.
- **Integration role**: Shared type contract across parser, link config engine, and rtnl event processor.
- **Risks**: Minimal in header; correctness depends on consistent state transitions implemented in `.c`.
- **Study notes**: Keep enum values aligned with `config_parse_neighbor_section` table.

## FILE: `sources/base-system/systemd/src/network/networkd-netlabel.c`

- **Purpose**: Applies/removes NetLabel security context rules for configured addresses through generic netlink (`NETLBL_NLTYPE_UNLABELED_NAME`).
- **Important symbols/configuration**: `netlabel_command()`, async callback `netlabel_handler()`, public hooks `address_add_netlabel()` / `address_del_netlabel()`.
- **Dependencies**: `sd-netlink` genl APIs, address/netmask helpers, `Link` manager genl handle, netlink async callback plumbing.
- **Integration role**: Called from address lifecycle so per-address `NetLabel=` policy reaches kernel.
- **Risks**: Exact-match removal requirement is handled by explicit masking; any mismatch in mask/address normalization could leave stale rules.
- **Study notes**: Note kernel asymmetry documented in code comment (add path masks internally; delete needs exact masked tuple).

## FILE: `sources/base-system/systemd/src/network/networkd-netlabel.h`

- **Purpose**: Small public interface for NetLabel address hooks.
- **Important symbols/configuration**: `address_add_netlabel`, `address_del_netlabel`.
- **Dependencies**: `networkd-forward.h`.
- **Integration role**: Included by address management code to invoke NetLabel side effects.
- **Risks**: None in header.
- **Study notes**: Behavior entirely in `.c`; header is stable hook surface.

## FILE: `sources/base-system/systemd/src/network/networkd-network-bus.c`

- **Purpose**: Exposes `Network` objects on D-Bus (`org.freedesktop.network1.Network`) with match/config metadata.
- **Important symbols/configuration**: `network_vtable`, `property_get_hw_addrs()`, object path encoding `network_bus_path()`, discovery hooks `network_node_enumerator()` and `network_object_find()`, exported `network_object`.
- **Dependencies**: `sd-bus`, manager network registry, string/vector utilities, bus object framework.
- **Integration role**: Introspection/control-plane surface for clients querying loaded `.network` definitions.
- **Risks**: Low; mostly data exposure. Path encode/decode must stay consistent with naming.
- **Study notes**: Compare exposed properties with `Network` struct fields to understand user-visible API coverage.

## FILE: `sources/base-system/systemd/src/network/networkd-network-bus.h`

- **Purpose**: Header for network D-Bus object implementation hooks.
- **Important symbols/configuration**: `network_object`, `network_node_enumerator`, `network_object_find`.
- **Dependencies**: `networkd-forward.h`.
- **Integration role**: Registration point consumed by bus setup code.
- **Risks**: None in header.
- **Study notes**: Pair with `networkd-network-bus.c` for full D-Bus object lifecycle.

## FILE: `sources/base-system/systemd/src/network/networkd-network-gperf.gperf`

- **Purpose**: Master parser dispatch table mapping `.network` `Section.Key` strings to parse functions, parse-type hints, and target offsets in `Network`/sub-objects.
- **Important symbols/configuration**: gperf declarations (`network_network_gperf_lookup/hash`), huge key map including `Neighbor.*`, `IPv6AcceptRA.*`, `Address.NetLabel`, DHCP/DNS/Route/QDisc sections, plus backward-compat aliases.
- **Dependencies**: broad include surface across networkd subsystems; generated code relies on `ConfigPerfItem` and parser helpers.
- **Integration role**: Central integration nexus from text config to typed runtime state; feeds modules like NDisc, Neighbor, NetLabel via specific parser entries.
- **Risks**: High blast radius for key/offset/parser mismatches; deprecation aliases can hide behavior changes; offsets require struct layout consistency.
- **Study notes**: For this work item, focus on entries tied to analyzed modules: `Neighbor.*`, `IPv6AcceptRA.*` (including `DHCPv6Client`, allow/deny lists, tokens, netlabel), and `Address.NetLabel`.

