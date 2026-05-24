# Research: sources/base-system/systemd/src/network/networkd-varlink-metrics.c

Source group: `group-008744-61abf0c101f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/network/networkd-setlink.c`
- **Purpose:** Central async control plane for link-level mutations (master, MTU, MAC, flags, bridge/bond/CAN/IPoIB/VLAN, activate up/down, remove).
- **Important symbols/config:** `link_request_to_set_*()`, `link_configure_fill_message()`, `link_is_ready_to_set_link()`, `link_up_or_down*()`, `link_adjust_mtu()`, `activation_policy`; request counters `set_link_messages`/`set_flags_messages` gate readiness.
- **Dependencies:** Heavy use of `sd-netlink` RTM\_{SET,NEW,DEL,GET}LINK, request queue helpers, `networkd-sriov` readiness checks, device properties, IPv4LL/ACD, bridge/CAN/IPoIB helpers, varlink reply path.
- **Integration role:** Bridges parsed `.network` intent to kernel netlink operations while sequencing around link state, master membership, and stacked-device constraints.
- **Risks:** Async ordering/race sensitivity; several “ignore errors” paths can mask partial config; special-case retries (`-EBUSY` MAC, DSA `-ENETDOWN`) are kernel-behavior dependent; counter mismanagement could stall readiness.
- **Study notes:** Follow lifecycle `link_request_set_link()` → `link_process_set_link()` → `link_configure()` → per-request handler; inspect deadlock-avoidance comments around `set_flags_messages`.

## FILE: `sources/base-system/systemd/src/network/networkd-setlink.h`
- **Purpose:** Public API surface for setlink/activation/up-down/remove operations.
- **Important symbols/config:** Declarations for `link_request_to_set_*`, `link_configure_mtu`, `link_request_to_activate`, `link_up_or_down_now*`, `link_remove`; inline `link_up_now()`/`link_down_now()`.
- **Dependencies:** `Link`, `sd_varlink` forward types.
- **Integration role:** Entry points consumed by broader link state machine.
- **Risks:** Header/API drift with `networkd-setlink.c`.
- **Study notes:** Use as quick index of all externally callable link mutation operations.

## FILE: `sources/base-system/systemd/src/network/networkd-speed-meter.c`
- **Purpose:** Periodic bandwidth estimator using link byte counters.
- **Important symbols/config:** `manager_start_speed_meter()`, `speed_meter_handler()`, `process_message()`, `link_get_bit_rates()`; `stats_old/stats_new/stats_updated`, manager interval/usec timestamps.
- **Dependencies:** `sd-event` timer + synchronous `RTM_GETLINK` dump via `sd-netlink`.
- **Integration role:** Supplies per-link TX/RX rate metrics to status/telemetry users.
- **Risks:** Polling cost on large link counts; returns `UINT64_MAX` sentinel when data unavailable; wraparound math assumes monotonic periodic sampling.
- **Study notes:** Verify interval bounds and caller handling of `UINT64_MAX`.

## FILE: `sources/base-system/systemd/src/network/networkd-speed-meter.h`
- **Purpose:** Speed-meter API and interval constants.
- **Important symbols/config:** `SPEED_METER_DEFAULT_TIME_INTERVAL` (10s), `SPEED_METER_MINIMUM_TIME_INTERVAL` (100ms), `link_get_bit_rates()`, `manager_start_speed_meter()`.
- **Dependencies:** `networkd-forward.h`.
- **Integration role:** Configuration contract for enabling periodic stats collection.
- **Risks:** Too-small intervals increase wakeups/CPU.
- **Study notes:** Confirm where interval is parsed/validated against minimum.

