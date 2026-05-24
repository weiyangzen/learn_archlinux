# Research: sources/base-system/systemd/src/network/networkd-resolve-hook.c

Source group: `group-008742-5eb8faea4bff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/network/networkd-network.c`
- **Purpose:** Core `.network` lifecycle: parse files, initialize defaults, verify/sanitize config, resolve referenced `NetDev`s, and reload/update `Manager->networks`.
- **Important symbols/config:** `network_load_one()`, `network_verify()`, `network_reload()`, `network_resolve_netdev_one()`, `network_resolve_stacked_netdevs()`, `manager_build_dhcp_pd_subnet_ids()`, parser helpers like `config_parse_keep_configuration()`, `config_parse_required_for_online()`.
- **Dependencies:** Heavy cross-module coupling (`networkd-address/route/nexthop/radv/ndisc/dhcp`, `conf-parser`, `condition`, `netdev`, `qdisc`, `sr-iov`).
- **Integration role:** Central bridge between static config parsing and runtime policy normalization before per-link configuration begins.
- **Risks:** Many “warn-and-continue” paths can hide invalid config; policy interactions are non-trivial (`KeepMaster`, `ActivationPolicy`, `RequiredForOnline`, deprecated `CriticalConnection`); freeing name fields after resolution makes debugging parser/verify order important.
- **Study notes:** Trace flow as `config_parse_many_full()` → defaults/postprocessing (`network_adjust_*`) → `network_drop_invalid_*()` → manager map insertion/reload dedup (`stats_by_path_equal`, `network_netdev_equal`).

## FILE: `sources/base-system/systemd/src/network/networkd-network.h`
- **Purpose:** Defines `Network` object model and public APIs for load/reload/verify and parser entry points.
- **Important symbols/config:** `KeepConfiguration`, `ActivationPolicy`, very large `struct Network` (DHCPv4/v6, RA, NDisc, bridge, sysctl, DNS/NTP, ModemManager, static objects by section).
- **Dependencies:** Includes most networkd subsystems; this is a central type dependency hub.
- **Integration role:** Shared state contract used by parser code, link configuration, protocol engines, and cleanup logic.
- **Risks:** High struct complexity with many tristate/invalid sentinel fields (`-1`, `_INVALID`) increases chance of inconsistent defaults or missed reset paths.
- **Study notes:** Map fields by section (`[Link]`, `[Network]`, `[DHCP*]`, `[IPv6SendRA]`, etc.) and compare against `network_load_one()` initializer for effective defaults.

## FILE: `sources/base-system/systemd/src/network/networkd-nexthop.c`
- **Purpose:** Full nexthop management: parse `[NextHop]`, validate, dedup, queue configure/remove, process rtnetlink updates, and maintain dependencies with routes/group members.
- **Important symbols/config:** `link_request_nexthop()`, `nexthop_configure()`, `manager_rtnl_process_nexthop()`, `network_drop_invalid_nexthops()`, `manager_build_nexthop_ids()`, `nexthop_section_verify()`.
- **Dependencies:** `sd-netlink`, request queue, route subsystem, manager/link state, sets/hashmaps.
- **Integration role:** Synchronizes declarative nexthop config with kernel nexthop objects and keeps route/nexthop graph coherent during churn.
- **Risks:** ID allocation/foreign-nexthop policy (`ManageForeignNextHops`) is subtle; group/blackhole constraints enforced partly in userspace and partly by kernel behavior assumptions; forget/remove flows can be hard to reason about under async events.
- **Study notes:** Follow state transitions (`requesting/configuring/configured/removing/removed`) plus two lookup modes (by explicit `Id=` vs “match existing by full config”).

## FILE: `sources/base-system/systemd/src/network/networkd-nexthop.h`
- **Purpose:** Nexthop data model and exported operations for requesting, removing, RTNL processing, and parser integration.
- **Important symbols/config:** `struct NextHop` fields (`id`, `group`, `blackhole`, `ifindex`, `gw`, `onlink`, dependency sets), `NextHopConfParserType`, `nexthop_netlink_handler_t`.
- **Dependencies:** Forward declarations (`Manager`, `Link`, `Request`) and network config-state helpers.
- **Integration role:** Contract consumed by route/link logic and parser tables.
- **Risks:** Mixed ownership (`network` vs `manager`) and optional IDs (`id==0`) require careful lifecycle handling.
- **Study notes:** Pair this with `nexthop_detach_impl()` and parser verify logic to understand ownership transitions.

