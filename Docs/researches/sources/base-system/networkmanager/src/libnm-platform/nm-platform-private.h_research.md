# Research: sources/base-system/networkmanager/src/libnm-platform/nm-platform-private.h

Source group: `group-004044-6deaef98494a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-platform/README.md`

- **Purpose**: Defines `libnm-platform` as NetworkManager’s internal platform/kernel interaction layer (primarily netlink, plus sysfs/ethtool/kernel APIs) and as a cache model (`NMPCache`/`NMPObject`) used broadly across NM.
- **Important symbols/configuration**: Conceptual roles of `NMPlatform`, `NMPCache`, `NMPObject`; example that `NMPlatformIP4Address` represents both netlink-cached and general IPv4 address tracking.
- **Dependencies**: Explicitly lists helper libs: `libnm-std-aux`, `libnm-base`, `libnm-glib-aux`, `libnm-udev-aux`, `libnm-log-core`, `linux-headers`.
- **Integration role**: Architectural anchor document for how platform state is represented and reused outside strict kernel-cache contexts.
- **Risks**: Doc typo (`NMPlaform`) hints at possible stale/low-maintenance docs; conceptual overlap (cache object vs general model object) can cause misuse if consumers assume strict netlink provenance.
- **Study notes**: Track where `NMPlatform*` structs are used as desired-state vs observed-state; that distinction matters in route/address sync logic.

## FILE: `sources/base-system/networkmanager/src/libnm-platform/meson.build`

- **Purpose**: Builds `libnm_platform` as a static library `nm-platform`.
- **Important symbols/configuration**:
  - Source set includes core platform, netlink, object/cache, ethtool, devlink, wifi/wpan helpers.
  - Conditional include: `wifi/nm-wifi-utils-wext.c` only when `enable_wext`.
  - Include dirs: `src_inc`, `top_inc`.
  - Deps: `glib_dep`, `libudev_dep`.
- **Dependencies**: Build-time ties to GLib and udev; feature toggle on wireless extensions (`enable_wext`).
- **Integration role**: Defines compilation boundary of platform subsystem and optional feature surface.
- **Risks**: Feature skew when `enable_wext` differs across builds; static lib increases link-time coupling and can hide symbol ownership issues.
- **Study notes**: Correlate each source file here with exported APIs in `nm-platform.h`/`nm-netlink.h` to map implementation ownership.

## FILE: `sources/base-system/networkmanager/src/libnm-platform/nm-linux-platform.h`

- **Purpose**: Public internal header for Linux-specific `NMPlatform` subclass.
- **Important symbols/configuration**:
  - GObject type macros for `NMLinuxPlatform`.
  - Constructor: `nm_linux_platform_new(multi_idx, log_with_ptr, netns_support, cache_tc)`.
  - API: `nm_linux_platform_get_bridge_fdb(...)`.
- **Dependencies**: Includes `nm-platform.h`; forward-declares `_NMDedupMultiIndex`.
- **Integration role**: Factory/entry point for concrete platform backend instantiation.
- **Risks**: Constructor flags (`netns_support`, `cache_tc`, logging mode) materially alter behavior; inconsistent initialization could cause divergent runtime semantics.
- **Study notes**: Follow constructor args into `nm-linux-platform.c` to see which caches/subsystems are activated per flag.

## FILE: `sources/base-system/networkmanager/src/libnm-platform/nm-netlink.c`

- **Purpose**: In-tree netlink implementation (message/socket helpers, parsing, send/recv loop, generic netlink family resolution).
- **Important symbols/configuration**:
  - Core structs: opaque-like `struct nl_msg`, `struct nl_sock`.
  - Message utilities: `nlmsg_alloc*`, `nlmsg_put`, `nla_put`, nesting helpers, parse/validate helpers.
  - Error handling: `nlmsg_parse_error()` with extack TLV support (`NLM_F_ACK_TLVS`, `NLMSGERR_ATTR_MSG`).
  - I/O path: `nl_send_auto`, `nl_recv`, `nl_recvmsgs`, callback dispatch via `struct nl_cb`.
  - Socket setup: `nl_socket_new()` enabling `NETLINK_EXT_ACK`, `NETLINK_GET_STRICT_CHK`; optional `PASSCRED`/`PKTINFO`; MSG_PEEK strategy toggle.
  - Generic netlink: `genl_ctrl_resolve()` resolves family ID via `CTRL_CMD_GETFAMILY`.
