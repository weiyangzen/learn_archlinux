# Research: sources/base-system/networkmanager/src/libnm-platform/nmp-global-tracker.c

Source group: `group-004045-9671d8790cc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-platform/nmp-ethtool-ioctl.c`
- **Purpose:** ioctl-based ethtool/MII backend for per-interface link/driver/offload settings and capability checks.
- **Important symbols/config:** `SocketHandle`, `_ioctl_call()` (shared retry/race-handling wrapper), `_ethtool_feature_infos` mapping NM feature IDs to kernel names, `N_ETHTOOL_KERNEL_FEATURES`, `set_link_settings_new()` (GLINKSETTINGS path) with `GSET/SSET` fallback.
- **Dependencies:** Linux headers (`ethtool.h`, `if.h`, `mii.h`, `sockios.h`), NM platform/utils/logging helpers, `nm-ethtool-base` types and ID enums.
- **Integration role:** Called by platform/device logic to read/apply features, coalesce/channels/FEC/WoL/link modes, permanent MAC, driver info, and carrier/VLAN support.
- **Risks:** ifindex→ifname rename races are mitigated but not fully eliminable; kernel/driver capability variance causes partial success cases; feature aliases can override by declaration order; `nmp_ethtool_ioctl_get_coalesce()` has dead logging code after an early `return TRUE`.
- **Study notes:** Trace how `states_indexed` is built/used for multi-name feature aliases; compare “fixed/never_changed” handling vs success reporting to understand user-visible partial-failure semantics.

## `sources/base-system/networkmanager/src/libnm-platform/nmp-ethtool-ioctl.h`
- **Purpose:** Public declarations for ioctl-based ethtool/MII operations.
- **Important symbols/config:** Function surface for features/coalesce/channels/FEC/WoL/link settings/driver info/permanent address and carrier/VLAN support checks.
- **Dependencies:** `nmp-base.h`, `nm-netlink.h` for shared NM types.
- **Integration role:** Contract consumed by higher platform layers; pairs with `nmp-ethtool-ioctl.c`.
- **Risks:** API returns mostly `gboolean`, so callers must separately handle partial/semantic failures (especially feature setting).
- **Study notes:** Map each API to its kernel command (`ETHTOOL_*`, `SIOC*`) when auditing behavior consistency.

## `sources/base-system/networkmanager/src/libnm-platform/nmp-ethtool.c`
- **Purpose:** Generic-netlink ethtool backend for pause/EEE/ring settings (newer netlink path vs ioctl).
- **Important symbols/config:** local enum copies for `ETHTOOL_MSG_*` and `ETHTOOL_A_*`; `ETHTOOL_GENL_VERSION`; `ethtool_send_and_recv()` with ACK/finish/error callbacks and extack extraction; parsers `ethtool_parse_pause/eee/ring`.
- **Dependencies:** libnl (`nl_sock`, `nl_msg`, nla parsing), NM logging/macros, platform ethtool state structs.
- **Integration role:** Builds/sends ethtool genl requests and parses replies for selected feature groups; complements ioctl module.
- **Risks:** Local enum values must stay aligned with kernel UAPI; partial parser coverage (only selected attrs) can silently ignore new fields; netlink async/error handling complexity.
- **Study notes:** Verify family-id discovery and call sites choosing netlink vs ioctl path; inspect extack propagation to user-facing diagnostics.

## `sources/base-system/networkmanager/src/libnm-platform/nmp-ethtool.h`
- **Purpose:** Header for netlink ethtool helpers currently covering pause/EEE/ring get/set.
- **Important symbols/config:** `nmp_ethtool_get_*` / `set_*` signatures requiring `nl_sock`, `family_id`, and `ifindex`.
- **Dependencies:** `nmp-base.h`, `nm-netlink.h`.
- **Integration role:** Small API boundary for generic-netlink ethtool operations used by platform code.
- **Risks:** Narrow API scope means other ethtool knobs still rely on ioctl path, creating dual-path behavior differences.
- **Study notes:** Track which device settings route through this header vs `nmp-ethtool-ioctl.h`.

