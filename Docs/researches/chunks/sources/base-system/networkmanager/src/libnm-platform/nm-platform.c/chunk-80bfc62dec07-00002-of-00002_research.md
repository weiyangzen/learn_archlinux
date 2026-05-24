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
