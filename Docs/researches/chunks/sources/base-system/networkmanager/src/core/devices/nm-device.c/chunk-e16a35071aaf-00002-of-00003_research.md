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
