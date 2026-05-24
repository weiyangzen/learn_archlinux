# Research: sources/base-system/systemd/src/network/networkd-ipv6-proxy-ndp.c

Source group: `group-008739-bd028c7ecf25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/network/networkd-ipv4acd.c`
- **Purpose:** Manages per-address IPv4 Address Conflict Detection (ACD) clients (`sd_ipv4acd`) for static and DHCPv4 addresses, including lifecycle, start/stop, and conflict handling.
- **Important symbols/config:** `link_ipv4acd_supported()`, `address_ipv4acd_enabled()`, `ipv4acd_configure()`, `on_acd()`, `ipv4acd_check_mac()`; gating by link type (`ARPHRD_ETHER`), non-loopback, valid MAC, non-`vrf`, non-ipvlan L3/L3S.
- **Dependencies:** `sd-ipv4acd`, `sd-dhcp-client`, `networkd-address`, `networkd-dhcp4`, `networkd-link`, `networkd-manager`, hashmap keyed by `Address`.
- **Integration role:** Binds ACD state to `Link->ipv4acd_by_address`; reacts to `BIND/CONFLICT/STOP` events by removing static addresses or declining/dropping DHCP lease.
- **Risks:** On conflict, behavior diverges by source (static vs DHCP); subtle state risks if address removal/request cancellation semantics change. Assumes address key lookup in hashmap remains consistent.
- **Study notes:** Key invariant: IPv4 non-ACD addresses are treated as “bound” (`ipv4acd_bound` returns true if no client). `address_remove()` (not `address_remove_and_cancel()`) is intentionally used to avoid bad configured-state edge cases.

## `sources/base-system/systemd/src/network/networkd-ipv4acd.h`
- **Purpose:** Public interface for IPv4 ACD support checks and client lifecycle on links.
- **Important symbols/config:** `link_ipv4acd_supported/enabled`, `ipv4acd_configure/detach/start/stop/update_mac/set_ifname`, `ipv4acd_bound`.
- **Dependencies:** `networkd-forward.h` types (`Link`, `Address`).
- **Integration role:** Contract used by other networkd components to orchestrate ACD per address/link.
- **Risks:** API consumer must call with valid link/address lifetimes; no extra safety wrappers here.
- **Study notes:** Good entry point for call graph tracing into `.c` behavior.

## `sources/base-system/systemd/src/network/networkd-ipv4ll.c`
- **Purpose:** Controls IPv4 link-local (169.254/16) acquisition and address installation/removal via `sd_ipv4ll`.
- **Important symbols/config:** `link_ipv4ll_enabled()`, `ipv4ll_configure/start/update_mac`, `ipv4ll_handler()`, `ipv4ll_set_address()`, `config_parse_ipv4ll`, `config_parse_ipv4ll_address`; `IPV4LL_ROUTE_METRIC`.
- **Dependencies:** `sd-ipv4ll`, `sd-event`, `networkd-address`, `networkd-link`, `networkd-manager`, `networkd-ipv4acd` (reuses support checks).
- **Integration role:** Creates link-local address objects, requests kernel address config, handles conflict by remove + restart, supports preserving existing foreign IPv4LL under `KeepConfiguration=dynamic`.
- **Risks:** Event sequencing (`STOP/CONFLICT/BIND`) must match address state flags; startup reconfiguration may remove/reclaim addresses unexpectedly if config toggles.
- **Study notes:** Address selection precedence is explicit: existing IPv4LL source > configured start address > adopted foreign dynamic address.

## `sources/base-system/systemd/src/network/networkd-ipv4ll.h`
- **Purpose:** Declares IPv4LL control and parser interfaces.
- **Important symbols/config:** `IPV4LL_ROUTE_METRIC`, `ipv4ll_configure/start/update_mac`, `link_drop_ipv4ll_config`, parser prototypes.
- **Dependencies:** `networkd-forward.h`.
- **Integration role:** Shared API for link management and config parser wiring.
- **Risks:** Minimal; correctness depends on `.c` implementation and caller ordering.
- **Study notes:** `link_drop_ipv4ll_config()` is key for reconfiguration transitions between `.network` files.