## FILE: `sources/base-system/systemd/src/network/networkd-sriov.c`
- **Purpose:** SR-IOV VF attribute configuration and PF/VF relationship tracking.
- **Important symbols/config:** `link_request_sr_iov_vfs()`, `sr_iov_process_request()`, `sr_iov_handler()`, `link_set_sr_iov_ifindices()`, `check_ready_for_all_sr_iov_ports()`.
- **Dependencies:** Netlink request queue, SRIOV model helpers, `sd-device` enumeration/sysfs (`dev_port`, `physfn`, `virtfn*`), link manager maps/sets.
- **Integration role:** Ensures VF tuning requests are applied and coordinates readiness across PF/VF ports to avoid destructive cross-port effects.
- **Risks:** Sysfs topology discovery can fail transiently; assumes unique `dev_port` mapping; readiness coupling may delay operations if any related link is unresolved.
- **Study notes:** Trace PF/VF index maintenance in `manager_update_sr_iov_ifindices()` and cleanup symmetry in `link_clear_sr_iov_ifindices()`.

## FILE: `sources/base-system/systemd/src/network/networkd-sriov.h`
- **Purpose:** SR-IOV control and readiness-check API.
- **Important symbols/config:** `link_request_sr_iov_vfs()`, `link_set_sr_iov_ifindices()`, `link_clear_sr_iov_ifindices()`, `check_ready_for_all_sr_iov_ports()`.
- **Dependencies:** `Link`/forward types.
- **Integration role:** Shared contract used by activation/setlink flow.
- **Risks:** Callback contract (`check_one`) must be side-effect safe.
- **Study notes:** Key to understanding why non-target PF/VF state blocks actions.

## FILE: `sources/base-system/systemd/src/network/networkd-state-file.c`
- **Purpose:** Serialize manager/link runtime state into `/run` state files and emit changed manager properties.
- **Important symbols/config:** `manager_save()`, `link_save()`, `link_dirty()/link_clean()`, `manager_clean_all()`; aggregation helpers for DNS/NTP/SIP/domains across static, DHCPv4/v6, NDISC, DNR, WWAN bearer.
- **Dependencies:** DHCP/DHCPv6 lease APIs, DNS resolver conversion helpers, ordered sets/sets/hashmaps, safe temp-file + atomic rename utilities, D-Bus property change emit.
- **Integration role:** Persistence/observability layer consumed by other systemd tooling and status surfaces.
- **Risks:** Merge precedence is subtle; stale/removed links must not recreate files (`LINGER` handling); partial write or rename failure leaves old state.
- **Study notes:** Distinguish manager-wide aggregate file vs per-link file; read `link_dirty()` semantics to understand update scheduling/ref ownership.

## FILE: `sources/base-system/systemd/src/network/networkd-state-file.h`
- **Purpose:** State-file dirtiness/save API.
- **Important symbols/config:** `link_dirty`, `link_clean`, `link_save_and_clean_full`, inline `link_save_and_clean`, `manager_save`, `manager_clean_all`.
- **Dependencies:** forward declarations only.
- **Integration role:** Used by event handlers to mark and flush serialized state.
- **Risks:** Misuse can leak refs or skip necessary manager updates.
- **Study notes:** `also_save_manager` flag indicates coupling between link and global file refresh.

## FILE: `sources/base-system/systemd/src/network/networkd-sysctl.c`
- **Purpose:** Apply global/per-link kernel sysctl networking knobs; optionally monitor external sysctl tampering via BPF.
- **Important symbols/config:** `manager_set_sysctl()`, `link_set_sysctl()`, `link_get_ip_forwarding()`, `link_set_ipv6_mtu_async()`; many per-feature setters (`proxy_arp`, `rp_filter`, `privacy`, `accept_ra`, `mpls input`, etc.).
- **Dependencies:** sysctl util writers/readers, link/network policy, LLDP/NDisc interactions, optional libbpf skeleton (`ENABLE_SYSCTL_BPF`) with ring buffer events and shadow map.
- **Integration role:** Enforces networkd policy in `/proc/sys/net/*` and reconciles global/per-link forwarding semantics.
- **Risks:** Global forwarding auto-enable for `IPMasquerade=` can affect unrelated interfaces; async IPv6 MTU sync logic is timing-sensitive; BPF monitor availability is environment-dependent.
- **Study notes:** Track side effects when forwarding changes: LLDP capability refresh + potential NDisc stop/flush.

