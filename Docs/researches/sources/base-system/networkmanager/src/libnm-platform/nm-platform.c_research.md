# Research: sources/base-system/networkmanager/src/libnm-platform/nm-platform.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/src/libnm-platform/nm-platform.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/src/libnm-platform/nm-platform.c/chunk-80bfc62dec07-00001-of-00002_research.md` |
| 2 | 262144-380996 | `Docs/researches/chunks/sources/base-system/networkmanager/src/libnm-platform/nm-platform.c/chunk-80bfc62dec07-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-80bfc62dec07-00001-of-00002`

## `sources/base-system/networkmanager/src/libnm-platform/nm-platform.c` (chunk `00001/00002`)

### Purpose
Core `NMPlatform` façade for NetworkManager’s low-level networking operations. This chunk defines:
- generic object/class plumbing and logging,
- link/sysctl/ethtool/wifi/mesh/wpan wrappers,
- address and route sync/prune logic,
- stringification helpers for many link and route types,
- kernel capability and route-blacklist bookkeeping.

### Important symbols and configuration
- `NMPlatform` GObject + `NMPlatformPrivate`:
  - flags: `use_udev`, `log_with_ptr`, `cache_tc`
  - caches/indexes: `multi_idx`, `cache`
  - IPv4 device-route blacklist state/timers.
- Logging macros: `NMLOG_COMMON`, `_NMLOG`, `_NMLOG2`, `_NMLOG3` (`LOGD_PLATFORM` domain).
- Netns safety macros: `_CHECK_SELF_NETNS` pushes namespace before sensitive ops.
- Kernel feature state:
  - `_nm_platform_kernel_support_state[]`
  - `_nm_platform_kernel_support_info[]`
  - `_nm_platform_kernel_support_init()`.
- Generic netlink family table: `nmp_genl_family_infos[]`, `nmp_genl_family_type_from_name()`.
- High-impact sync APIs:
  - `nm_platform_ip_address_sync()`
  - `nm_platform_ip_route_sync()`
  - prune helpers (`*_get_prune_list()`).
- IPv4 kernel auto-device-route workaround:
  - `nm_platform_ip4_dev_route_blacklist_set()` and related scheduler/check/gc helpers.

### Dependencies
- Linux networking/kernel headers: rtnetlink, if/tunnel/tc, fib rules.
- GLib/GObject (`GHashTable`, `GPtrArray`, atomics, sources/timeouts).
- `libudev` for udev properties/device references.
- Internal NM libs:
  - cache/object model (`NMPObject`, `NMPCache`, dedup index),
  - netns helpers (`nmp-netns`),
  - ethtool ioctl wrappers,
  - sysctl/path helpers and string/buffer utilities,
  - platform type-specific compare/string conversion tables.

### Integration role
- Exposes stable platform-level API to higher layers while delegating real backend behavior via `NMPlatformClass` virtual methods (`klass->...`).
- Uses cache-first reads + optional event processing (`nm_platform_process_events_ensure_link()`).
- Bridges kernel/netlink behavior to NM semantics (normalization of routes, address ordering policy, preserving external addresses when syncing).

### Risks and edge cases
- Sync logic is complex and order-sensitive:
  - IPv4 primary/secondary subnet handling,
  - IPv6 scope-based ordering and replumb behavior.
- Fallback sysfs/sysctl reads (e.g., TUN/infiniband) are explicitly noted as racy.
- Deletion/re-add strategy in route/address sync can transiently disrupt state if assumptions diverge from kernel behavior.
- Blacklist-based cleanup for kernel auto-added IPv4 device routes depends on timing windows.
- Heavy reliance on cache freshness and netlink event timing; stale cache can alter decisions.
- Many operations accept optional/extack async behavior; error surfaces vary by backend implementation.

### Study notes
- This chunk is mostly API surface + orchestration; backend mechanics live in subclass `klass` implementations (likely netlink backend files).
- Route normalization/comparison semantics are central:
  - `nm_platform_ip_route_normalize()`
  - semantic vs ID/full comparisons.
- For follow-up, inspect chunk `00002/00002` for:
  - remaining route stringification/comparison,
  - object lifecycle/class init/finalize,
  - signal emission paths and cache update hooks.

### Chunk 2: `chunk-80bfc62dec07-00002-of-00002`

