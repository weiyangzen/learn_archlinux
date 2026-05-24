# Research: sources/base-system/systemd/src/network/org.freedesktop.network1.service

Source group: `group-008745-b451a3073b34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/network/networkd-wwan.c`
- **Purpose:** Implements networkd’s WWAN data-plane glue: tracks ModemManager modems/bearers, maps bearer properties to link addresses/routes, and controls DHCPv4/DHCPv6/RA behavior based on bearer IP method/state.
- **Important symbols/config:**
  - Object lifecycle: `bearer_new/free`, `modem_new/free`, `bearer_drop`.
  - Lookups: `bearer_get_by_path`, `modem_get_by_path`, `link_get_modem`, `link_get_bearer`.
  - Apply logic: `link_apply_bearer_impl`, `link_apply_bearer`, `bearer_update_link`.
  - Config parsers: `config_parse_mm_route_metric`, `config_parse_mm_allowed_auth`, `config_parse_mm_ip_family`.
- **Dependencies:** networkd core (`Link`, `Manager`, address/route request APIs), `sd-bus` slots, `sd-dhcp-client`, `sd-dhcp6-client`, `sd-ndisc`, hashmap/set utilities.
- **Integration role:** Receives bearer state/properties (from WWAN D-Bus handling elsewhere), then converges kernel link config to modem-provided config and readiness state (`link_check_ready`, `LINK_STATE_CONFIGURING` transitions).
- **Risks/edge cases:**
  - Explicit FIXME in `bearer_set_name`: reconnect/reload ordering can replace an existing interface-name mapping.
  - Partial failure tolerance (e.g., stop DHCP/NDISC failures logged but may continue) can leave mixed state.
  - Linear scans over all modems for link lookup.
- **Study notes:** Follow `link->bearer_messages` + `link->bearer_configured` lifecycle; understand mark/unmark/remove pattern for stale WWAN-sourced addresses/routes.

## FILE: `sources/base-system/systemd/src/network/networkd-wwan.h`
- **Purpose:** Declares WWAN modem/bearer data model and APIs used across networkd WWAN components.
- **Important symbols/config:** `struct Bearer` (IP methods, IPs, DNS, MTU, connected flag), `struct Modem` (identity, port binding, bearer maps, modem state/reconnect state), parser prototypes for MM-related config keys.
- **Dependencies:** `in-addr-util.h`, `network-util.h`, `networkd-wwan-bus.h`, conf parser forward decls.
- **Integration role:** Shared contract between WWAN bus/event code and link configuration code.
- **Risks:** Ownership is pointer-heavy (`char*`, `Hashmap*`, bus slots), so misuse outside declared lifecycle helpers can leak or desync maps.
- **Study notes:** Field comments document D-Bus property mapping; use this as the schema reference when reading WWAN bus parsers.

## FILE: `sources/base-system/systemd/src/network/networkd.c`
- **Purpose:** Main entrypoint for `systemd-networkd` daemon startup and event loop.
- **Important symbols/config:** `run()` orchestration: argv parse, privilege drop, runtime dir creation, `manager_new/setup/load/enumerate/start`, then `sd_event_loop`.
- **Dependencies:** service/bus setup utilities, manager subsystem, privilege/capability helpers.
- **Integration role:** Bootstraps all networkd subsystems and exposes bus/log control objects.
- **Risks:** Runtime directory creation failures are non-fatal warnings; capability set must remain aligned with features (includes `CAP_SYS_ADMIN`, `CAP_BPF`).
- **Study notes:** Startup order matters (setup → parse global conf → load per-link configs → enumerate → deserialize → start).