## FILE: `sources/base-system/systemd/src/network/networkd-sysctl.h`
- **Purpose:** Sysctl-related enums, parsers, and API declarations.
- **Important symbols/config:** `IPv6PrivacyExtensions`, `IPReversePathFilter`, `IPv4ForceIgmpVersion`, parser prototypes, BPF monitor stubs when disabled.
- **Dependencies:** build-time `ENABLE_SYSCTL_BPF`.
- **Integration role:** Type-safe config boundary between parser and runtime sysctl application.
- **Risks:** Enum values intentionally map kernel integer sysctl values; reordering breaks behavior.
- **Study notes:** Treat enum integer values as ABI with kernel sysctl interfaces.

## FILE: `sources/base-system/systemd/src/network/networkd-util.c`
- **Purpose:** Shared networkd utility parsing/formatting for config source/state and selected option parsers.
- **Important symbols/config:** string tables for `NetworkConfigSource`, `AddressFamily` variants, `link_should_mark_config()`, `config_parse_ip_masquerade()`, `config_parse_mud_url()`, `network_config_state_to_string_alloc()`.
- **Dependencies:** parser/log utilities, URL validator, bitfield helpers.
- **Integration role:** Common policy helpers used across address/route/lease management and config parsing.
- **Risks:** Compatibility behavior (deprecated boolean `IPMasquerade=` mapped to IPv4 only) may surprise operators; marking logic tightly coupled to `KeepConfiguration=`.
- **Study notes:** `link_should_mark_config()` is key for garbage-collecting “foreign” kernel config.

## FILE: `sources/base-system/systemd/src/network/networkd-util.h`
- **Purpose:** Core shared enums/macros/helpers for networkd config state transitions and logging helpers.
- **Important symbols/config:** `NetworkConfigSource`, bitmask `NetworkConfigState`, `DEFINE_NETWORK_CONFIG_STATE_FUNCTIONS` macro, time conversion helpers, netlink error logging macros.
- **Dependencies:** network/time utilities and `sd-netlink` message access in logging macro.
- **Integration role:** Provides standardized state machine semantics across many object types.
- **Risks:** Macro-generated state transitions are easy to misuse if mask/value semantics aren’t followed.
- **Study notes:** Understand generated lifecycle (`requesting` → `configuring` → `configured`/`removing`) before debugging config leaks.

## FILE: `sources/base-system/systemd/src/network/networkd-varlink-metrics.c`
- **Purpose:** Expose networkd metrics via varlink (`io.systemd.Network.*` families).
- **Important symbols/config:** `network_metric_family_table`, `manager_varlink_metrics_init()`, per-family generators for state strings and `ManagedInterfaces` gauge.
- **Dependencies:** metrics framework, varlink server, manager link hashmap.
- **Integration role:** Read-only observability endpoint for interface/admin/carrier/address/online requirement states.
- **Risks:** Per-request iteration over all links; behavior differs if socket activation fd unavailable/disabled.
- **Study notes:** Metrics are string-heavy; consumers should not assume numeric enums for state families.

## FILE: `sources/base-system/systemd/src/network/networkd-varlink-metrics.h`
- **Purpose:** Varlink metrics server init declaration.
- **Important symbols/config:** `manager_varlink_metrics_init(Manager*, int fd)`.
- **Dependencies:** manager forward declaration.
- **Integration role:** Hook from manager startup path.
- **Risks:** None beyond init error handling.
- **Study notes:** `fd` supports socket-activation or self-bind fallback.

## FILE: `sources/base-system/systemd/src/network/networkd-wifi.c`
- **Purpose:** Handle nl80211 interface/MLME events and sync Wi-Fi properties into `Link`.
- **Important symbols/config:** `manager_genl_process_nl80211_config()`, `manager_genl_process_nl80211_mlme()`, `link_get_wlan_interface()`; updates `wlan_iftype`, `ssid`, `bssid`, `new_wlan_ifindices`.
- **Dependencies:** generic netlink (`sd-netlink` genl), link manager lookups, wifi util stringifiers, reconfigure path.
- **Integration role:** Provides dynamic Wi-Fi metadata for matching/reconfigure decisions (e.g., SSID-aware match behavior).
- **Risks:** Event ordering races (NL80211 before RTM_NEWLINK); SSID validation drops NUL-containing/zero-length data; failed reconfigure on connect/AP events can fail link.
- **Study notes:** Watch reconnect path where connect event triggers `link_reconfigure_impl()` if carrier already present.

