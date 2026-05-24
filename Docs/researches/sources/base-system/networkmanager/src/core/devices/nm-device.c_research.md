# Research: sources/base-system/networkmanager/src/core/devices/nm-device.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/src/core/devices/nm-device.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/src/core/devices/nm-device.c/chunk-e16a35071aaf-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/networkmanager/src/core/devices/nm-device.c/chunk-e16a35071aaf-00002-of-00003_research.md` |
| 3 | 524288-771028 | `Docs/researches/chunks/sources/base-system/networkmanager/src/core/devices/nm-device.c/chunk-e16a35071aaf-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e16a35071aaf-00001-of-00003`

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

### Chunk 2: `chunk-e16a35071aaf-00002-of-00003`

## `nm-device.c` (chunk `e16a35071aaf-00002-of-00003`, bytes `262144-524288`)

### Purpose
This chunk implements the core of `NMDevice` runtime behavior: link/carrier reactions, controller-port attachment lifecycle, realization/unrealization, activation stages (especially stage2/3), per-IP-method orchestration (manual/DHCP/SLAAC/shared), MTU/sysctl handling, and connection compatibility/generation logic.

### Important symbols and configuration
- **Controller/port lifecycle**
  - `nm_device_controller_add_port`, `nm_device_controller_release_ports_all`, `nm_device_port_notify_attach_as_port`, `nm_device_port_notify_release`.
  - Tracks `priv->ports`, `priv->controller`, `is_attached`, unmanaged flags (`NM_UNMANAGED_IS_PORT`, `NM_UNMANAGED_EXTERNAL_DOWN`).
- **Carrier/link pipeline**
  - `nm_device_set_carrier`, `carrier_changed`, `device_link_changed`, `link_changed_cb`, `device_recheck_port_status`.
  - Deferred carrier-down via `carrier_defer_source`; controller-specific behavior; auto-activation recheck hooks.
- **Realization lifecycle**
  - `nm_device_realize_start`, `realize_start_setup`, `nm_device_realize_finish`, `nm_device_unrealize`.
  - Initializes capabilities, hardware/driver metadata, unmanaged masks, stats timers, platform linkage.
- **Activation stages**
  - `activate_stage1_device_prepare`, `activate_stage2_device_config`, `activate_stage3_ip_config`.
  - Uses idle-scheduled dispatcher (`activation_source_*`) and stage-local state flags.
- **IP method engines**
  - DHCP: `_dev_ipdhcpx_start/_notify/_cleanup/_restart`
  - IPv6 autoconf/RA: `_dev_ipac6_start/_cleanup`, grace timeout, DHCPv6 level handoff
  - Link-local: `_dev_ipll4_*`, `_dev_ipll6_*`
  - Shared mode: `_dev_ipshared4_start/_spawn_dnsmasq`, `_dev_ipshared6_start`
  - Manual IP readiness: `_dev_ipmanual_start/_check_ready`
- **Policy/config integration**
  - `config_changed`, `nm_routing_rules_sync`, `fw_change_zone`, `lldp_setup`, `tc_commit`
  - Connection checks: `check_connection_compatible`, `nm_device_generate_connection`, `nm_device_complete_connection`.
- **MTU logic**
  - `_commit_mtu`, `_set_mtu`, `nm_device_commit_mtu`, source-priority model (`parent`, `IP config`, `profile`), IPv6 min MTU coordination.

### Dependencies
- Heavy use of **GLib/GObject** (`GSource`, signals, idle/timeouts, `GError`, `GHashTable`, ref-counting).
- NetworkManager subsystems:
  - `NMPlatform` (link/sysctl/route/address operations)
  - `NML3Cfg` / `NML3ConfigData` (L3 state merge and commit)
  - DHCP manager/client (`NMDhcpClient`)
  - NDISC/IPv6LL (`NMNDisc`, `NML3IPv6LL`, `NML3IPv4LL`)
  - Firewall and DNSMasq managers
  - Manager/policy/autoconnect infrastructure (`NMManager`, active connection state).
