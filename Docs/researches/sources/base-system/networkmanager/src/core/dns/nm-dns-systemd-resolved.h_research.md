# Research: sources/base-system/networkmanager/src/core/dns/nm-dns-systemd-resolved.h

Source group: `group-003966-302e357d8c5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/dns/nm-dns-dnsconfd.c`
- **Purpose**: Implements the `dnsconfd` DNS plugin (`NMDnsPlugin` subclass) that converts NM DNS state into a D-Bus `Update` call for `com.redhat.dnsconfd`.
- **Important symbols/config**:
  - `DnsconfdPluginState` state machine: `IDLE`, `WAIT_CONNECT`, `WAIT_UPDATE_DONE`, `WAIT_SERIAL`.
  - `NMDnsDnsconfdPrivate`: tracks D-Bus owner, cancellables, last args, serial tracking (`awaited_configuration_serial`, `present_configuration_serial`).
  - D-Bus endpoint: service `com.redhat.dnsconfd`, object `/com/redhat/dnsconfd`, manager iface `com.redhat.dnsconfd.Manager`.
- **Dependencies**:
  - Core NM DNS/L3 APIs: `nm_l3_config_data_*`, `nm_dns_uri_parse`, `nm_platform_link_get_name`.
  - D-Bus helpers: `nm_dbus_connection_call_get_name_owner`, `nm_dbus_connection_call_start_service_by_name`, signal subscribe helpers.
- **Integration role**:
  - `update()` builds `(aa{sv}u)` payload from global + per-interface DNS data, caches as `latest_update_args`, ensures D-Bus/service readiness, sends `Update`.
  - Uses `configuration_serial` property and `PropertiesChanged` to determine async completion and report `update-pending` accurately.
- **Risks/edge cases**:
  - Completion depends on serial tracking correctness; missed signals/name-owner churn could delay or stall update completion state.
  - `dnsconfd_start_done()` checks `if (!res)` instead of response presence; suspicious error-path condition.
  - `serial_cancellable` is cleared before `Get` call but not re-created in shown code, so serial query cancelability may be weaker than intended.
- **Study notes**:
  - Compare payload schema with dnsconfd server contract (`Update` args and returned `(u&s)` semantics).
  - Trace behavior when name owner disappears during `WAIT_UPDATE_DONE`/`WAIT_SERIAL` (retransmit logic via `latest_update_args`).

## `sources/base-system/networkmanager/src/core/dns/nm-dns-dnsconfd.h`
- **Purpose**: Public type/header glue for `NMDnsDnsconfd`.
- **Important symbols/config**:
  - GObject type macros (`NM_TYPE_DNS_DNSCONFD`, casts/checks).
  - Constructor: `nm_dns_dnsconfd_new()`.
- **Dependencies**:
  - Includes `nm-dns-plugin.h` and `nm-dns-manager.h` for base class and config data types.
- **Integration role**:
  - Lets `nm-dns-manager` instantiate/select plugin in dns mode `"dnsconfd"`.
- **Risks/notes**:
  - Minimal header; behavioral contract lives entirely in `.c`.

## `sources/base-system/networkmanager/src/core/dns/nm-dns-dnsmasq.c`
- **Purpose**: Implements `dnsmasq` plugin with process lifecycle management plus D-Bus `SetServersEx` updates.
- **Important symbols/config**:
  - Process paths/constants: `PIDFILE`, `CONFDIR`, service/path `org.freedesktop.NetworkManager.dnsmasq` and `/uk/org/thekelleys/dnsmasq`.
  - Global `gl_pid` state machine for spawn/kill/restart, including external pidfile cleanup.
  - Restart rate limiting: `RATELIMIT_INTERVAL_MSEC`, `RATELIMIT_BURST`.
- **Dependencies**:
  - GLib spawn/watch/cancellable + Linux process inspection (`/proc`, signals).
  - NM DNS parsing/domain helpers and D-Bus helpers.
- **Integration role**:
  - `update()` ensures dnsmasq running, builds `(aas)` server-domain tuples from global/per-link config, sends `SetServersEx`.
  - Exposes async busy state via `update_pending` (startup, D-Bus update in flight, dirty args).
