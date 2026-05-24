# Research: sources/base-system/networkmanager/src/core/nm-pacrunner-manager.c

Source group: `group-003943-963d2ad0e643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/nm-l3cfg.h`
- **Purpose:** Public/semipublic core interface for per-interface L3 orchestration (`NML3Cfg`): merge multiple L3 config contributors, run ACD/DAD readiness flows, commit routes/addresses, and emit lifecycle/platform notifications.
- **Important symbols/config:**
  - Priorities: `NM_L3CFG_CONFIG_PRIORITY_*` (`IPV4LL`, `IPV6LL`, `VPN`).
  - ACD timing: `NM_ACD_TIMEOUT_RFC5227_MSEC`, `NM_ACD_TIMEOUT_MAX_MSEC`.
  - Config flags: `NM_L3CFG_CONFIG_FLAGS_ONLY_FOR_ACD`, `...ASSUME_CONFIG_ONCE`.
  - Commit model: `NML3CfgCommitType` (`NONE`, `UPDATE`, `REAPPLY`, plus `AUTO`).
  - Notify API: `NML3ConfigNotifyType`, `NML3ConfigNotifyData`, signal `NM_L3CFG_SIGNAL_NOTIFY`.
- **Dependencies:** `NMPObject` platform objects, `NML3ConfigData`, `NMNetns`, `NMPlatform`, GObject type system, route/DNS metric/table defaults.
- **Integration role:** Used by device/netns layers to stage and commit interface IP state; bridges platform signals to higher components and exposes readiness/ACD status for activation policy.
- **Risks:** Explicitly documents unsafe/reentrant-sensitive notify phases (`PRE_COMMIT`, `POST_COMMIT`, sync platform-change signal). Misuse can cause reentrancy bugs or inconsistent commit sequencing.
- **Study notes:** Follow `nm_l3cfg_add_config()` + commit scheduling + notify callbacks end-to-end in `.c` to understand conflict handling and “assume vs reapply” behavior.

## `sources/base-system/networkmanager/src/core/nm-manager.h`
- **Purpose:** Central daemon manager API surface: lifecycle, device/active-connection registries, activation/deactivation, DBus property handling, autoconnect retry/block state, shared/DNS/metering accessors.
- **Important symbols/config:**
  - DBus-facing properties: `NM_MANAGER_*` strings (state, connectivity, radios, devices, metered, checkpoints, etc.).
  - Signals: device add/remove, active-connection add/remove, permission changes, sharing change.
  - Iteration macros over active connections/devices using `CList`.
  - Autoconnect controls (`nm_manager_devcon_autoconnect_*`) and special `NM_AUTOCONNECT_RETRIES_FOREVER`.
- **Dependencies:** `NMSettingsConnection`, `NMDevice`, `NMActiveConnection`, `NMDBus*`, `NMConfig`, list infrastructure.
- **Integration role:** Orchestrator and canonical query/update point for policy/device/subsystem modules.
- **Risks:** Macro-based iteration requires list integrity; autoconnect blocked-reason/retry APIs are subtle and can create loops if policy consumers misuse reset/block semantics.
- **Study notes:** Pair this header with `nm-policy.c` to see real decision logic around activation and retries.

## `sources/base-system/networkmanager/src/core/nm-netns.c`
- **Purpose:** Implements `NMNetns`: network-namespace-scoped coordination for per-ifindex `NML3Cfg`, platform signal fanout, ECMP route aggregation/tracking, IP reservation pools, and address watcher subscriptions.
- **Important symbols/config:**
  - `NMNetnsPrivate` stores platform handles, `l3cfgs`, ECMP indices, watcher indices, pending signal idle source.
  - ECMP trackers: `EcmpTrackObj`, `EcmpTrackEcmpid`, merge/sort logic, single-hop normalization.
  - IP reservations: `shared-ip4` (10.42.0.0/16 chunks) and `clat` (192.0.0.0/29-host set), with optional reuse semantics.
  - Watcher system: deduplicated by `(tag, type, data)`, dirty-mark/remove pattern, per-IP-address fanout.