## FILE: `sources/base-system/systemd/src/network/networkd.conf`
- **Purpose:** Default global config template for networkd (`[Network]`, `[DHCPv4]`, `[DHCPv6]`, etc.).
- **Important symbols/config:** Keys like `ManageForeignRoutes`, `RouteTable`, forwarding/privacy/domain behavior, DHCP client/server defaults.
- **Dependencies:** Parsed by networkd config parser (not active unless uncommented/overridden).
- **Integration role:** Baseline config documentation and default behavior reference.
- **Risks:** Mostly comments; real behavior depends on runtime merged config (`/etc` + drop-ins).
- **Study notes:** Use `systemd-analyze cat-config systemd/networkd.conf` to inspect effective merged config.

## FILE: `sources/base-system/systemd/src/network/org.freedesktop.network1.conf`
- **Purpose:** D-Bus bus config for `org.freedesktop.network1`.
- **Important symbols/config:** Service user `systemd-network` can own/send/receive; default context can send to and receive from `org.freedesktop.network1`.
- **Dependencies:** D-Bus system bus policy loader.
- **Integration role:** Enables IPC access control for networkd’s bus name.
- **Risks:** Default policy is intentionally broad for client communication; authorization is further constrained by method-level polkit in other files.
- **Study notes:** Separate bus reachability from operation authorization (polkit).

## FILE: `sources/base-system/systemd/src/network/org.freedesktop.network1.policy`
- **Purpose:** Polkit action definitions for privileged network1 operations.
- **Important symbols/config:** Action IDs for DNS/NTP/domain/default-route/LLMNR/mDNS/DNSSEC/reload/reconfigure/link management, mostly `auth_admin`/`auth_admin_keep`.
- **Dependencies:** polkit daemon + networkd D-Bus method annotations.
- **Integration role:** Authorization layer for mutating networkd state via D-Bus.
- **Risks:** If polkit policy is loosened downstream, high-impact operations become easier to trigger.
- **Study notes:** Map each action ID to corresponding D-Bus method implementations when auditing security.

## FILE: `sources/base-system/systemd/src/network/org.freedesktop.network1.service`
- **Purpose:** D-Bus service activation metadata for `org.freedesktop.network1`.
- **Important symbols/config:** `Name=org.freedesktop.network1`, `Exec=/bin/false`, `SystemdService=dbus-org.freedesktop.network1.service`.
- **Dependencies:** D-Bus activation + systemd unit aliasing.
- **Integration role:** Redirects bus activation to systemd-managed service rather than launching directly from D-Bus.
- **Risks:** `Exec=/bin/false` is expected; confusion possible if interpreted as broken service file.
- **Study notes:** This pattern enforces systemd ownership of lifecycle.

## FILE: `sources/base-system/systemd/src/network/systemd-networkd.pkla`
- **Purpose:** Legacy polkit local authority rule granting `systemd-network` ability to set transient hostname/timezone and read product UUID.
- **Important symbols/config:** `Identity=unix-user:systemd-network`, specific hostname1/timedate1 actions, `ResultAny=yes`.
- **Dependencies:** Legacy `.pkla` polkit backend.
- **Integration role:** Back-compat permission mechanism on systems still using pkla.
- **Risks:** pkla is legacy/deprecated in many deployments; behavior may vary by distro/polkit version.
- **Study notes:** Compare with JS rule file for current policy path.

## FILE: `sources/base-system/systemd/src/network/systemd-networkd.rules`
- **Purpose:** Polkit JavaScript rule equivalent to pkla permissions for `systemd-network`.
- **Important symbols/config:** `polkit.addRule(...)` allowing three action IDs when `subject.user == "systemd-network"`.
- **Dependencies:** polkit JS rules engine.
- **Integration role:** Grants networkd service-user cross-service operations needed for hostname/timezone workflows.
- **Risks:** Compromise of `systemd-network` account would inherit these permissions.
- **Study notes:** Keep action list minimal; verify parity with pkla and actual runtime needs.