## FILE: `sources/base-system/systemd/src/network/networkd-wifi.h`
- **Purpose:** Wi-Fi nl80211 processing API.
- **Important symbols/config:** config handler, MLME handler, one-shot interface query.
- **Dependencies:** forward decls + `sd_netlink`.
- **Integration role:** Interface between manager netlink dispatch and Wi-Fi-specific logic.
- **Risks:** Minimal (declaration sync only).
- **Study notes:** Pair with `networkd-wiphy.*` for rfkill-related gating.

## FILE: `sources/base-system/systemd/src/network/networkd-wiphy.c`
- **Purpose:** Track nl80211 wiphy objects and rfkill state; map links to wiphy and report radio-block status.
- **Important symbols/config:** `Wiphy` lifecycle (`wiphy_new/free/update`), lookup APIs, `link_rfkilled()`, `manager_genl_process_nl80211_wiphy()`, udev update hooks.
- **Dependencies:** nl80211 genl, udev/sd-device enumeration, rfkill sysfs attributes (`soft`/`hard`), manager hashmaps.
- **Integration role:** Supplies rfkill-aware checks used by activation logic (prevent bringing interfaces up when blocked).
- **Risks:** udev/container absence fallback assumptions; rename/path races between genl and udev; rfkill device discovery may be temporarily missing.
- **Study notes:** `wiphy_rfkilled()` caches last state to suppress log spam and to model transitions cleanly.

## FILE: `sources/base-system/systemd/src/network/networkd-wiphy.h`
- **Purpose:** Wiphy/rfkill types and API declarations plus logging macros.
- **Important symbols/config:** `RFKillState`, `Wiphy` struct, lookup/process functions, `link_rfkilled()`.
- **Dependencies:** `Manager`, `sd_device`, logging infrastructure.
- **Integration role:** Shared contract for Wi-Fi/rfkill handling across manager/link code.
- **Risks:** Custom `RFKillState` values intentionally differ from kernel constants.
- **Study notes:** Logging macros include interface-name contextualization via `log_interface_*`.

## FILE: `sources/base-system/systemd/src/network/networkd-wwan-bus.c`
- **Purpose:** ModemManager D-Bus integration for WWAN modem/bearer discovery, property tracking, and simple connect/reconnect orchestration.
- **Important symbols/config:** signal setup (`manager_match_mm_signals()`), startup probe (`manager_notify_mm_bus_connected()`), modem enumeration, bearer property mapping, reconnect timer (`RECONNECT_TIMEOUT_USEC`), `link_modem_reconfigure()`.
- **Dependencies:** `sd-bus`, property-map helpers, event timers, modem/bearer/link models, AF/address parsing helpers.
- **Integration role:** Translates MM runtime state into networkd bearer/link configuration updates and keeps WWAN data links connected.
- **Risks:** Async D-Bus races and partial property updates; reconnect loop depends on modem state/failure reason handling; typo/logging issues (e.g., `"LsitNames"` message) can hinder diagnostics.
- **Study notes:** Core flow is: MM availability → `GetManagedObjects` → modem+bearer objects → per-modem `PropertiesChanged` + periodic reconnect policy.

## FILE: `sources/base-system/systemd/src/network/networkd-wwan-bus.h`
- **Purpose:** Public WWAN/MM enum definitions and integration API.
- **Important symbols/config:** MM enums (`MMBearerIpFamily`, modem states/reasons, auth, port types), `ModemReconnectState`, APIs for bus-connected, signal match, link reconfigure.
- **Dependencies:** forward `Manager`/`Link`.
- **Integration role:** Type definitions shared by WWAN bus and network config handling.
- **Risks:** Enum drift from ModemManager upstream would break mapping semantics.
- **Study notes:** Reconnect state machine (`DONE/SCHEDULED/WAITING`) is central to retry behavior.