- **Dependencies:** `NMPlatform`, `NMPNetns`, `NMPGlobalTracker`, `NML3Cfg`, hash tables, `CList`, rtnetlink flags.
- **Integration role:** Core glue between kernel/platform events and per-interface L3 managers; also provides shared infra (ECMP + watchers + reservations) across devices.
- **Risks:** Several callbacks are synchronous and explicitly unsafe for complex/reentrant operations; ECMP readiness uses multi-phase commit assumptions; lifetime management relies on weak refs and careful self-ref pinning.
- **Study notes:** Trace `_platform_signal_cb()` and `nm_netns_ip_route_ecmp_commit()` first; those capture most cross-component behavior.

## `sources/base-system/networkmanager/src/core/nm-netns.h`
- **Purpose:** Public contract for `NMNetns` singleton/object APIs.
- **Important symbols/config:**
  - Constructors/getters: `nm_netns_get/new`, platform/global tracker/multi-index access.
  - Per-ifindex L3 access: `nm_netns_l3cfg_get/acquire`.
  - IP reservation API and reservation type enum.
  - ECMP registration/commit API.
  - Watcher API (`add`, `remove_all`, `remove_dirty`) and event payload types.
- **Dependencies:** `nmp-base.h`, `NML3Cfg`, `NMPObject`, platform signal types.
- **Integration role:** Boundary used by policy/device/L3 code to interact with namespace-scoped infra without reaching into `nm-netns.c` internals.
- **Risks:** Watcher API is tag-centric (no explicit per-handle release API); callers must follow add/remove_dirty lifecycle pattern correctly.
- **Study notes:** Read with `nm-netns.c` to map API guarantees vs internal dedup/dirty semantics.

## `sources/base-system/networkmanager/src/core/nm-pacrunner-manager.c`
- **Purpose:** Manages PAC/proxy configuration lifecycle in external `org.pacrunner` over DBus.
- **Important symbols/config:**
  - DBus constants: `org.pacrunner`, manager path/interface.
  - `NMPacrunnerConfId`: tracked request object with params, returned remote path, refcounted lifetime.
  - Request builder `_make_request_create_proxy_configuration()` maps `NML3ConfigData` proxy settings to pacrunner var-dict.
  - Name-owner monitoring triggers create/destroy replay and service auto-start attempts.
- **Dependencies:** DBus helpers, `NML3ConfigData` proxy getters, `NM_MAIN_DBUS_CONNECTION_GET`, `CList`.
- **Integration role:** Proxy subsystem bridge: NetworkManager translates connection L3 proxy state into pacrunner runtime objects and cleans them up.
- **Risks:** Async races are handled but delicate (remove-before-create-completes path); behavior depends on DBus owner transitions and cancellation timing.
- **Study notes:** Focus on `nm_pacrunner_manager_add/remove` + `name_owner_changed()` for lifecycle guarantees.

## `sources/base-system/networkmanager/src/core/nm-pacrunner-manager.h`
- **Purpose:** API for PAC runner manager singleton and config handle lifecycle.
- **Important symbols/config:** `nm_pacrunner_manager_add`, `nm_pacrunner_manager_remove`, `nm_pacrunner_manager_remove_clear`; opaque `NMPacrunnerConfId`.
- **Dependencies:** `NML3ConfigData` (through add API usage), GObject type system.
- **Integration role:** Minimal interface consumed by higher-level proxy orchestration code.
- **Risks:** Caller must eventually remove returned conf IDs to avoid stale desired-state tracking.
- **Study notes:** Semantics are simple; real complexity is in `.c` async DBus/state-owner handling.

