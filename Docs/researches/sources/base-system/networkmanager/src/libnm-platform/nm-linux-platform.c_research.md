# Research: sources/base-system/networkmanager/src/libnm-platform/nm-linux-platform.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/src/libnm-platform/nm-linux-platform.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/src/libnm-platform/nm-linux-platform.c/chunk-329d08b66403-00001-of-00002_research.md` |
| 2 | 262144-476981 | `Docs/researches/chunks/sources/base-system/networkmanager/src/libnm-platform/nm-linux-platform.c/chunk-329d08b66403-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-329d08b66403-00001-of-00002`

## `sources/base-system/networkmanager/src/libnm-platform/nm-linux-platform.c` (chunk `0-262144`, partial file)

### Purpose
Core Linux backend for NetworkManager’s `NMPlatform`: it translates kernel netlink state into internal `NMPObject`s, builds netlink requests for link/address/route/rule/tc changes, manages platform-private state (sockets, delayed actions, caches), and provides sysctl read/write helpers.

### Important Symbols / Configuration
- **Protocol/action orchestration**
  - `NMPNetlinkProtocol`, `RefreshAllType`, `DelayedActionType`, `WaitForNlResponseResult`.
  - `_nmp_netlink_protocol_infos[]` maps route/genl protocols to delayed-action flags.
- **Main private state**
  - `NMLinuxPlatformPrivate`: netlink sockets (`sk_rtnl`, `sk_genl`, `sk_genl_sync`), protocol seq tracking, delayed action queues, udev client, reusable recv buffer, genl family IDs.
- **Kernel compatibility layer**
  - Many `#define`s for missing/old kernel attrs (`IFLA_*`, `FRA_*`, `WG*`, `TCA_*`, VXLAN, bond, macsec, etc.).
  - Runtime kernel support probes via `_nm_platform_kernel_support_*`.
- **Link typing and parsing**
  - `link_descs[]`, `_link_type_from_rtnl_type()`, `_link_type_from_devtype()`, `_linktype_get_type()`.
  - Rich heuristics (sysfs `DEVTYPE`, ethtool driver, ARPHRD, name prefixes) with cache reuse.
- **Netlink object decoders**
  - `_new_from_nl_link/addr/route/routing_rule/qdisc/tfilter()`.
  - Per-link-kind parsers (`_parse_lnk_*`) for bridge/bond/tunnel/vlan/vxlan/wireguard/etc.
- **Netlink encoders**
  - `_nl_msg_new_link*`, `_nl_msg_new_address`, `_nl_msg_new_route`, `_nl_msg_new_routing_rule`, `_nl_msg_new_qdisc`, `_nl_msg_new_tfilter`.
- **WireGuard handling**
  - `WG_CMD_GET_DEVICE/SET_DEVICE` parsing/building, multi-message peer+allowedIP handling, cache reinjection, secret wiping attempts.
- **Sysctl I/O**
  - `sysctl_set[_async]`, `sysctl_get`, logging cache (`SysctlCacheEntry`) with global mutex.

### Dependencies
- Linux kernel/net headers + libnl message/attribute APIs.
- GLib/GObject (`GArray`, `GPtrArray`, `GTask`, `GSource`, hash tables, async).
- NM internal libraries: cache/object model (`nmp_object`, `nmp_cache`), platform utils, netns helpers, ethtool/wifi/wpan/devlink helpers, logging, udev utils.

### Integration Role
This file is the main “wire format boundary” between kernel networking state and NM’s platform cache. It normalizes netlink variability (kernel version, partial payloads, multipath quirks), feeds cache updates/signals, and constructs outbound configuration transactions.

### Risks / Gotchas
- **Header-compat defines can drift** if kernel ABI evolves.
- **Silent partial parsing/fallbacks** may hide malformed kernel/userland data.
- **Ifindex cache stability tradeoff** (`_linktype_get_type` reuse) has known edge case on ifindex reuse across netns/lifecycle.
- **WireGuard secret hygiene is partial** (`FIXME(netlink-bzero-secret)` present).
- **Complex multipath route logic** (IPv4 extra nexthops vs IPv6 iterative splitting) is error-prone.
- **Sysctl logging cache uses global lock + logging interaction**, explicitly noted as delicate.
- **Chunk ends mid-function** (`refresh_all_type_get_info`), so delayed-action refresh flow is incomplete in this view.

### Study Notes
- Trace ingress path first: `nmp_object_new_from_nl()` → `_new_from_nl_*()` → cache update paths.
- Then trace egress path: caller ops → `_nl_msg_new_*()` builders.
- Pay special attention to:
  - route tracking filter (`ip_route_is_tracked`),
  - link-kind detection heuristics,
  - WireGuard multi-message assembly/splitting,
  - kernel-support detection toggles.
- Continue with chunk 2 to complete delayed-action scheduling, refresh-all execution, and event-loop integration details.

### Chunk 2: `chunk-329d08b66403-00002-of-00002`

## CHUNK Notes: `sources/base-system/networkmanager/src/libnm-platform/nm-linux-platform.c` (chunk `00002-of-00002`)