- **Dependencies**: GLib allocation/assertion/macros, Linux netlink/genetlink ABI, NM error translation (`nm_errno_from_native`), random utils.
- **Integration role**: Transport and serialization/parsing layer underpinning higher `NMPlatform` operations (links, routes, rules, tc, ethtool/genl families).
- **Risks**:
  - Sequence/ack logic (`s_seq_expect`, auto-ack) can fail under mixed consumers or unexpected kernel behavior.
  - Buffer sizing/truncation paths (`MSG_PEEK` vs non-peek) affect reliability/perf tradeoff.
  - Attr parsing robustness depends on correct policy; malformed kernel/user messages can trigger truncation/unspec errors.
  - Protocol switch in stringification assumes expected protocols; unsupported protocols hit assert paths.
- **Study notes**: Read alongside `nm-netlink.h` macros first; then trace one full request lifecycle (`nlmsg_alloc_new` -> `nla_put*` -> `nl_send_auto` -> `nl_recvmsgs`).

## FILE: `sources/base-system/networkmanager/src/libnm-platform/nm-netlink.h`

- **Purpose**: Public internal API for netlink/genetlink message construction, attribute helpers, socket ops, and receive callbacks.
- **Important symbols/configuration**:
  - Attribute model: `enum NLA_*`, `struct nla_policy`, parse macros with compile-time checks.
  - Message helpers: `nlmsg_*`, `genlmsg_*`, `nla_*`, nesting macros.
  - Socket flags: `NLSocketFlags` (`NONBLOCK`, `PASSCRED`, `PKTINFO`, `DISABLE_MSG_PEEK`).
  - Callback model: `enum nl_cb_action`, `struct nl_cb`.
  - Constants/backfills: `NLM_F_ACK_TLVS`, `NLMSGERR_ATTR_*`.
- **Dependencies**: Linux headers (`netlink`, `rtnetlink`, `genetlink`), GLib/NM utility macros, unaligned access helpers.
- **Integration role**: Contract used by platform backend and possibly nearby modules to safely assemble/parse netlink traffic without external libnl dependency.
- **Risks**:
  - Heavy macro API can hide control flow (`goto nla_put_failure`) and error paths.
  - Alignment assumptions (`NLA_ALIGNTO`, `nla_data_as`) require strict type discipline.
  - Compile-time assertions depend on compiler generic support branch.
- **Study notes**: Learn policy-driven parsing (`nla_parse_arr`) and nested attribute patterns before reading protocol-specific callers.

## FILE: `sources/base-system/networkmanager/src/libnm-platform/nm-platform-private.h`

- **Purpose**: Private helpers for `NMPlatform` internals (cache access and signal emission).
- **Important symbols/configuration**:
  - `nm_platform_get_cache()`.
  - `NMTST_ASSERT_PLATFORM_NETNS_CURRENT` assertion macro for namespace correctness.
  - `nm_platform_cache_update_emit_signal(...)`.
- **Dependencies**: `nm-platform.h`, `nmp-object.h`.
- **Integration role**: Bridges internal cache mutation to signal propagation while enforcing netns assumptions.
- **Risks**: Namespace assertion macro indicates subtle netns-context bugs are possible; misuse outside expected netns can cause hard assertions.
- **Study notes**: Trace all cache update paths calling `nm_platform_cache_update_emit_signal` to understand event fanout ordering.

## FILE: `sources/base-system/networkmanager/src/libnm-platform/nm-platform-utils.c`

- **Purpose**: Utility implementations for interface lookup, udev driver discovery, route-source conversions, sysfs helpers, lifetimes, VLAN normalization, and module loading.
- **Important symbols/configuration**:
  - Interface helpers: `nmp_utils_if_indextoname`, `nmp_utils_if_nametoindex`.
  - Link mode bitsets: `_nmp_link_mode_all_advertised_modes_bits` and compressed masks.
  - Udev: `nmp_utils_udev_get_driver()` with parent/grandparent fallback.
  - IP source mapping: `nmp_utils_ip_config_source_*` conversion family.
  - Sysfs netdir open with race handling/retry: `nmp_utils_sysctl_open_netdir()`.
  - Lifetime math: `nmp_utils_lifetime_rebase_relative_time_on_now`, `nmp_utils_lifetime_get`.
  - Bridge VLAN normalization/equality helpers.
  - `nmp_utils_modprobe()` wrapper with logging and output truncation to first line.
- **Dependencies**: libc/syscalls, Linux headers, libudev, NM logging/time/file helpers.
- **Integration role**: Shared low-level utilities consumed by platform backend and possibly higher-level platform logic.
- **Risks**:
  - Sysfs/interface rename races handled heuristically (loop of 10); still failure-prone under churn.
  - IP source coercion is intentionally non-injective; round-trip can lose semantic origin.
  - `modprobe` invocation depends on environment/tool availability and can fail at runtime.