## `sources/base-system/networkmanager/src/core/nm-policy.c`
- **Purpose:** High-level policy engine for routing/DNS/default-connection selection, hostname policy, autoconnect orchestration/retry blocking, IPv6 prefix delegation distribution, and secondary/VPN activation handling.
- **Important symbols/config:**
  - Hostname policy modes: `NONE`, `DHCP`, `FULL`; retry backoff constants.
  - Default/activating AC tracking per family (`default_ac4/6`, `activating_ac4/6`).
  - Autoconnect scheduling queue (`policy_auto_activate_lst_head`) and retry reset timers.
  - IPv6 PD structures (`IP6PrefixDelegation`) with subnet-id mapping tables.
- **Dependencies:** `NMManager`, `NMDevice`, `NMSettings`, `NMDnsManager`, `NMHostnameManager`, `NMVpnConnection`, `NMNetns`, firewalld, dispatcher, agent manager.
- **Integration role:** Central policy consumer of manager/device events; drives DNS manager, hostname changes, activation retries, and default route ownership decisions.
- **Risks:** Very stateful and event-driven; multiple asynchronous signal paths (device states, DNS lookups, VPN transitions, retries) can interact in surprising ways if ordering assumptions break.
- **Study notes:** Best entry points: `update_routing_and_dns()`, `update_system_hostname()`, `device_state_changed()`, and `get_best_ip_config()`.

## `sources/base-system/networkmanager/src/core/nm-policy.h`
- **Purpose:** Public API/types for `NMPolicy`.
- **Important symbols/config:** construct-only properties (`manager`, `settings`), getters for default/activating ACs, autoconnect recheck entrypoint, hostname-mode enum.
- **Dependencies:** `NMManager`, `NMSettings`, `NMActiveConnection`, `NMDevice`.
- **Integration role:** Exposes policy state and key control hook to manager/device code.
- **Risks:** Limited; mostly interface definitions. Incorrect assumptions about hostname mode semantics can cause behavior surprises.
- **Study notes:** Read alongside `nm-policy.c` for actual precedence and retry behavior.

## `sources/base-system/networkmanager/src/core/nm-power-monitor.c`
- **Purpose:** Tracks suspend/resume/shutdown via login manager DBus (systemd/elogind/ConsoleKit variants) and manages inhibitor FD lifecycle so NM can delay suspend while shutting networking down.
- **Important symbols/config:**
  - Compile-time backend selection via `SUSPEND_RESUME_*` macros.
  - DBus API: `Inhibit`, `PrepareForSleep`, `PrepareForShutdown`.
  - Signals emitted: `NM_POWER_MONITOR_SLEEPING` (bool), `NM_POWER_MONITOR_SHUTDOWN`.
  - Manual inhibitor handles (`nm_power_monitor_inhibit_take/release`) gate dropping inhibitor FD.
- **Dependencies:** `GDBusProxy`, `GUnixFDList`, cancellables, NM DBus helper wrappers.
- **Integration role:** Power-event adapter for core daemon; other components subscribe to sleep/shutdown signals and optionally hold inhibitor handles.
- **Risks:** Handle tracking is list-node based; stale-handle release is tolerated but fragile if misused. Async DBus cancellation/owner changes can drop inhibitor unexpectedly if logic is altered.
- **Study notes:** Read `drop_inhibitor()`, `take_inhibitor()`, and sleep callback ordering to understand suspend race behavior.

## `sources/base-system/networkmanager/src/core/nm-power-monitor.h`
- **Purpose:** Public interface for power monitor object and inhibitor handles.
- **Important symbols/config:** constructor, two emitted signal names, inhibitor take/release APIs, opaque handle type.
- **Dependencies:** GObject.
- **Integration role:** Thin contract used by daemon components that need suspend/shutdown notifications and inhibitor coordination.
- **Risks:** Mispaired take/release calls can keep inhibitor longer than intended or leak stale handle references.
- **Study notes:** API is intentionally small; semantics are defined mostly by `.c` list-based handle management.