## FILE: `sources/base-system/systemd/src/network/test-modem-manager-mock.c`
- **Purpose:** Minimal fake ModemManager D-Bus service for WWAN/bearer tests.
- **Important symbols/config:** Handlers for `GetManagedObjects`, `Properties.GetAll` on bearer, `Modem.Simple.Connect`; CLI args for interface/IP/gateway/prefix.
- **Dependencies:** `sd-bus`, `sd-event`, systemd option/help/log helpers.
- **Integration role:** Supplies deterministic modem/bearer replies so networkd WWAN path can be tested without real modem hardware/daemon.
- **Risks:** Very narrow protocol surface (no async signals/state transitions, mostly static connected modem); may miss real-world MM timing/ordering issues.
- **Study notes:** Comment notes protocol quirk: networkd expects an interface-name string before bearer `a{sv}` in `GetAll` reply.

## FILE: `sources/base-system/systemd/src/network/test-network-tables.c`
- **Purpose:** Verifies enum↔string conversion tables and sparse mappings for multiple networking domains.
- **Important symbols/config:** `test_table(...)`, `test_table_sparse(...)` for bond, DHCPv6, LLDP, NDISC, tunnel, address family, etc.
- **Dependencies:** table macros/helpers and many util headers providing conversion tables.
- **Integration role:** Regression guard for parser/serializer stability across textual config and runtime reporting.
- **Risks:** Focuses on mapping consistency, not behavioral semantics.
- **Study notes:** `link_state` intentionally excluded as non-reversible mapping.

## FILE: `sources/base-system/systemd/src/network/test-network.c`
- **Purpose:** Unit tests for parsing/serialization and manager utility behavior.
- **Important symbols/config:** Tests for address deserialization, route-table name/number mapping, VRF table parsing, manager enumeration, DHCP hostname shortening.
- **Dependencies:** manager setup code, route utilities, hostname helpers, hashmap/strv/test framework.
- **Integration role:** Protects core config/data handling logic used by networkd runtime.
- **Risks:** Some environment-dependent paths are skipped (`manager_load_config` may return `-EPERM`), reducing coverage in restricted environments.
- **Study notes:** `route_tables` test captures reserved-table constraints (`default/main/local`) and invalid-pair reset semantics.

## FILE: `sources/base-system/systemd/src/network/test-networkd-address.c`
- **Purpose:** Tests `FORMAT_LIFETIME()` output for key lifetime values.
- **Important symbols/config:** Cases for `now`, `USEC_INFINITY`, and near-boundary future times.
- **Dependencies:** `networkd-address.h`, clock/time utilities, test framework.
- **Integration role:** Guards user-visible lifetime formatting paths.
- **Risks:** Includes acknowledged racy cases due timing granularity/slower environments.
- **Study notes:** Useful quick check when changing lifetime formatting macros.

## FILE: `sources/base-system/systemd/src/network/test-networkd-conf.c`
- **Purpose:** Broad parser test suite for networkd config fields and edge cases.
- **Important symbols/config:** DUID type/raw parsing, ethernet address parsing (single/multi), address section parsing, match list parsing, multipath route parser behavior/dedup.
- **Dependencies:** config parser stack, manager/network objects, ordered set/hash/set utilities.
- **Integration role:** High-value regression net for config ingestion correctness and corner-case handling.
- **Risks:** Some quirky accepted inputs are codified (e.g., comment notes `11::` raw DUID acceptance as questionable); behavior changes may require deliberate test updates.
- **Study notes:** Multipath tests clearly define semantic identity rules (default weight vs explicit weight 1, device-only vs gateway routes).

## FILE: `sources/base-system/systemd/src/network/test-networkd-util.c`
- **Purpose:** Tests allocation-based stringification of network config state bitmasks.
- **Important symbols/config:** `network_config_state_to_string_alloc` over each single-bit state and `~0u`.
- **Dependencies:** `networkd-util.h`, test framework.
- **Integration role:** Basic sanity check for debug/status string conversion.
- **Risks:** Minimal coverage; does not validate parsing back or consumer behavior.
- **Study notes:** Good smoke test after extending `NetworkConfigState` flags.

