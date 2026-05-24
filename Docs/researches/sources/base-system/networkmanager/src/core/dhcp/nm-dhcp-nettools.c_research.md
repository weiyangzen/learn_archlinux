# Research: sources/base-system/networkmanager/src/core/dhcp/nm-dhcp-nettools.c

Source group: `group-003964-011e9dbf6802`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `nm-dhcp-nettools.c`
- **Purpose:** Implements `NMDhcpClient` IPv4 backend using `n-dhcp4` (“nettools”) and translates raw lease/events into NetworkManager `NML3ConfigData`.
- **Important symbols/config:**
  - GObject type: `NMDhcpNettools`, factory `_nm_dhcp_client_factory_nettools`.
  - Core lifecycle: `ip4_start()`, `_accept()`, `decline()`, `stop()`, `dispose()`.
  - Lease conversion: `lease_to_ip4_config()` plus helpers (`lease_parse_address`, `lease_parse_routes`, `lease_parse_search_domains`, `lease_parse_private_options`).
  - Event engine: `dhcp4_event_cb()` -> `n_dhcp4_client_dispatch()` -> `dhcp4_event_pop_all_events()` -> `dhcp4_event_handle()`.
  - IPv6-only-preferred interop: `dhcp4_handle_ipv6_only()` and option `NM_DHCP_OPTION_DHCP4_IPV6_ONLY_PREFERRED`.
  - Route precedence is explicitly encoded: option 121 > 249 > 33, and classless suppresses router/static defaults per RFC logic.
- **Dependencies:**
  - External library: `n-dhcp4` client/probe/lease API.
  - NM internals: `nm-dhcp-options`, `nm-dhcp-utils`, `nm-l3-config-data`, `nm-platform`, logging/helpers.
- **Integration role:** This is NM’s internal DHCPv4 engine for “internal/nettools” factories; outputs normalized options dictionary + L3 objects for higher layers.
- **Risks/edge cases:**
  - Heavy trust/assertions on `n-dhcp4` timing invariants (`basetime/lifetime`); unexpected library behavior can hard-fail in assert-enabled builds.
  - Complex event sequencing around deferred idle-pop (`dhcp4_event_pop_all_events_on_idle`) to avoid re-entrancy; fragile if callback ordering changes.
  - Lease parsing is permissive in some areas (escaped strings/raw private options) and strict in others; malformed server options may produce partial config.
  - Infiniband forces client-id even if configured “none”; behavior may surprise operators.
- **Study notes:** Follow control flow from `ip4_start()` to `N_DHCP4_CLIENT_EVENT_OFFER/GRANTED`; then inspect `lease_to_ip4_config()` to understand exactly which DHCP options become routes, DNS, proxy PAC, MTU, and internal lease metadata.

### `nm-dhcp-options.c`
- **Purpose:** Central registry/mapping of DHCP option metadata (v4/v6), option lookup, and option dictionary helper functions.
- **Important symbols/config:**
  - Option tables: `_nm_dhcp_option_dhcp4_options[144]`, `_nm_dhcp_option_dhcp6_options[18]`.
  - Sorted pointer indexes: `_sorted_options_4`, `_sorted_options_6` for binary search in `nm_dhcp_option_find()`.
  - Include flag (`include`) drives DHCP Parameter Request List population via `nm_dhcp_option_add_requests_to_options()`.
  - Helpers for canonical string insertion: `nm_dhcp_option_take_option`, `_add_option_u64`, `_add_option_in_addr`, `_add_option_utf8safe_escape`.
- **Dependencies:** GLib hash tables/strings, NM utility helpers, option enums from `nm-dhcp-options.h`.
- **Integration role:** Shared option-name contract across DHCP backends/parsers; ensures options end up in uniform key/value lease dictionaries.
- **Risks/edge cases:**
  - Manual maintenance burden: base arrays and `_sorted_options_*` must stay consistent.
  - `nm_dhcp_option_find()` assumes option always exists and asserts/unreachable on miss; unknown option use is a hard bug.
- **Study notes:** If adding an option, update enum + table + sorted index coherently; verify `include` semantics and request-order requirements (notably RFC3442 classless route ordering).

### `nm-dhcp-options.h`
- **Purpose:** Public internal header defining DHCP option enums, option struct, and API contract for option lookup/storage utilities.
- **Important symbols/config:**
  - Enums `NMDhcpOptionDhcp4Options`, `NMDhcpOptionDhcp6Options` include wire options and NM-internal synthetic options (`>=1024`).
  - `NM_DHCP_OPTION_REQPREFIX` and `nm_dhcp_option_request_string()` define key naming used in options hash tables.
  - Declares fixed-size extern arrays for v4/v6 option metadata.