- Linux kernel interfaces:
  - netlink-derived link flags (`IFF_UP`, `IFF_LOWER_UP`, `IFF_PROMISC`)
  - `/proc/sys/net/ipv{4,6}` sysctls
  - SR-IOV and interface capabilities.

### Integration role
This code is the central state coordinator between:
1. Kernel/platform link state,
2. Connection profile intent,
3. Activation state machine,
4. L3 address/routing engines,
5. Controller-port topology.

It is effectively the “control plane core” for device activation, assumption, and runtime reconfiguration.

### Risks and fragile areas
- **Asynchronous state races**: many idle/timeouts (`device_link_changed_id`, carrier defer, activation source, DHCP callbacks, SR-IOV queue).
- **Cancellation semantics**: SR-IOV queue can cancel superseded ops; incorrect assumptions could drop intended writes.
- **Carrier/port/controller coupling**: subtle branches for external/assumed/attached modes can regress availability transitions.
- **Sysctl side effects**: IPv6 `disable_ipv6`, `accept_ra`, forwarding toggles can conflict with external tooling.
- **MTU edge cases**: source-priority and force-set dance may still fail on stacked devices (VLAN/bond/port constraints).
- **Known TODO/FIXME debt**: dynamic IP restart TODOs, l3cfg FIXMEs, restart persistence issues for routing-rule ownership.

### Study notes
- Trace one full activation path: `stage1 -> stage2 -> stage3 -> _dev_ip_state_check_async`.
- Build a small state map for `priv->ip*_data_*` (`NONE/PENDING/READY/FAILED`) across DHCP/SLAAC/manual/shared.
- Focus on “wait gates” in stage3: carrier, ready ports, `ready_for_ip_config`, firewall-zone readiness.
- Review unmanaged flag transitions (`EXTERNAL_DOWN`, `USER_UDEV`, `PLATFORM_INIT`, `IS_PORT`) since they strongly affect assumption/management behavior.
- Chunk ends mid-function (`_nm_device_hash_check_invalid_keys` error formatting), so validation of tail behavior needs next chunk.

### Chunk 3: `chunk-e16a35071aaf-00003-of-00003`

## `nm-device.c` (chunk `e16a35071aaf-00003-of-00003`) — Research Notes

**Purpose**
- This chunk contains core runtime control paths for `NMDevice`: live reapply of active connection settings, managed/unmanaged policy handling, activation/deactivation state transitions, carrier/ping gating, hardware/MAC address management, and D-Bus API/property wiring.
- It is a central orchestration layer between connection profiles, kernel link/IP state, dispatcher hooks, firewall, routing/L3 config, and user-facing D-Bus operations.

**Important symbols and configuration**
- Reapply flow:
  - `check_and_reapply_connection()`, `can_reapply_change()`, `reapply_cb()`, `impl_device_reapply()`, `nm_device_reapply()`.
  - Whitelisted mutable settings include parts of `connection`, `ip4`, `ip6`, `proxy`, `link`, selected `wired`, `bridge-port`, `sriov`.
  - Version guard via `version_id` (`NM_DEVICE_ERROR_VERSION_ID_MISMATCH`).
- Managed/unmanaged:
  - `set_managed()`, `impl_device_set_managed()`, `get_managed_match_by_mac()`.
  - Flag engine: `_set_unmanaged_flags()`, `_get_managed_by_flags()`, `nm_device_set_unmanaged_by_*`.
  - Persistent managed state integration with config (`NM_DEVICE_MANAGED_FLAGS_PERMANENT`, matching by MAC/name).
- Activation/deactivation/state machine:
  - `_set_state_full()` is the major transition handler.
  - Queued transitions: `nm_device_queue_state()`, `queued_state_set()`, `queued_state_clear()`.
  - Cancellation/cleanup chain: `_cancel_activation()`, `_cleanup_generic_pre/post()`, `nm_device_cleanup()`.
