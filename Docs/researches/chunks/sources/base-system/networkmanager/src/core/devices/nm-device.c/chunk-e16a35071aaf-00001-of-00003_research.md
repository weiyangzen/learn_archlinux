## `nm-device.c` (Chunk `chunk-e16a35071aaf-00001-of-00003`)

### Purpose
This chunk establishes the core scaffolding of `NMDevice` in NetworkManager: private state layout, property/signal model, IP/L3 state orchestration, connectivity-check scheduling, link/ethtool tuning, and many configuration-resolution helpers (`connection setting -> global default -> runtime fallback`).

### Important symbols and configuration paths
- Core object/state:
  - `NMDevicePrivate` is the central state container (device identity, lifecycle, L3 objects, DHCP/LL/shared/manual IP sub-states, connectivity, SR-IOV, ethtool snapshots, stats, parent/controller/ports).
  - `NM_GOBJECT_PROPERTIES_DEFINE(...)` and `signals[]` define D-Bus-visible properties and emitted lifecycle signals.
- IP/L3 composition:
  - `L3ConfigDataType` priority enum governs merge precedence when calling `nm_l3cfg_add_config()`.
  - `_dev_ip_state_check()` combines many per-family substates (`ipmanual`, `ipll`, `ipdhcp`, `ipshared`, `ipdev`, AC6) into per-family and combined device IP readiness/failure.
  - `_dev_l3_get_config_settings()` maps source type to merge flags, ACD defend behavior, and ACD timeout.
- Config/default resolution helpers:
  - Numerous `_prop_get_*` functions for DHCP IAID/DUID/client-id, route table/metric, DNS priority/routed DNS, IPv6 privacy/lifetimes/addrgenmode, CLAT, MPTCP, LLDP, forwarding, mDNS/LLMNR/DNSSEC/DNS-over-TLS, etc.
  - Uses `nm_config_data_get_connection_default*()` heavily for fallback policy.
- Connectivity checks:
  - `concheck_*` implements periodic probing with adaptive interval/backoff and per-family state (`NMConnectivityState`), including cancellation/obsolescence handling via sequence IDs.
- Device/link plumbing:
  - `_set_ifindex()` / `_set_ip_ifindex()` rebind L3 context on interface changes and re-register tracked L3 config data.
  - `nm_device_link_properties_set()` and `_ethtool_*` set/reset kernel link and ethtool options with rollback snapshots.

### Key dependencies visible in this chunk
- Internal subsystems: `nm-l3cfg`, `nm-platform`, `nm-manager`, `nm-settings`, `nm-connectivity`, DHCP and NDisc modules, DNS manager, firewalld manager.
- Linux/runtime APIs: netlink/ioctl/sysctl, ethtool via platform abstraction, GLib/GObject (`GSource`, signals, cancellables, hash tables, slices).
- Cross-module contracts: `NMActRequest`/`NMActiveConnection`, `NML3ConfigData`, `NMPlatformLink`, connectivity checker callbacks.

### Integration role
- This file appears to be the central control plane for device activation and IP readiness gating.
- It bridges high-level connection policy into low-level kernel/network behavior via `nm-platform` and `nm-l3cfg`.
- It coordinates asynchronous events (timers, platform changes, DNS updates, DHCP/NDISC callbacks) into deterministic state transitions and D-Bus property updates.

### Risks and sharp edges
- High state-machine complexity with many async sources (`idle`, timeout, callbacks) risks ordering bugs and hard-to-reproduce races.
- Heavy caching (stable-id, route table, merge flags, connectivity cadence) can create stale behavior across reapply/reload boundaries if invalidation paths are missed.
- Ifindex/ip-ifindex rebinding is delicate; incorrect re-registration/removal of L3 config entries can desync desired vs actual network state.
- Connectivity result influences route penalty (`_dev_default_route_metric_penalty_get`), so probe errors/flaps can indirectly alter routing preference.
- Fallback to random DHCP identifiers on generation failure may reduce predictability and complicate lease continuity/debugging.
- Sysctl fallback behavior means runtime host settings can silently affect per-connection behavior when explicit config is absent.

### Study notes for next chunks
- Trace lifecycle of `_cleanup_ip_pre`, stage transitions, and activation/deactivation path completion to confirm failure semantics.
- Follow where `_dev_ip_state_check_async()` is triggered from each submodule to map full event graph.
- Verify commit model around `nm_device_l3cfg_commit(..., commit_sync)` and outstanding FIXME notes about sync semantics.
- Inspect remaining controller/port attach-detach flow for invariants around `port_detach_count`, delayed detach callbacks, and device state transitions.