- **Risks/edge cases**:
  - `gl_pid` is static global, not per-instance; assumes singleton plugin lifecycle.
  - External pidfile kill path relies on `/proc/<pid>/cmdline` containing `/dnsmasq` substring.
  - Complex cancellation semantics in `_gl_pid_spawn()` can be fragile under rapid reconfiguration.
- **Study notes**:
  - Verify how scope delimiters for IPv6 (`%` vs `@`) align with deployed dnsmasq versions.
  - Review failure/retry interactions between `_main_cleanup()`, burst backoff, and manager-level update cadence.

## `sources/base-system/networkmanager/src/core/dns/nm-dns-dnsmasq.h`
- **Purpose**: Type declarations and exported helper for dnsmasq plugin.
- **Important symbols/config**:
  - GObject type macros for `NMDnsDnsmasq`.
  - Constructors/APIs: `nm_dns_dnsmasq_new()`, `nm_dnsmasq_kill_external()`.
- **Dependencies**:
  - Base DNS plugin and manager headers.
- **Integration role**:
  - `nm_dns_manager` uses constructor for mode `"dnsmasq"`.
  - `nm_dnsmasq_kill_external()` used when switching away from dnsmasq mode.
- **Risks/notes**:
  - Behavior-sensitive API is `kill_external`; callers must avoid killing desired user-managed dnsmasq instances accidentally (mitigated by cmdline checks in `.c`).

## `sources/base-system/networkmanager/src/core/dns/nm-dns-manager.c`
- **Purpose**: Central DNS orchestration layer: aggregates IP/global DNS config, selects plugin backend, writes resolv.conf (or resolvconf/netconfig), and exports DBus state.
- **Important symbols/config**:
  - `NMDnsManagerPrivate` holds config trees, sorted IP data, plugin pointers, update-pending timeout, hash-based change tracking.
  - Resolv.conf manager modes (`NMDnsManagerResolvConfManager`) and auto-detection logic.
  - `UPDATE_PENDING_UNBLOCK_TIMEOUT_MSEC` guard to avoid indefinite pending.
- **Dependencies**:
  - Plugin implementations (`dnsmasq`, `dnsconfd`, `systemd-resolved`), `nm-config`, L3 config APIs, libpsl (optional), filesystem/process tooling.
- **Integration role**:
  - `nm_dns_manager_set_ip_config()` ingests per-interface family configs and priorities, maintains sorted list.
  - `update_dns()` computes merged DNS data, updates plugins, writes no-stub and external resolver integration targets, emits config-changed signals.
  - `init_resolv_conf_mode()` maps config (`dns`, `rc-manager`, systemd-resolved detection) to active plugin + write strategy.
- **Risks/edge cases**:
  - Large amount of policy heuristics (priority, wildcard domains, VPN/default-route behavior) can produce unexpected routing/search outcomes.
  - Some operations are synchronous (`resolvconf`, `netconfig`, file writes), impacting latency.
  - Pending-state watchdog unblocks after timeout even if plugin still busy; avoids deadlock but may hide backend liveness issues.
- **Study notes**:
  - Follow `_mgr_configs_data_construct()` carefully; this is the key domain-shadowing and default-route routing-domain logic consumed by plugins.
  - Compare hash/batching (`begin_updates`/`end_updates`) with call sites to ensure no redundant DNS rewrites.

## `sources/base-system/networkmanager/src/core/dns/nm-dns-manager.h`
- **Purpose**: Public/internal manager API and shared DNS config structs for plugins.
- **Important symbols/config**:
  - `NMDnsConfigIPData` structure (includes computed `domains.*` flags used by plugins).
  - API surface: set IP config, set hostname, begin/end batched updates, stop, query pending/unmanaged state.
  - Enum `NMDnsManagerResolvConfManager` documents manager semantics.
- **Dependencies**:
  - `c-list`, `nm-setting-connection`, `nm-dns-plugin`.
- **Integration role**:
  - Defines contract between manager and plugin update methods (`CList` of sorted `NMDnsConfigIPData`).
- **Risks/notes**:
  - Bitfield semantics (`has_default_route_*`) are subtle and backend-specific (especially systemd-resolved interpretation).