## FILE: `sources/base-system/systemd/src/network/networkd-ntp.c`
- **Purpose:** NTP-related policy helpers and parser for NTP server lists in network config.
- **Important symbols/config:** `link_get_use_ntp()` (protocol-specific + compat fallback), `config_parse_ntp()`.
- **Dependencies:** domain/address validation (`dns_name_is_valid_or_address`), tokenization (`extract_first_word`), `strv`.
- **Integration role:** Supplies normalized NTP server list and enablement policy for DHCPv4/v6-derived settings.
- **Risks:** Server-count guard checks `strv_length(*l) > MAX_NTP_SERVERS` before append, which may permit one extra entry beyond intended cap.
- **Study notes:** Behavior precedence is per-protocol setting → compat setting → default `true`.

## FILE: `sources/base-system/systemd/src/network/networkd-ntp.h`
- **Purpose:** Public declarations for NTP policy helper and parser hook.
- **Important symbols/config:** `link_get_use_ntp()`, `config_parse_ntp()`.
- **Dependencies:** `networkd-forward.h`.
- **Integration role:** Lightweight interface used by parser tables and link runtime logic.
- **Risks:** Minimal here; behavior risk is in `.c`.
- **Study notes:** Use as entrypoint map only.

## FILE: `sources/base-system/systemd/src/network/networkd-queue.c`
- **Purpose:** Generic async request queue engine for networkd operations plus separate remove-request queue.
- **Important symbols/config:** `request_new()`, `manager_process_requests()`, `request_call_netlink_async()`, `remove_request_add()`, `manager_process_remove_requests()`.
- **Dependencies:** `ordered_set`, `sd-netlink`, manager/link lifecycles, type-specific hash/compare callbacks.
- **Integration role:** Core orchestration layer that deduplicates, rate-limits, and sequences config actions across all subsystems.
- **Risks:** Subtle lifetime/refcount patterns (`waiting_reply`, callback destroy, detach-on-failure); queue iteration intentionally breaks on mutation and new enqueue flags.
- **Study notes:** Understand two queues: normal requests blocked when remove queue non-empty; remove requests still processed during terminating/restarting states.

## FILE: `sources/base-system/systemd/src/network/networkd-queue.h`
- **Purpose:** Queue API/types/macros for submitting and processing requests.
- **Important symbols/config:** `RequestType`, `struct Request`, `link_queue_request_safe` macro, `RemoveRequest` and helper macros (`link_remove_request_add`, `manager_remove_request_add`).
- **Dependencies:** forward types and `netif-sriov` for enum offsets.
- **Integration role:** Shared contract all subsystems use to integrate with central request scheduler.
- **Risks:** Macro-based typed casts hide complexity; misuse of hash/compare/free callbacks can corrupt dedup semantics.
- **Study notes:** `REQUEST_TYPE_*` taxonomy is useful for tracing logs and runtime behavior.

## FILE: `sources/base-system/systemd/src/network/networkd-radv.c`
- **Purpose:** IPv6 Router Advertisement (RA) configuration/runtime: parse RA-related sections, validate prefixes, configure `sd-radv`, and manage dynamic RA behavior.
- **Important symbols/config:** `network_adjust_radv()`, `link_request_radv()`, `radv_start()`, `radv_configure()`, prefix parsers (`config_parse_prefix*`, `config_parse_route_prefix*`, `config_parse_pref64_prefix*`), DNS/domain RA parsers.
- **Dependencies:** `sd-radv`, DHCP-PD, address generation/token logic, link readiness, DNS/domain utils.
- **Integration role:** Connects static RA config and DHCP-PD-derived prefixes to live RA daemon state on links.
- **Risks:** Auto-uplink selection errors can be intentionally swallowed; prefix validation mutates behavior (`assign=false` for prefixlen>64); RA enablement depends on IPv6LL/multicast/link state interplay.
- **Study notes:** Track readiness gate (`radv_is_ready_to_configure`) and distinction between static RA data vs runtime-generated delegated prefixes.

