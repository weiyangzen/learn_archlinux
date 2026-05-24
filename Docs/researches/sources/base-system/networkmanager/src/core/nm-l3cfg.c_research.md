# Research: sources/base-system/networkmanager/src/core/nm-l3cfg.c

Source group: `group-003942-93895f3d3df2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/networkmanager/src/core/nm-l3cfg.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/nm-l3cfg.c)

- **Purpose:** Core L3 orchestrator for one interface (`NML3Cfg`). It merges multiple `NML3ConfigData` inputs, computes effective IPv4/IPv6 addresses/routes, commits them to kernel via `NMPlatform`, and manages side systems (ACD, MPTCP endpoints, routed DNS, IPv6 sysctls, optional CLAT/eBPF).
- **Primary state containers:** `NML3CfgPrivate`, `L3ConfigData`, `ObjStateData`, `AcdData`, `NML3CfgCommitTypeHandle`.
- **Commit pipeline:** `_l3_commit()` -> `_l3cfg_update_combined_config()` -> `_l3_commit_one(AF_INET/AF_INET6)` -> routed DNS/MPTCP/ACD/CLAT follow-up -> notify pre/post commit signals.
- **Commit semantics:** Supports `NONE/UPDATE/REAPPLY/AUTO`; AUTO resolves via registered commit-type handles; UPDATE is “sticky” across one later commit.
- **Config merge behavior:** `nm_l3cfg_add_config()` stores tagged inputs with per-source priorities/default route metrics/tables/DNS priority/ACD options; merge order is high-priority first, then older entries first (`pseudo_timestamp_confdata`).
- **Object tracking:** `obj_state_hash` tracks configured addresses/routes, dynamic vs non-dynamic ownership, zombie cleanup (`ZOMBIE_COUNT_START`), and failed-route grace handling (`failedobj_prioq`).
- **Route/address sync:** Uses `nm_platform_ip_address_sync()` and `nm_platform_ip_route_sync()` with prune lists, nodev-route tracker (`_NODEV_ROUTES_TAG`), ECMP registration/commit, and pref-src watchers via `NMNetnsWatcher`.
- **ACD subsystem:** Full per-address state machine in `_l3_acd_data_state_change()` (`INIT/PROBING/READY/DEFENDING/USED/CONFLICT/EXTERNAL_REMOVED`) driven by n-acd events, timers, link changes, and external addr add/remove notifications.
- **ACD policy knobs/constants:** `acd_timeout_msec_confdata`, `acd_defend_type_confdata`, wait/retry constants (`ACD_WAIT_*`, `ACD_ENSURE_RATELIMIT_MSEC`), loopback forces ACD timeout to 0.
- **Readiness checks:** `nm_l3cfg_check_ready()` gates IPv4 readiness on ACD state and IPv6 readiness on DAD/tentative flags, with optional conflict output arrays.
- **IPv6 runtime tuning:** Commits `use_tempaddr`, NDISC reachable/retrans/hop-limit sysctls, and interface token; includes restore/one-time behavior tracking.
- **MPTCP integration:** Derives per-AF endpoint policy from `mptcp_flags`, tracks endpoints in `nmp_global_tracker`, handles tentative IPv6 with watcher-triggered re-commit, and relaxes `rp_filter` (1->2) when needed.
- **Routed DNS integration:** Builds per-DNS-host routes in a dedicated table (`NM_DNS_ROUTES_FWMARK_TABLE_PRIO`), ensures rule exists, diffs old/new route sets, then replaces as needed.
- **CLAT integration (`#if HAVE_CLAT`):** Computes CLAT v4/v6 addresses and default v4-via-v6 route from PREF64 + SLAAC context, attaches tcx BPF programs, updates BPF config, manages anycast join/leave for CLAT v6 address.
- **Signals/notifications:** Emits `NM_L3CFG_SIGNAL_NOTIFY` for pre/post commit, ACD events, platform changes, IPv4LL events, and idle platform-change batching.
- **Lifecycle invariants:** Heavy assert coverage (`nm_assert_obj_state`, event/state assertions), careful source cleanup in `finalize()`, watcher/global-tracker unregistration, and ref-cycle control via toggle refs for `NMIPConfig`.

- **Key dependencies:** GLib/GObject; `NMPlatform`/`NMPObject`; `NMNetns` + watcher/global tracker; `n-acd`; `NMIPConfig`; optional libbpf + CLAT skeleton.
- **Integration role in NM:** This file is the central per-interface L3 convergence engine between higher-level config producers (DHCP/static/RA/etc.) and kernel netlink/sysctl/application-visible readiness.

- **Notable risks/complexity points:**
  - Large event-driven state machine (ACD + commit + platform callbacks) with reentrancy counters; easy place for ordering bugs.
  - Zombie/failed-route heuristics can hide persistent kernel sync issues or cause repeated retries/log churn.
  - Sysctl mutation (`use_tempaddr`, `rp_filter`, `accept_ra`) has cross-component side effects if ownership assumptions drift.
  - CLAT path depends on interface/link-type assumptions and BPF attach success; partial failures can leave degraded translation behavior.

- **Study notes:**
  - Read in this order: `_l3_commit()` -> `_l3cfg_update_combined_config()` -> `_l3_commit_one()` -> `_l3_acd_data_state_change()`.
  - Track invariants around `changed_configs_configs`, `changed_configs_acd_state`, and `commit_reentrant_count*`.
  - For debugging, focus logs around obj-state transitions, ACD mode transitions, and failed-route queue scheduling.

