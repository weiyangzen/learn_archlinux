# Research: sources/base-system/systemd/src/network/networkd-routing-policy-rule.h

Source group: `group-008743-d52b5fb01114`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/network/networkd-route-nexthop.c`
- **Purpose:** Implements route nexthop lifecycle, normalization, hashing/comparison, config parsing, and netlink encode/decode for single-path, multipath, and `RTA_NH_ID`-based routes.
- **Important symbols/config:** `route_attach_to_nexthop()`, `route_adjust_nexthops()`, `route_nexthops_set_netlink_message()`, `route_nexthops_read_netlink_message()`, `route_section_verify_nexthops()`, parsers `config_parse_gateway()`, `config_parse_route_nexthop()`, `config_parse_multipath_route()`.
- **Dependencies:** Strongly coupled to `Route`, `NextHop`, `Link`, `Manager`, netlink helpers (`sd-netlink`, `rtattr_*`), `ordered_set`/`set`, addr parsing (`in_addr_*`), and readiness logic (`gateway_is_ready()` from route util).
- **Integration role:** Acts as the nexthop bridge between config input, in-memory route identity (hash/compare), runtime readiness checks, and kernel RTNL representation (`RTA_GATEWAY`, `RTA_VIA`, `RTA_MULTIPATH`, `RTA_NH_ID`).
- **Risks / suspicious spots:** `route_nexthops_compare_func()` multipath branch appears to query `ordered_set_get(a->nexthops, nh)` instead of `b->nexthops`; this effectively self-compares and may collapse distinctions. `multipath_routes_needs_adjust()` checks `route->nexthop.ifindex` inside a loop over `route->nexthops`, which looks inconsistent with intent.
- **Study notes:** Weight semantics are kernel-facing (`0..255` stored as `ip weight - 1`); device-only nexthops are intentionally supported (no gateway, interface-only). Verification enforces exclusivity among `NextHopId=`, `Gateway=`, `MultiPathRoute=`, and reject types.

## `sources/base-system/systemd/src/network/networkd-route-nexthop.h`
- **Purpose:** Public API/types for route nexthop handling in networkd.
- **Important symbols/config:** `RouteNextHop` struct (`family`, `gw`, `weight`, `ifindex`, `ifname`), `ROUTE_NEXTHOP_NULL`, and function contracts for copy/adjust/readiness/string/netlink/verification/parser paths.
- **Dependencies:** `in-addr-util.h`, forward decls from `networkd-forward.h`, `sd_netlink_message`, `Manager`, `Link`, `Route`.
- **Integration role:** Central interface used by `networkd-route.c` for duplication, request shaping, netlink marshaling, and config validation.
- **Risks:** Header exposes many cross-module entry points; changes to hash/compare semantics here have broad deduplication effects.
- **Study notes:** `ifname` is documented as config-owned usage; runtime should converge to `ifindex` before configure.

## `sources/base-system/systemd/src/network/networkd-route-util.c`
- **Purpose:** Route utility layer: capacity limits, reject classification, gateway/uplink discovery, reachability checks, and route table/protocol/scope/flags conversion/parsing.
- **Important symbols/config:** `routes_max()`, `route_is_reject()`, `gateway_is_ready()`, `manager_find_uplink()`, `link_address_is_reachable()`, `manager_get_route_table_from_string()/to_string()`, `config_parse_route_table_names()`.
- **Dependencies:** Manager/link/address/route sets, sysctl (`route/max_size`), string-table machinery, parse helpers, route/address readiness checks.
- **Integration role:** Shared policy/lookup primitives consumed by route and routing-rule pipelines, especially readiness gating and table-name mapping.
- **Risks:** `routes_max()` caches thread-locally once; runtime sysctl changes won’t be reflected. Readiness behavior differs when `manage_foreign_routes` is false (falls back to address-based reachability), which can change decisions across deployments.
- **Study notes:** Builtin table names (`main/local/default`) are protected from override; user table mappings are bi-directional hashmaps with conflict handling.

## `sources/base-system/systemd/src/network/networkd-route-util.h`
- **Purpose:** Exposes route utility API and string-table lookup declarations.
- **Important symbols/config:** readiness/reachability APIs, route type reject helpers, table conversion APIs, parser prototype for `RouteTable=`.
- **Dependencies:** forward types (`Link`, `Manager`, `Route`, `Address`) and generated string lookup macros.
- **Integration role:** Common include for route/rule/config codepaths needing conversions and reachability logic.
- **Risks:** API consumers must respect family assumptions (`AF_INET/AF_INET6`) in reachability functions.
- **Study notes:** `link_has_default_gateway()` is an inline convenience wrapper over `link_find_default_gateway()`.

## `sources/base-system/systemd/src/network/networkd-route.c`
- **Purpose:** Core route object lifecycle and state machine: create/parse/verify, request queueing, netlink configure/remove, RTNL event ingestion, route mark/sweep cleanup.
- **Important symbols/config:** `route_new_static()`, `route_dup()`, `link_request_route()`, `route_process_request()`, `manager_rtnl_process_route()`, `link_drop_routes()`, `route_can_update()`, `route_section_verify()`, `config_parse_route_section()`.
- **Dependencies:** Route nexthop/metric modules, manager/link/network/request queue, netlink RTM route APIs, DHCPv4/IPv6 connectivity hooks, VRF and WireGuard route sources.
- **Integration role:** Central orchestrator connecting static config and dynamic kernel route notifications into a deduplicated in-memory route set with async request tracking.
- **Risks:** Known TODOs indicate gaps (`link_forget_routes()` multipath handling; route type subsets). Semantics around IPv6 multipath being split into per-path requests and later recomposed are subtle and easy to regress.
- **Study notes:** Hash/compare logic intentionally mirrors kernel route identity rules and differs by family (IPv4 includes metrics in identity; IPv6 mostly nexthop-centric). Requeue path exists specifically to adjust unresolved nexthop fields before enqueue.

## `sources/base-system/systemd/src/network/networkd-route.h`
- **Purpose:** Declares `Route` model and public APIs for route lifecycle, requesting, dropping, processing, and config parsing.
- **Important symbols/config:** `Route` fields map to rtmsg + attributes + nexthops + metrics + lifetime/flags; parser enum `RouteConfParserType`; state helpers via `DEFINE_NETWORK_CONFIG_STATE_FUNCTIONS`.
- **Dependencies:** pulls in metric and nexthop headers, forward declarations, and utility macros.
- **Integration role:** Contract shared by network config parser, route manager, serializer, and link orchestration code.
- **Risks:** Mixed ownership fields (`manager/network/wireguard`) require strict detach invariants; struct changes can break hashing/equality assumptions in sets/requests.
- **Study notes:** `gateway_onlink` tristate and multiple `_set` flags drive post-parse normalization in `route_section_verify()`.

## `sources/base-system/systemd/src/network/networkd-routing-policy-rule.c`
- **Purpose:** Implements routing policy rule (RPDB) object management, parsing/verification, async configure/remove, dedupe, priority allocation, and RTNL rule processing.
- **Important symbols/config:** `routing_policy_rule_hash_func()/compare`, `routing_policy_rule_acquire_priority()`, `routing_policy_rule_set_netlink_message()`, `manager_rtnl_process_rule()`, `link_request_static_routing_policy_rules()`, parser `config_parse_routing_policy_rule()`.
- **Dependencies:** fib rule kernel API (`linux/fib_rules.h`), manager/link/request queue, route table name utilities (`manager_get_route_table_*`), config parser helpers, set/hashmap infra.
- **Integration role:** RPDB counterpart to route management, with similar state transitions (`requesting/configuring/configured/removing`) and mark/unmark drop logic during reconfiguration.
- **Risks:** Priority auto-allocation depends on a global scan across existing rules, queued requests, and network configs; collisions are guarded but behavior under heavy concurrent updates is complex. `FRA_PROTOCOL` absence is treated as critical and drops message processing.
- **Study notes:** `Family=both` is modeled as duplicated v4+v6 requests unless family is explicitly fixed; update-in-place is restricted (e.g., permanent/invert flags and `goto` target immutability).

## `sources/base-system/systemd/src/network/networkd-routing-policy-rule.h`
- **Purpose:** Declares `RoutingPolicyRule` data model and external APIs for rule request/drop/process workflows.
- **Important symbols/config:** Struct fields directly map to `fib_rule_hdr` + FRA attributes (`from/to`, marks, table, ports, UID range, protocol, action/goto, suppress fields).
- **Dependencies:** `in-addr-prefix-util.h`, `linux/fib_rules.h`, networkd forward/util headers.
- **Integration role:** Shared contract for parser, manager runtime, and link-level orchestration.
- **Risks:** `address_family` vs resolved `family` duality is subtle; verification must resolve contradictions before runtime.
- **Study notes:** Includes config parser enum `RoutingPolicyRuleConfParserType` for declarative parser table indexing.

## `sources/base-system/systemd/src/network/networkd-serialize.c`
- **Purpose:** Persists/restores runtime networkd state (interfaces/addresses, nexthops, routes) via JSON in memfd passed through notify fd store.
- **Important symbols/config:** `manager_serialize()`, `manager_set_serialization_fd()`, `manager_deserialize()`, per-object deserializers `manager_deserialize_link()/nexthop()/route()`.
- **Dependencies:** `sd-json`, memfd/notify helpers, address/nexthop/route lookup APIs, `*_append_json()` producers from peer modules.
- **Integration role:** Restart continuity path: converts selected runtime objects from FOREIGN to preserved source/provider metadata after daemon restart.
- **Risks:** Route deserialization schema models a single nexthop (`Gateway`, `InterfaceIndex`, `NextHopID`) and metric blob; multipath route reconstruction is not visible here. Deserializer tolerates “already removed” objects, so persistence is best-effort.
- **Study notes:** Strict size checks guard family/address compatibility; unknown/invalid records are logged and skipped rather than hard-failing full restore.

## `sources/base-system/systemd/src/network/networkd-serialize.h`
- **Purpose:** Minimal API for manager state serialization plumbing.
- **Important symbols/config:** `manager_serialize()`, `manager_set_serialization_fd()`, `manager_deserialize()`.
- **Dependencies:** manager forward declarations only.
- **Integration role:** Enables handoff between runtime and service-manager fd store.
- **Risks:** Contract assumes fd name prefix `manager-serialization`; mismatches are rejected.
- **Study notes:** Small surface area; behavior details live entirely in `.c`.