## `sources/base-system/networkmanager/src/libnm-platform/nmp-global-tracker.c`
- **Purpose:** Namespace-global desired-state tracker/synchronizer for objects not safely managed purely per-interface (routing rules, route types with ifindex 0, MPTCP endpoints).
- **Important symbols/config:** `TrackData`, `TrackObjData`, `TrackUserTagData`; priority model (`track_priority_val` + present/absent sign semantics, `0` as weak tracking); `ConfigState` (`NONE/ADDED_BY_US/REMOVED_BY_US/OWNED_BY_US`); sync paths `nmp_global_tracker_sync()` and `nmp_global_tracker_sync_mptcp_addrs()`; `MPTCP_PM_ADDR_MAX` hard cap.
- **Dependencies:** NMPlatform object cache/dedup APIs, object compare/add/delete helpers, c-list utilities, glib hash tables/arrays.
- **Integration role:** Merges intents from multiple producers (`user_tag`) into one enforced platform state, including conflict resolution and cleanup/restore behavior.
- **Risks:** Stateful ownership (`config_state`) can diverge across restarts; weak-tracking semantics are subtle; MPTCP dedup/priority truncation may drop desired endpoints under cap or conflicts; some delete/add failures are intentionally tolerated.
- **Study notes:** Follow lifecycle: `track` → best-candidate selection → sync mutation → tombstone cleanup; pay close attention to `user_tag_untrack` + `OWNED_BY_US` semantics.

## `sources/base-system/networkmanager/src/libnm-platform/nmp-global-tracker.h`
- **Purpose:** Public API for global tracker creation, tracking/untracking, dirtiness sweeping, and sync operations.
- **Important symbols/config:** `NMP_GLOBAL_TRACKER_EXTERN_WEAKLY_TRACKED_USER_TAG`, typed helpers for routing rules, MPTCP dummy initializer.
- **Dependencies:** `nm-platform.h` and object type definitions.
- **Integration role:** Entry point for NML3/device subsystems to register global objects with priorities and trigger reconciliation.
- **Risks:** Misusing `track_priority` sign/zero or user tags can produce surprising retain/remove behavior.
- **Study notes:** Keep a quick reference table for priority semantics (`>0 present`, `<0 absent`, `0 weak`) when reviewing callers.

## `sources/base-system/networkmanager/src/libnm-platform/nmp-netns.c`
- **Purpose:** Thread-safe network/mount namespace object and stack-based push/pop switching utility.
- **Important symbols/config:** thread-local `_netns_stack`; base namespace capture via `_netns_new()` opening `/proc/self/ns/{net,mnt}`; `_CLONE_NS_ALL`; push/pop reference counting (`NetnsInfo.count`); namespace creation via `unshare(CLONE_NEWNS|CLONE_NEWNET)` + `/sys` remount; bind helpers `nmp_netns_bind_to_path*`.
- **Dependencies:** Linux syscalls (`setns`, `unshare`, `mount`, `umount2`, `open`), GLib GObject/thread-local infra, NM logging/error helpers.
- **Integration role:** Provides controlled temporary namespace transitions for platform operations that must run in specific netns/mntns contexts.
- **Risks:** Complex failure rollback when partially switching namespaces; assumptions about `/sys` remount behavior/permissions; stack misuse (unbalanced push/pop) can strand execution in wrong namespace context.
- **Study notes:** Review push/pop invariants and restore paths first; then inspect bind/unbind lifecycle for leaked mountpoints/fds under errors.

## `sources/base-system/networkmanager/src/libnm-platform/nmp-netns.h`
- **Purpose:** Public interface for `NMPNetns` GObject and namespace transition helpers.
- **Important symbols/config:** type macros, `nmp_netns_push[_type]/pop`, getters for current/initial namespace, fd accessors, RAII helper `nm_auto_pop_netns`.
- **Dependencies:** `nmp-base.h`, GLib type system.
- **Integration role:** Call-site contract for entering/leaving namespaces and binding named netns files.
- **Risks:** API correctness depends on disciplined pairing of push/pop; wrong `ns_types` flags can cause partial context switches.
- **Study notes:** Prefer RAII (`nm_auto_pop_netns`) at call sites to reduce imbalance and errno-clobber bugs.