## `sources/base-system/systemd/src/network/networkd-ipv6-proxy-ndp.c`
- **Purpose:** Parses and applies static IPv6 Proxy NDP entries (neighbor proxy records) via netlink.
- **Important symbols/config:** `network_adjust_ipv6_proxy_ndp()`, `link_request_static_ipv6_proxy_ndp_addresses()`, `config_parse_ipv6_proxy_ndp_address()`, `ipv6_proxy_ndp_address_configure()`.
- **Dependencies:** `sd-netlink`, request queue (`link_queue_request_safe`), `set`, link state/readiness helpers.
- **Integration role:** Validates feature availability (kernel IPv6 support + `IPv6ProxyNDP=` enabled), queues per-address RTM_NEWNEIGH requests with `NTF_PROXY`, tracks completion counters.
- **Risks:** Async request bookkeeping (`static_ipv6_proxy_ndp_messages`) must remain accurate or readiness signaling may be wrong.
- **Study notes:** Empty parser value clears entire configured set; ANY (`::`) addresses are explicitly rejected.

## `sources/base-system/systemd/src/network/networkd-ipv6-proxy-ndp.h`
- **Purpose:** Public API for IPv6 proxy NDP adjustment, request, and config parsing.
- **Important symbols/config:** `network_adjust_ipv6_proxy_ndp`, `link_request_static_ipv6_proxy_ndp_addresses`, parser prototype.
- **Dependencies:** `networkd-forward.h`.
- **Integration role:** Called during network config normalization and link configuration stages.
- **Risks:** None in header; behavior depends on caller invoking adjust phase before apply phase.
- **Study notes:** Keep ordering in mind: normalize config first, then queue per-link requests.

## `sources/base-system/systemd/src/network/networkd-ipv6ll.c`
- **Purpose:** Determines IPv6 link-local enablement and configures IPv6 LL address generation mode and stable secret behavior.
- **Important symbols/config:** `link_ipv6ll_enabled(_harder)`, `network_has_static_ipv6ll_address`, `link_get_ipv6ll_addrgen_mode`, `ipv6ll_addrgen_mode_fill_message`, `link_update_ipv6ll_addrgen_mode`, `link_set_ipv6ll_stable_secret`, `link_set_ipv6ll_addrgen_mode`.
- **Dependencies:** netlink parsing/writing, sysctl writes, machine-ID app-specific derivation, siphash.
- **Integration role:** Bridges networkd config to kernel IPv6 addr-gen controls (`addr_gen_mode`, `stable_secret`) and tracks current mode from link netlink updates.
- **Risks:** Mode mismatch between desired/current values can cause address churn; stable secret derivation depends on machine-id availability and interface naming stability.
- **Study notes:** Default mode resolution order: explicit `IPv6LinkLocalAddressGenerationMode` > explicit stable secret presence > EUI64.

## `sources/base-system/systemd/src/network/networkd-ipv6ll.h`
- **Purpose:** Declares IPv6 link-local mode enum and related control/parser APIs.
- **Important symbols/config:** `IPv6LinkLocalAddressGenMode` enum mapping kernel constants; lookup/parser declarations.
- **Dependencies:** `linux/if_link.h`, `networkd-forward.h`.
- **Integration role:** Type-safe boundary for configuration/state exchange around IPv6 LL generation.
- **Risks:** Enum typo in name (`ADDRESSS`) is consistent in code but can be confusing when searching.
- **Study notes:** Use string table helpers for parsing/printing instead of hand-written mappings elsewhere.

