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