- Carrier/ping/pre-up gating:
  - Carrier wait: `carrier_detect_wait()`, `carrier_wait_timeout()`, `_carrier_wait_check_*`.
  - IP ping checks: `nm_device_start_ip_check()`, `ping_operation_start()`, `ip_check_ping_timeout_cb()`, `ip_check_pre_up()`.
  - Dispatcher delay support via `wait-activation-delay`.
- Availability and profile selection:
  - `_nm_device_check_connection_available()`, `check_connection_available()`.
  - Cache maintenance: `nm_device_recheck_available_connections()`, `cp_connection_added/updated/removed()`.
  - Selection heuristic: `nm_device_get_best_connection()` by latest timestamp.
- Hardware address lifecycle:
  - Read/update: `nm_device_update_hw_address()`, `nm_device_update_initial_hw_address()`, `nm_device_update_permanent_hw_address()`.
  - Apply/reset: `_hw_addr_set()`, `nm_device_hw_addr_set_cloned()`, `nm_device_hw_addr_reset()`.
  - Clone modes: preserve/permanent/random/stable/stable-ssid/explicit via `_hw_addr_get_cloned()`.
- D-Bus/API surface:
  - Methods: `Reapply`, `GetAppliedConnection`, `SetManaged`, `Disconnect`, `Delete`.
  - Properties include `State`, `Managed`, `AvailableConnections`, `Metered`, `Ports`, statistics, connectivity.
  - Class wiring in `nm_device_class_init()` with virtual hooks (`can_reapply_change`, `reapply_connection`, availability checks, etc.).
- Config defaults touched:
  - Carrier wait timeout from device config.
  - Connection defaults for auth retries / 802.1x auth timeout.
  - Plugin-exposed no-op defaults (`NM_CON_DEFAULT_NOP(...)` tail entries).

**Dependencies and collaborators**
- Core NM subsystems: `NMSettings`, `NMSettingsConnection`, `NMActiveConnection`, `NMManager`, `NML3Cfg`, dispatcher, audit manager, firewalld manager, pacrunner manager.
- Platform/kernel abstraction: `nm_platform_*` for link flags, carrier, addresses, SR-IOV, routes, tc.
- GLib/GObject/GDBus: async callbacks, cancellables, properties, signals, variants.

**Integration role**
- Acts as the device-level policy executor: converts high-level profile/user actions into ordered low-level operations while preserving state-machine invariants.
- Exposes and enforces contract boundaries between:
  - D-Bus requests and authorization/audit.
  - Profile semantics and runtime mutability (reapply guardrails).
  - Device lifecycle transitions and kernel/network side effects.
- Serves as base-class behavior that subclasses override through virtual methods.

**Risks and edge cases**
- High complexity in `_set_state_full()` and cleanup paths increases regression risk (ordering-sensitive side effects, reentrancy hazards).
- Reapply mutates applied connection in place (explicit FIXME about immutability), which can complicate correctness and concurrency assumptions.
- Managed flag precedence is subtle; conflicting permanent/runtime/user flags can produce hard-to-debug behavior.
- MAC change path includes retries, polling, and driver quirks; tolerant fallback for global special defaults may mask real capability issues.
- Async deactivation and queued state changes rely on careful pending-action bookkeeping; leaks/missed clears can stall transitions.
- Carrier/ping wait logic can delay activation and has timeout-driven behavior that may be environment-sensitive.

**Study notes**
- Treat `_set_state_full()` as the primary map; trace each state’s pre/post actions and deferred transitions.
- For reapply analysis, follow: diff creation → `can_reapply_change` gate → version check → applied-connection mutation → stage3/IP/rules/proxy updates.
- For managed behavior, model `unmanaged_flags` + `unmanaged_mask` transformations in `_get_managed_by_flags()` before reading callers.
- For connection availability bugs, inspect both generic checks (`_nm_device_check_connection_available`) and device-specific `klass->check_connection_available`.
- For MAC-related issues, study interactions among initial/permanent/current addresses and when `force_freeze` is used.