## `sources/base-system/networkmanager/src/core/dns/nm-dns-plugin.c`
- **Purpose**: Abstract plugin base class handling polymorphic update/stop plus standardized `update-pending` signaling.
- **Important symbols/config**:
  - Virtuals: `update`, `stop`, `get_update_pending`, `plugin_name`, `is_caching`.
  - Signal: `NM_DNS_PLUGIN_UPDATE_PENDING_CHANGED`.
  - Internal cached pending state in `NMDnsPluginPrivate`.
- **Dependencies**:
  - GObject + NM logging/assert/macros.
- **Integration role**:
  - Called by manager for all backend updates; manager relies on pending-change signal to maintain global pending status.
- **Risks/edge cases**:
  - Correctness depends on subclasses calling `_nm_dns_plugin_update_pending_maybe_changed()` whenever state may change.
- **Study notes**:
  - Base class asserts subclass-reported pending state consistency (`nm_assert(priv->update_pending == _get_update_pending(self))`), useful for debugging subclass logic.

## `sources/base-system/networkmanager/src/core/dns/nm-dns-plugin.h`
- **Purpose**: Abstract DNS plugin interface definition.
- **Important symbols/config**:
  - `NMDnsPluginClass` virtual contract and `is_caching` capability bit.
  - API wrappers for update/stop/name/pending queries.
- **Dependencies**:
  - `nm-config-data.h` and list container types.
- **Integration role**:
  - Shared ABI surface for `dnsmasq`, `dnsconfd`, `systemd-resolved` plugins and manager.
- **Risks/notes**:
  - No strong compile-time enforcement that subclass emits pending signal; contract is convention plus runtime assertions.

## `sources/base-system/networkmanager/src/core/dns/nm-dns-systemd-resolved.c`
- **Purpose**: `systemd-resolved` plugin that translates NM per-link DNS policy into resolve1 D-Bus calls, plus reverse lookup helper API.
- **Important symbols/config**:
  - D-Bus constants for resolve1 service/manager path.
  - Request queue (`RequestItem`) for batched per-interface operations.
  - Feature detection ternaries for APIs: `SetLinkDefaultRoute`, `SetLinkDNSOverTLS`, `SetLinkDNSEx`.
- **Dependencies**:
  - NM L3/domain policy (`NMDnsConfigIPData.domains.*`), D-Bus helpers, GLib containers/cancellables.
- **Integration role**:
  - `update()` groups configs by interface, prepares `SetLinkDomains/SetLinkDNS(Ex)/SetLink*` requests, clears stale interfaces, sends asynchronously.
  - Tracks pending calls and service activation state for manager-visible `update_pending`.
  - Exposes `ResolveAddress` async API used by other NM components.
- **Risks/edge cases**:
  - API capability mismatch on older resolved versions triggers fallback behavior and warning (notably DNSEx/SNI limitations).
  - Pending request lifecycle is nontrivial (`n_pending`, object self-ref while in flight, stop/cancel interactions).
  - Behavior when resolved unavailable uses try-start blocking and “fail-on-idle” for resolve handles.
- **Study notes**:
  - Inspect `prepare_one_interface()` mapping from NM settings (`mdns`, `llmnr`, `dns_over_tls`, `dnssec`) to resolve1 strings.
  - Check stale-interface cleanup path (`dirty_interfaces`) for correctness during interface churn.

## `sources/base-system/networkmanager/src/core/dns/nm-dns-systemd-resolved.h`
- **Purpose**: Type/API declarations for systemd-resolved plugin and resolve-address helper interface.
- **Important symbols/config**:
  - Constructor `nm_dns_systemd_resolved_new()`.
  - Liveness query `nm_dns_systemd_resolved_is_running()`.
  - Resolve handle/result callback types and cancel API.
- **Dependencies**:
  - Base plugin and manager headers; `NMIPAddr` from NM core types.
- **Integration role**:
  - Used by manager for plugin mode selection and by callers needing reverse resolution through resolved.
- **Risks/notes**:
  - Async callback contract requires careful lifetime/cancel handling by consumers.