### Purpose
This chunk implements the core of Linux platform synchronization for NetworkManager:
- Delayed action scheduling/execution for netlink reads, refreshes, and ACK tracking.
- Cache consistency management (`dirty` marking, prune after dumps, resync on loss).
- Netlink message send/receive loops for RTNL/GENL with retry and timeout handling.
- Concrete platform operations for links, addresses, routes, rules, qdisc/tfilter, SR-IOV, bridge VLANs, Wi-Fi/WPAN helpers, MPTCP, ethtool, and udev integration.
- Final class wiring (`nm_linux_platform_class_init`) that binds these implementations into `NMPlatformClass`.

### Important symbols and configuration
- Delayed action machinery:
  - `DelayedActionType`, `RefreshAllType`, `RefreshAllInfo`.
  - `delayed_action_schedule*`, `delayed_action_handle_one/all`.
  - `delayed_action_wait_for_response_*` with 200ms ACK timeout windows.
- Refresh/dump mapping:
  - `refresh_all_type_from_needle_object()`, `refresh_all_type_init_lookup()`.
  - Route refresh split by tracked protocols (`ip_route_tracked_protocols`) to avoid huge full-route dumps.
- Cache lifecycle:
  - `cache_on_change()`, `cache_prune_one_type()`, `cache_prune_all()`.
  - `priv->pruning[]` and `refresh_all_in_progress[]` counters coordinate dump/prune timing.
- Netlink sequence and transport:
  - `_nlh_seq_next_get()` avoids sequence `0`.
  - `_netlink_send_nlmsg*()`, `_nl_send_nlmsghdr()`, `_netlink_recv_handle()`, `event_handler_read_netlink()`.
- Error/resync control:
  - Special handling for `-ENOBUFS`, truncation, `NLM_F_DUMP_INTR`, poll failures.
  - Resync path schedules refresh-all and completes pending waiters with failure codes.
- Object-domain entry points:
  - Link ops (`link_add/change/delete/...`, bridge VLANs, SR-IOV, tun, infiniband partition).
  - IP/route/rule/tc ops (`ip*_address_*`, `ip_route_*`, `routing_rule_add`, `qdisc/tfilter`).
  - GENL subsystems (`genl_get_family_id`, MPTCP, ethtool).
- Lifecycle:
  - `constructed()` creates sockets, subscribes groups, initial cache population, optional udev enumerate.
  - `dispose()/finalize()` drains waiters and frees sockets/sources/arrays.

### Dependencies (as visible here)
- Heavy libnl usage (`nl_socket_*`, `nl_send_auto`, `nl_recvmsgs`, `genlmsg_*`, RTM/IFLA/NLA APIs).
- NetworkManager internal platform/cache/object layers (`NMPObject`, `NMPCache`, lookup helpers).
- GLib/GObject (`GArray`, `GPtrArray`, `GSource`, `GCancellable`, async callbacks).
- Linux kernel interfaces:
  - RTNL/GENL protocols and message families.
  - sysfs/sysctl paths under `/sys/class/net/...` for SR-IOV and metadata.
  - ioctls for TUN, ethtool/mii helpers.
- udev client integration for link metadata updates.

### Integration role
- This is effectively the Linux backend implementation of `NMPlatformClass`.
- It bridges kernel state/events to NM’s deduplicated cache and emits platform update signals.
- It also provides synchronous/asynchronous mutation APIs that send netlink/sysctl/ioctl operations and reconcile resulting state through the same cache/event pipeline.

### Risks and edge cases
- ACK/wait bookkeeping is intricate; counter leaks or missed completion can stall operations.
- Route handling is complex (`RTM_NEWROUTE` replacement, IPv6 next-hop untangling); resync fallback indicates known fragility.
- Many kernel workarounds are encoded (missing link attrs, spurious link events, delayed object visibility), implying behavior may vary by kernel version.
- Poll/read loop for ACK waiting uses rtnl fd even in generic wait path context; worth validating assumptions.
- SR-IOV async workflow mixes sync + async steps and netns/sysctl operations; cancellation and partial completion need careful auditing.
- Several comments admit uncertainty (`FIXME` around route refresh triggers), signaling potential over-refresh or missed updates.

### Study notes
- Trace end-to-end flow first: netlink recv -> `_rtnl_handle_msg/_genl_handle_msg` -> `nmp_cache_*` -> `cache_on_change` -> delayed actions -> prune.
- Build a state diagram for delayed-action flags + wait-for-response arrays; this is the control-plane heart.
- For correctness review, focus on:
  - `event_seq_check_refresh_all()` and `event_seq_check()` ordering.
  - `refresh_all_in_progress` increment/decrement symmetry on all send/failure paths.
  - resync paths after `ENOBUFS`/truncation and their impact on pending callers.
- For performance review, inspect repeated full-dump triggers and route protocol-scoped dump behavior.
- For maintainability, this chunk is highly coupled; extracting smaller modules (ACK tracker, refresh scheduler, route-specific logic) would reduce cognitive load.