## `sources/base-system/systemd/src/network/networkd-json.c`
- **Purpose:** Builds comprehensive JSON views for links and manager state (addresses, routes, DNS, DHCP, LLDP, etc.) for describe/serialization paths.
- **Important symbols/config:** `link_build_json()`, `manager_build_json()`, `addresses_append_json`, `nexthops_append_json`, `routes_append_json`, many per-domain append helpers.
- **Dependencies:** `sd-json` APIs, DHCP/DHCP6 internals, networkd routing/address objects, udev/device metadata, resolver/NDISC data.
- **Integration role:** Central data marshalling layer used by D-Bus/Varlink describe operations and persistence-related serialization modes.
- **Risks:** Large surface for schema drift and backward-compat fields (e.g., `Usec`/`USec` duplicates); conditional source merging can expose subtle precedence bugs.
- **Study notes:** Distinguish “serializing” mode from runtime describe mode; filtering differs for foreign/unready objects and field richness.

## `sources/base-system/systemd/src/network/networkd-json.h`
- **Purpose:** Exposes JSON builder entry points for link/manager and core collections.
- **Important symbols/config:** `link_build_json`, `manager_build_json`, append helpers for addresses/nexthops/routes.
- **Dependencies:** `networkd-forward.h`.
- **Integration role:** Lightweight interface consumed by bus/varlink frontends and possibly state serialization paths.
- **Risks:** None in header; schema compatibility managed in `.c`.
- **Study notes:** Start here to locate top-level JSON APIs quickly.

## `sources/base-system/systemd/src/network/networkd-link-bus.c`
- **Purpose:** Implements D-Bus object, properties, and methods for `org.freedesktop.network1.Link` management.
- **Important symbols/config:** setters (`SetNTP`, `SetDNS`, `SetDomains`, `SetLLMNR`, etc.), reverts, renew/force-renew, reconfigure, `Describe`; `verify_managed_link`; `link_vtable`.
- **Dependencies:** `sd-bus`, polkit async checks, link state persistence (`link_save_and_clean_full`), JSON builder (`link_build_json`), DHCP controls.
- **Integration role:** Runtime control plane for per-link mutable settings, permission-gated via polkit; exposes status properties and JSON describe endpoint.
- **Risks:** Must maintain strict input validation and cleanup on partial failures (notably DNS server array ownership path). Policy/action strings must match configured polkit actions.
- **Study notes:** Most mutators follow common pattern: validate input -> polkit async -> update in-memory override -> persist state -> method return.

## `sources/base-system/systemd/src/network/networkd-link-bus.h`
- **Purpose:** Header for link D-Bus object discovery, property getters, and method handlers.
- **Important symbols/config:** `link_object`, `link_bus_path`, enumerator/find functions, `link_send_changed`.
- **Dependencies:** `networkd-forward.h`.
- **Integration role:** Connects object implementation to broader bus object framework.
- **Risks:** Method/property declarations must stay in sync with `.c` vtable and signatures.
- **Study notes:** Useful map of externally visible Link bus operations.

## `sources/base-system/systemd/src/network/networkd-link-varlink.c`
- **Purpose:** Implements varlink equivalents for link describe/up/down/renew/force-renew/reconfigure.
- **Important symbols/config:** `dispatch_link()` with `DispatchLinkFlag`; `vl_method_link_*`; async polkit verification for privileged operations.
- **Dependencies:** `sd-varlink`, `networkd-json`, DHCP/server hooks, link reconfiguration and setlink logic.
- **Integration role:** Alternative control plane mirroring key D-Bus operations with JSON-structured parameters and varlink error semantics.
- **Risks:** Parameter consistency checks (`ifindex` + `ifname`) and mandatory-link behavior must remain exact; async reply path for reconfigure must not double-reply.
- **Study notes:** `dispatch_link` is reusable core for argument parsing + lookup + optional polkit fields.

## `sources/base-system/systemd/src/network/networkd-link-varlink.h`
- **Purpose:** Declares varlink dispatch flags and link method handlers.
- **Important symbols/config:** `DispatchLinkFlag` (`POLKIT`, `MANDATORY`), `dispatch_link`, `vl_method_link_*`.
- **Dependencies:** `networkd-forward.h`.
- **Integration role:** Interface boundary between varlink method table registration and implementation.
- **Risks:** Low; primary concern is declaration/implementation drift.
- **Study notes:** Start point for tracing varlink request handling into shared link operations.

