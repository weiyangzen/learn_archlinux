# Research: sources/base-system/networkmanager/src/core/dnsmasq/nm-dnsmasq-manager.c

Source group: `group-003967-d865ee852a2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/dnsmasq/nm-dnsmasq-manager.c`
- **Purpose**: Implements `NMDnsMasqManager` (GObject) that starts/stops and monitors a per-interface `dnsmasq` process for NetworkManager shared networking (DHCP/DNS forwarding behavior).
- **Important symbols/config**:
  - `NMDnsMasqManagerPrivate`: `iface`, `pidfile`, child `pid`, GLib child-watch ID.
  - Signal: `state-changed` (`NM_DNSMASQ_STATUS_DEAD` emitted from `dm_watch_cb` when child exits).
  - `CONFDIR` (`NMCONFDIR "/dnsmasq-shared.d"`) optional extra config dir.
  - `create_dm_cmd_line(...)` builds hardened args: `--conf-file=/dev/null`, `--bind-interfaces`, `--strict-order`, DHCP range/lease options, router/DNS/domain-search options, Android metered option 43, leasefile/pidfile.
- **Dependencies**:
  - GLib/GObject process and lifecycle APIs (`g_spawn_async`, `g_child_watch_add`, signals, object finalize).
  - NM core utilities: helper lookup, logging, process kill safety (`nm_utils_kill_process_sync` / `kill_child_async`), L3 config readers (`nm_l3_config_data_*`), DNS URI parsing, address formatting.
  - `/proc` inspection in `kill_existing_by_pidfile` to verify pidfile target is actually `dnsmasq`.
- **Integration role**:
  - Consumes `NML3ConfigData` from NM’s L3 pipeline to derive listen IP, default-route behavior, nameservers/search domains, and DHCP range.
  - Encapsulates daemon supervision for sharing mode and notifies higher layers via `state-changed`.
- **Risks / edge cases**:
  - `kill_existing_by_pidfile` force-kills (`SIGKILL`) prior process if pidfile/cmdline checks match; safety depends on start-time + cmdline validation.
  - DHCP range derivation failure aborts start path; relies on `nm_dnsmasq_utils_get_range`.
  - If shared conf dir exists, external snippets can affect behavior.
  - Only explicit state emission shown is “dead”; running status signaling appears implicit/not emitted here.
- **Study notes**:
  - Good example of defensive daemon invocation (null config file, explicit args).
  - Key behavior knob: `shared_dhcp_range` override vs computed range; lease time supports finite/infinite (`G_MAXINT32`).
  - Android metered announcement is intentionally forced for compatibility.

### `sources/base-system/networkmanager/src/core/dnsmasq/nm-dnsmasq-manager.h`
- **Purpose**: Public interface/type definitions for `NMDnsMasqManager`.
- **Important symbols/config**:
  - GObject type/cast/check macros for manager class.
  - Signal name macro: `NM_DNS_MASQ_MANAGER_STATE_CHANGED`.
  - `NMDnsMasqStatus` enum: `UNKNOWN`, `DEAD`, `RUNNING`.
  - API: constructor `nm_dnsmasq_manager_new`, lifecycle `start`/`stop`.
- **Dependencies**:
  - Requires GLib type system and `NML3ConfigData` type in consumer context.
- **Integration role**:
  - Defines contract used by other NM components to control dnsmasq tied to interface sharing.
- **Risks / notes**:
  - Header exposes `RUNNING`, but implementation excerpt mainly emits `DEAD`; consumers should verify where/if running state is emitted elsewhere.

### `sources/base-system/networkmanager/src/core/dnsmasq/nm-dnsmasq-utils.c`
- **Purpose**: Computes a practical DHCP allocation range from an IPv4 address/prefix for shared mode.
- **Important symbols/config**:
  - `nm_dnsmasq_utils_get_range(...)` outputs `out_first`/`out_last` strings and optional error text.
  - Prefix handling:
    - Rejects `prefix > 30` (too few usable hosts).
    - Clamps `prefix < 24` to `/24` (intentionally limits pool size in large subnets).
  - Range shaping:
    - Excludes network/broadcast.
    - Splits around subnet midpoint; allocates from side opposite host with reserved gap.
    - Caps handed-out block roughly to `NUM=256` addresses; reserves up to 8 or 10%.
- **Dependencies**:
  - `NMPlatformIP4Address`, NM IP helpers (`nm_ip4_addr_netmask_from_prefix`, `nm_inet4_ntop`), byte-order conversions.
- **Integration role**:
  - Called by manager when explicit DHCP range is absent; failure blocks dnsmasq startup.
- **Risks / edge cases**:
  - Heuristic may underutilize large networks by design.
  - Host at network/broadcast is coerced (`+1`/`-1`), which is pragmatic but may hide upstream misconfiguration.
  - Returned bounds rely on host-order/network-order correctness; function carefully converts both ways.

### `sources/base-system/networkmanager/src/core/dnsmasq/nm-dnsmasq-utils.h`
- **Purpose**: Declaration surface for dnsmasq DHCP-range helper.
- **Important symbols/config**:
  - Declares `nm_dnsmasq_utils_get_range(...)`.
  - Pulls `NMPlatformIP4Address` via `libnm-platform/nm-platform.h`.
- **Dependencies**:
  - Minimal; intended for use by dnsmasq manager and possibly other shared-mode components.
- **Integration role**:
  - Keeps range-calculation logic reusable and isolated from process-management code.
- **Study notes**:
  - Clear separation: manager handles daemon orchestration; utils handle address-pool policy.

