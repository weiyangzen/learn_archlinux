# Research: sources/base-system/systemd/src/network/wait-online/wait-online-manager.c

Source group: `group-008750-1a453b2f6055`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/network/wait-online/wait-online-link.c`

- **Purpose**
  - Implements `Link` lifecycle and state refresh logic for wait-online.
  - Consumes RTNL link events (`RTM_NEWLINK`/`RTM_DELLINK`) and networkd monitor data to keep per-interface readiness state current.

- **Important symbols / configuration**
  - `link_free()`: removes link from manager hashmaps (`links_by_index`, `links_by_name` incl. altnames), frees DNS/state fields.
  - `link_new()`: creates `Link`, initializes defaults (`required_operstate = LINK_OPERSTATE_RANGE_DEFAULT`), attaches deferred DNS config from `dns_configuration_by_link_index`.
  - `link_update_name()`: handles `IFLA_IFNAME` rename, with guard against kernel-reported mismatches via `format_ifname(ifindex, ...)`.
  - `link_update_altnames()`: updates alt names from `IFLA_PROP_LIST` / `IFLA_ALT_IFNAME` and maintains name index map.
  - `rtnl_process_link()`: central RTNL callback handler; creates/updates/deletes `Link`, triggers `link_update_monitor()`.
  - `link_update_monitor()`: queries networkd status knobs (`required_for_online`, operstate range, required family, v4/v6 address states, setup state) via `sd_network_*`.

- **Dependencies**
  - libsystemd netlink/network APIs: `sd_netlink_*`, `sd_rtnl_*`, `sd_network_*`.
  - Manager-owned hashmaps and DNS objects (`dns-configuration.h`).
  - Parsing helpers from `network-util` (`parse_operational_state_range`, address family/state parsing).

- **Integration role**
  - Acts as data-plane adapter between kernel/netlink + networkd metadata and manager policy evaluation (`manager_configured()`).

- **Risks**
  - Partial update tolerance: many monitor parse/query failures are logged and ignored, potentially masking bad state.
  - Name/altnames map consistency is sensitive to update ordering and allocation failures.
  - DNS config handoff race is mitigated (stash by ifindex), but still dependent on event timing.

- **Study notes**
  - Return-value semantics intentionally non-fatal in callbacks (`return 0` after warnings) to keep event loop alive.
  - `ret` in `link_update_monitor()` preserves last non-OK diagnostic status, not first.

---

### `sources/base-system/systemd/src/network/wait-online/wait-online-link.h`

- **Purpose**
  - Defines `Link` state model consumed by wait-online readiness checks.

- **Important symbols / configuration**
  - `struct Link` fields:
    - Identity/indexing: `ifindex`, `ifname`, `altnames`, `flags`.
    - Policy/status: `required_for_online`, `required_operstate`, `operational_state`, `required_family`, `ipv4_address_state`, `ipv6_address_state`, `state`.
    - DNS gating: `dns_configuration`.
  - Public functions: `rtnl_process_link()`, `link_update_monitor()`.

- **Dependencies**
  - Forward refs: `Manager`, `DNSConfiguration`.
  - Network type enums from `network-util.h`.

- **Integration role**
  - Shared contract between RTNL handling and manager readiness logic.

- **Risks**
  - Ownership semantics are implicit (especially `dns_configuration` replacement), requires careful pairing with manager/link free paths.

- **Study notes**
  - Header is minimal; behavior is driven almost entirely by corresponding `.c` logic.

---

### `sources/base-system/systemd/src/network/wait-online/wait-online-manager.c`

- **Purpose**
  - Orchestrates event-driven wait-online decision loop: RTNL events, network monitor updates, and optional DNS configuration monitoring.

- **Important symbols / configuration**
  - Filtering/policy:
    - `manager_ignore_link()`: skips loopback, non-requested interfaces, non-required links, explicitly ignored names/patterns.
    - `get_state_range()`: precedence chain for operstate range: CLI per-interface > manager global > link default.
  - Readiness evaluation:
    - `manager_link_is_online()`: returns tri-state-like outcomes (`true`, `false` unmanaged, negative transient/unsatisfied errors).
    - Enforces setup state (`pending/unmanaged/configured/...`), operstate range, required IP family/address state, optional DNS accessibility.
  - Global completion:
    - `manager_configured()`: implements `--any` vs all-required semantics for CLI-specified interfaces or auto-discovered managed interfaces.
  - Event wiring:
    - RTNL: `manager_rtnl_listen()` + `on_rtnl_event()`.
    - networkd monitor FD: `manager_network_monitor_listen()` + `on_network_event()`.
    - resolved varlink DNS stream: `manager_dns_configuration_listen()` + `on_dns_configuration_event()` (with reconnect on disconnect).
  - Lifecycle:
    - `manager_new()`: sets event loop, optional timeout timer, starts listeners.
    - `manager_free()`: frees links first (owns `Link` objects), then monitors/event/varlink/DNS state.

- **Dependencies**
  - libsystemd subsystems: `sd-event`, `sd-netlink`, `sd-network-monitor`, `sd-varlink`, `sd-json`.
  - DNS helpers (`dns_configuration_from_json`, `dns_is_accessible`, search-domain helpers).
  - Hashmap/string utilities and link module APIs.

- **Integration role**
  - Core policy engine for `systemd-networkd-wait-online`; decides when to exit success based on evolving link + DNS state.

- **Risks**
  - Complex readiness semantics may be hard to reason about (different handling for unmanaged/offline between CLI and auto modes).
  - DNS monitor reconnect path can repeatedly reconnect under instability.
  - Behavior depends on nuanced negative codes (`-EAGAIN`, `-EBUSY`, `-EADDRNOTAVAIL`) and branch-specific treatment.

- **Study notes**
  - Important behavioral comments reference issues (`#29506`, `#27822`) indicating historical edge-case fixes.
  - `hashmap_clear(dns_configuration_by_link_index)` on each DNS event means stale per-link DNS is dropped unless refreshed immediately.