- **Dependencies:** Consumed by DHCP backends (`nettools`, `systemd`) and utils/parser code.
- **Integration role:** Single source of numeric option IDs and dictionary key derivation, preventing backend-specific key drift.
- **Risks/edge cases:**
  - Enum/table count mismatch can cause out-of-bounds or wrong lookup assumptions.
  - Internal synthetic option IDs share namespace conceptually but are not wire options; misuse can cause protocol confusion.
- **Study notes:** Treat this header as ABI-like internal contract; changes ripple across parsing, request construction, and lease serialization.

### `nm-dhcp-systemd.c`
- **Purpose:** Implements `NMDhcpClient` IPv6 backend on `sd-dhcp6-client`, translating systemd lease data into NM L3 config/events.
- **Important symbols/config:**
  - GObject type `NMDhcpSystemd`; factories `_nm_dhcp_client_factory_systemd` and `_nm_dhcp_client_factory_internal` wire IPv6 to this backend.
  - Startup path: `ip6_start()` configures IAID/DUID, request options, prefix delegation, MUD URL, hostname/FQDN, callback, then starts client.
  - Lease conversion: `lease_to_ip6_config()` handles IAID, addresses, PD prefixes, DNS, domain list, FQDN, NTP sources.
  - Event callback: `dhcp6_event_cb()` maps systemd events to NM timeout/fail/bound notifications.
- **Dependencies:** `libnm-systemd-core/nm-sd.h` (`sd_dhcp6_*`), plus shared NM DHCP options/L3 utilities.
- **Integration role:** Internal DHCPv6 engine for managed and info-only modes; also emits delegated prefix events via `nm_dhcp_client_emit_ipv6_prefix_delegated`.
- **Risks/edge cases:**
  - API limitation called out in code: only one PD request supported by systemd API.
  - Managed mode requires at least one address or PD; otherwise fail.
  - Stop/release behavior depends on systemd client state and return codes; errors are mostly logged, not escalated.
- **Study notes:** Compare `info_only` vs managed paths in `ip6_start()` and `lease_to_ip6_config()`; that split explains most behavior differences in DHCPv6 handling.

### `nm-dhcp-utils.c`
- **Purpose:** Shared parsing/normalization utilities for DHCP-derived option dictionaries into `NML3ConfigData`, plus lease parsing primitives and helpers.
- **Important symbols/config:**
  - IPv4 conversion: `nm_dhcp_utils_ip4_config_from_options()` with classless/classful route parsing and gateway derivation.
  - IPv6 conversion: `nm_dhcp_utils_ip6_config_from_options()`, `nm_dhcp_utils_ip6_prefix_from_options()`.
  - Route parsers for legacy formats: `ip4_process_dhcpcd_rfc3442_routes`, `ip4_process_dhclient_rfc3442_routes`, `process_classful_routes`.
  - Lease/option parsers: `nm_dhcp_lease_data_parse_*` (u16/u32/mtu/cstr/domain/in_addr/search list).
  - Utility glue: leasefile path resolution, client-id string->bytes, DUID formatting, DHCPv6 multi-address lease merge.
- **Dependencies:** NM core utils, `nm-dhcp-options` for option naming, `nm-sd-utils-shared` for DNS normalization, GLib containers.
- **Integration role:** Common compatibility layer used by backends and older option-string flows; encapsulates protocol quirks and validation policy.
- **Risks/edge cases:**
  - Supports multiple route-string formats from different clients/servers; parser ambiguity or malformed text can silently drop routes.
  - Some behaviors are intentionally permissive (escaping/unrecognized charset), which may preserve bad data into config.
  - `nm_dhcp_utils_merge_new_dhcp6_lease()` merges addresses only and keeps old lease object (explicit FIXME), so lease metadata may lag.
- **Study notes:** This file encodes backward-compatibility decisions; when debugging odd DHCP behavior, inspect option-string format first, then route parser branch selection.

### `nm-dhcp-utils.h`
- **Purpose:** Header contract for DHCP utility conversion/parsing functions and inline byte-consumption helpers.
- **Important symbols/config:**
  - Public conversion APIs: `nm_dhcp_utils_ip4_config_from_options`, `nm_dhcp_utils_ip6_config_from_options`, prefix extraction, lease merge.
  - Leasefile/client-id/DUID helper declarations.
  - Inline parsers: `nm_dhcp_lease_data_consume()` and `_consume_in_addr()` are foundational for binary option decoding.
  - Declarations for all `nm_dhcp_lease_data_parse_*` validators.
- **Dependencies:** `nm-l3-config-data` and shared DHCP option ecosystem.
- **Integration role:** Common include for DHCP backends and parsing code; keeps wire-data parsing APIs centralized and reusable.
- **Risks/edge cases:**
  - Callers rely on strict consume semantics; incorrect length handling upstream will cascade into parse failures.
  - Header exposes many low-level parsers, so inconsistent caller-side validation/logging policy is possible.
- **Study notes:** Read alongside `nm-dhcp-utils.c`; inline consume helpers plus parse functions define the expected safe pattern for processing DHCP option payloads.