## `sources/base-system/networkmanager/src/libnm-platform/nm-platform.c` (chunk `80bfc62dec07-00002-of-00002`)

### Purpose
This chunk implements core **normalization/identity/logging plumbing** for platform network objects:
- Human-readable serializers (`*_to_string`) for routes, routing rules, qdisc/tfilter, MPTCP addresses, VFs, bridge VLANs.
- Hash and compare functions (`*_hash_update`, `*_cmp`) that define equality semantics at different strictness levels.
- Route/rule sorting and object-change signal emission from cache updates.
- `NMPlatform` object lifecycle/property setup and IPv6 DAD-failure tracking cache.

### Important symbols and configuration
- Route compare modes: `NM_PLATFORM_IP_ROUTE_CMP_TYPE_{WEAK_ID,ECMP_ID,ID,SEMANTICALLY,FULL}`.
- Routing rule compare modes: `NM_PLATFORM_ROUTING_RULE_CMP_TYPE_{ID,SEMANTICALLY,FULL}`.
- Rule flag filtering: `_ROUTING_RULE_FLAGS_IGNORE` ignores detached/unresolved bits for ID semantics.
- Kernel feature gates in rule comparison/hash: `nm_platform_kernel_support_get(...)` via `_routing_rule_compare(...)`.
- Route family vtable: `nm_platform_vtable_route` selects AF_INET/AF_INET6 ops (`route_cmp`, `route_to_string`, struct size/object type).
- Object properties (construct-only): `PROP_MULTI_IDX`, `PROP_NETNS_SUPPORT`, `PROP_USE_UDEV`, `PROP_LOG_WITH_PTR`, `PROP_CACHE_TC`.
- Emitted signals registered in class init: link, IP4/IP6 address, IP4/IP6 route, routing rule, qdisc, tfilter.

### Dependencies
- GLib/GObject: `GObject`, `g_signal_new_class_handler`, `g_hash_table_*`, `GPtrArray`, `GString`.
- Netlink/kernel constants: `RTNH_F_ONLINK`, `RTM_F_CLONED`, `FIB_RULE_*`, `FR_ACT_*`, `RTPROT_*`.
- Internal NM utilities/macros:
  - Formatting/string buffers: `nm_utils_to_string_buffer_init_null`, `nm_strbuf_append`, `nm_sprintf_buf`.
  - Hash/compare helpers: `nm_hash_update_*`, `NM_CMP_*`.
  - Address helpers: `nm_ip4_addr_clear_host_address`, `nm_ip6_addr_clear_host_address`, `nm_inet_ntop`.
  - Cache/object layer: `NMPObject`, `nmp_cache_*`, `nmp_lookup_*`, visibility checks.

### Integration role
- Defines **canonical identity** used by dedup/cache/sync logic (which fields matter for “same object” depends on compare type).
- Drives **stable logging/diagnostics** with detailed string renderers used by signal handlers.
- Bridges cache mutations to platform observers via `nm_platform_cache_update_emit_signal(...)`.
- Supports netns-aware operation (`nm_platform_netns_push`) and class virtual dispatch (`klass->...` methods).
- Preserves transient IPv6 DAD-failure state even when kernel deletes failed finite-lifetime addresses.

### Risks and edge cases
- Equality semantics are intentionally nontrivial; wrong cmp type can cause false dedup or churn.
- IPv4 ECMP/nexthop handling normalizes weight/onlink differently depending on ID vs FULL.
- Routing rule comparisons are kernel-capability-sensitive; behavior can differ across kernels.
- Invalid routing-rule families compare only by pointer identity (special-case path).
- String output may omit fields depending on zero/default/feature flags, which can mislead quick debugging if compare semantics are stricter.
- DAD-failed cache is time-pruned (10s window); consumers must query promptly.

### Study notes
- Read `nm_platform_ip4_route_cmp/hash_update` and `nm_platform_ip6_route_cmp/hash_update` side-by-side to internalize semantic tiers.
- Track where `metric_any/table_any`, scope normalization, and route preference normalization affect identity.
- For routing rules, map each attribute to FULL vs SEMANTICALLY vs ID treatment.
- Follow signal flow: cache op -> visibility transform -> object type/ifindex selection -> `g_signal_emit`.
- Class lifecycle path: `set_property` -> `constructor` (cache init) -> runtime -> `finalize` cleanup.