## FILE: `sources/base-system/systemd/src/network/networkd-radv.h`
- **Purpose:** RA enums, prefix structs, and public APIs/parser declarations.
- **Important symbols/config:** `RADVPrefixDelegation`, `Prefix`, `RoutePrefix`, `Prefix64`, parse prototypes and runtime controls (`radv_start`, `radv_add_prefix`).
- **Dependencies:** `ndisc-option.h`, forward declarations.
- **Integration role:** Shared interface between parser, link state machine, and RA runtime logic.
- **Risks:** Bitflag semantics (`STATIC`, `DHCP6`, `BOTH`) require careful interpretation in callers.
- **Study notes:** Pair with `network_adjust_radv()` to see when delegation flags are reduced/disabled.

## FILE: `sources/base-system/systemd/src/network/networkd-resolve-hook.c`
- **Purpose:** Implements varlink resolve hook server so resolved can query networkd-local lease domains and synthetic A records.
- **Important symbols/config:** `manager_varlink_init_resolve_hook()`, `vl_method_query_filter()`, `vl_method_resolve_record()`, `manager_notify_hook_filters()`.
- **Dependencies:** `sd-varlink`, `sd-json`, DNS object helpers, DHCP server lease lookup, manager link inventory.
- **Integration role:** Exposes dynamic per-link local lease domains to systemd-resolved and answers authoritative local lease queries.
- **Risks:** Returns authoritative `NXDOMAIN` for matched local domains without address/type hit; only A-record synthesis from DHCPv4 lease data; per-query scans all links/domains.
- **Study notes:** Two behaviors: `QueryFilter` (subscription-capable domain list) and `ResolveRecord` (inline authoritative answer/continue fallback).

## FILE: `sources/base-system/systemd/src/network/networkd-resolve-hook.h`
- **Purpose:** Public interface for resolve-hook notifications and server initialization.
- **Important symbols/config:** `manager_notify_hook_filters()`, `manager_varlink_init_resolve_hook()`.
- **Dependencies:** forward manager type.
- **Integration role:** Hook points used by manager lifecycle and domain-list change events.
- **Risks:** Minimal at header level.
- **Study notes:** Functional behavior is entirely in `.c`.

## FILE: `sources/base-system/systemd/src/network/networkd-route-metric.c`
- **Purpose:** Route metric container logic: copy/free/hash/compare, parser-backed setters, and netlink encode/decode of `RTA_METRICS`.
- **Important symbols/config:** `route_metric_set_full()`, `route_metric_can_update()`, `route_metric_set_netlink_message()`, `route_metric_read_netlink_message()`, `config_parse_route_metric()`.
- **Dependencies:** netlink APIs, route objects, parser helpers, siphash.
- **Integration role:** Normalizes advanced per-route transport metrics and preserves parser-vs-runtime override semantics (`metrics_set`).
- **Risks:** Update rules with `expiration_by_kernel` are intentionally narrow (mostly MTU + CC algo), which can surprise if caller expects full mutation; attr-indexed dynamic arrays require strict bounds discipline.
- **Study notes:** Important distinction: `metrics` stores values, `metrics_set` tracks explicit config so runtime defaults do not override user intent.

## FILE: `sources/base-system/systemd/src/network/networkd-route-metric.h`
- **Purpose:** Route metric type/API declarations for route subsystem.
- **Important symbols/config:** `RouteMetric` fields (`metrics`, `metrics_set`, `tcp_congestion_control_algo`), helpers (`set/get/copy/hash/compare/read/write`).
- **Dependencies:** forward declarations and netlink-facing callers.
- **Integration role:** Shared contract between parser, route comparison/update logic, and rtnetlink marshalling.
- **Risks:** Caller must invoke `route_metric_done()` to avoid leaks for dynamic arrays/string.
- **Study notes:** `ROUTE_METRIC_NULL` is the zero-init baseline used by route objects.