---

### `sources/base-system/systemd/src/network/wait-online/wait-online-manager.h`

- **Purpose**
  - Defines `Manager` aggregate state and public manager APIs.

- **Important symbols / configuration**
  - Core maps: `links_by_index`, `links_by_name`.
  - External/non-owned CLI config: `command_line_interfaces_by_name`, `ignored_interfaces`.
  - Policy toggles: `required_operstate`, `required_family`, `any`, `requires_dns`.
  - Event/IO handles: RTNL, network monitor, event loop, varlink client.
  - DNS state: global `dns_configuration`, deferred `dns_configuration_by_link_index`.
  - APIs: `manager_new()`, `manager_free()`, `manager_configured()`.

- **Dependencies**
  - Forward refs for `Link` and `DNSConfiguration`.
  - Network enums/types from `network-util.h`.

- **Integration role**
  - Shared state contract across wait-online main program and link/manager internals.

- **Risks**
  - Mixed ownership model (some fields explicitly non-owned) can cause misuse if constructors/callers diverge.

- **Study notes**
  - Cleanup macro `DEFINE_TRIVIAL_CLEANUP_FUNC(Manager*, manager_free)` enables scoped manager lifetime in callers.

---

### `sources/base-system/systemd/src/network/wait-online/wait-online.c`

- **Purpose**
  - CLI entrypoint for `systemd-networkd-wait-online`: parse options, initialize manager, block until readiness or timeout.

- **Important symbols / configuration**
  - Global args:
    - `arg_timeout` default `120s`.
    - `arg_interfaces` (`-i IFNAME[:MIN[:MAX]]`) stores per-interface operstate requirements.
    - `arg_ignore`, `arg_required_operstate`, `arg_required_family` (`-4/-6`), `arg_any`, `arg_requires_dns`, `arg_quiet`.
  - `parse_interface_with_operstate_range()`: validates IF name and inserts into hashmap with duplicate detection.
  - `parse_argv()`: handles help/version and wait-online options including `--dns[=BOOL]`.
  - `run()`: logging setup, `manager_new()`, immediate `manager_configured()` fast-path, then event loop with notify status and timeout handling.

- **Dependencies**
  - Option parsing framework (`options.h`, `parse-argument.h`), table/help formatting, logging utilities.
  - Manager module (`wait-online-manager.h`) for runtime behavior.

- **Integration role**
  - Thin control-plane wrapper around manager; translates CLI policy into manager configuration and exit status.

- **Risks**
  - Global mutable args simplify single-run binary but make reuse/testing harder.
  - Behavior correctness heavily delegated to manager; CLI layer mostly validation and plumbing.

- **Study notes**
  - Uses `notify_start()` status updates for service manager visibility.
  - Exits success when already configured before entering event loop.