- **Study notes**: Pay attention to lifetime handling edge cases (`timestamp==0`, permanent constants) because they affect address expiry correctness.

## FILE: `sources/base-system/networkmanager/src/libnm-platform/nm-platform-utils.h`

- **Purpose**: Declarations for platform utility helpers/constants.
- **Important symbols/configuration**:
  - Duplex stringify API.
  - Exported ethtool advertised-mode bit tables.
  - Udev driver getter, IP source conversion APIs, ifindex/ifname helpers.
  - Sysctl netdir, VLAN naming, lifetime, bridge VLAN normalize/equality, modprobe.
- **Dependencies**: `nm-base.h`, `nmp-base.h`, `nm-platform.h`.
- **Integration role**: Stable internal utility interface shared across `libnm-platform` compilation units.
- **Risks**: Exposed globals (`_nmp_link_mode_all_advertised_modes*`) require consumers to honor exact sizes; mismatch would be unsafe.
- **Study notes**: Cross-check each declaration’s call sites to classify hot-path vs setup-path utilities.

## FILE: `sources/base-system/networkmanager/src/libnm-platform/nm-platform.h`

- **Purpose**: Central platform abstraction API and data model for links, addresses, routes, rules, tc, ethtool, wifi/wpan, and netns-aware operations.
- **Important symbols/configuration**:
  - GObject base type `NMPlatform` and subclass vtable `NMPlatformClass` (extensive backend hooks).
  - Core data structs for link types (`NMPlatformLnk*`), routes (`NMPlatformIP4Route/IP6Route`), rules, qdisc/tfilter, MPTCP, SR-IOV, WireGuard, etc.
  - Route semantics helpers: table/type coerce/uncoerce, scope inversion, metric defaults, effective table/metric.
  - API surface includes getters/setters, sync/prune/flush operations, object comparisons/hashing/stringification.
  - Signal constants for change notifications.
  - Kernel capability probing via `_nm_platform_kernel_support_state`.
- **Dependencies**: `nmp-base.h`, `nm-base.h`, `nmp-plobj.h`, GLib/GObject and Linux networking concepts.
- **Integration role**: Primary contract between platform backend (`nm-linux-platform`) and higher NM layers; also schema for cached objects.
- **Risks**:
  - Very large API surface raises consistency and maintenance risk.
  - Coercion conventions (table/type/scope, metric_any/table_any) are nontrivial; misuse can create cache-vs-kernel mismatches.
  - Many inline helpers encode policy assumptions; callers must understand semantic vs full comparisons.
- **Study notes**: Start from `NMPlatformClass` methods and map to backend implementations; then study route/rule compare/hash helpers for identity semantics.

## FILE: `sources/base-system/networkmanager/src/libnm-platform/nmp-base.c`

- **Purpose**: Stringification helpers for core platform flags/enums.
- **Important symbols/configuration**:
  - `nm_platform_link_flags2str`
  - `nm_platform_link_inet6_addrgenmode2str`
  - `nm_platform_addr_flags2str`
  - `nm_platform_route_scope2str`
  - Static assert `IFA_F_SECONDARY == IFA_F_TEMPORARY`.
- **Dependencies**: Linux flag constants (`if.h`, `rtnetlink.h`, compat `if_addr.h`), NM enum-to-string macros.
- **Integration role**: Debug/log readability layer used across platform diagnostics.
- **Risks**: If kernel adds flags and mappings aren’t updated, logs become incomplete/ambiguous.
- **Study notes**: Useful for interpreting logs during route/address/link event debugging.

## FILE: `sources/base-system/networkmanager/src/libnm-platform/nmp-base.h`

- **Purpose**: Foundational shared types/constants for platform module.
- **Important symbols/configuration**:
  - `NM_PLATFORM_LIFETIME_PERMANENT`.
  - IPv6 addr-gen mode compatibility constants.
  - `NMPlatformSignalChangeType`, `NMPlatformLinkDuplexType`, `NMPlatformBridgeVlan`.
  - Ethtool state structs (`NMEthtool*`).
  - Forward declarations for major platform structs.
  - `NMPObjectType` enum and flag conversion helper.
  - `NMIPRouteTableSyncMode` policy enum.
  - Stringify function declarations for base flags/scopes.
- **Dependencies**: `libnm-base/nm-base.h`.
- **Integration role**: Shared ABI-like header that keeps many modules decoupled via forward declarations and common enums.
- **Risks**: Enum growth/order changes can affect bitflag mapping (`nmp_object_type_to_flags`) and serialized assumptions in other modules.
- **Study notes**: Treat this as the minimal taxonomy reference before diving into full object definitions in `nm-platform.h`.

