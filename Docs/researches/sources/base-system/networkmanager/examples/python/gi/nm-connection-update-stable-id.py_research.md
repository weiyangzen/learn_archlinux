# Research: sources/base-system/networkmanager/examples/python/gi/nm-connection-update-stable-id.py

Source group: `group-003909-0b6a80942bba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/examples/python/gi/README`
- **Purpose:** States that this directory demonstrates calling `libnm` from Python via GObject Introspection.
- **Important symbols/configuration:** No code; conceptual scope only (`NM` GI bindings).
- **Dependencies:** Implies `python3-gi` + `libnm` typelibs.
- **Integration role:** Entry note for the whole Python/GI example set.
- **Risks:** None in file; no operational guidance/version caveats.
- **Study notes:** Treat as index header, then read scripts by feature area (profiles, devices, DNS, OVS, WireGuard, secrets).

## `sources/base-system/networkmanager/examples/python/gi/add_connection.py`
- **Purpose:** Creates and asynchronously adds a new Ethernet connection profile.
- **Important symbols/configuration:** `create_profile()`, `NM.SimpleConnection`, `NM.SettingConnection/Wired/IP4/IP6`, `add_connection_async()`, optional `persistent`.
- **Dependencies:** `gi.repository` (`NM`, `GLib`), `uuid`, running NetworkManager daemon.
- **Integration role:** Minimal “create profile + submit to NM settings service” flow.
- **Risks:** CLI parse check `if sys.argv[2] in "persistent"` accepts arbitrary substrings; no rollback/cleanup path on partial failures.
- **Study notes:** Good starter for setting composition and async callback lifecycle (`*_finish` + `MainLoop.quit()`).

## `sources/base-system/networkmanager/examples/python/gi/checkpoint.py`
- **Purpose:** CLI for checkpoint lifecycle: show/create/destroy/rollback/adjust timeout.
- **Important symbols/configuration:** `NM.CheckpointCreateFlags`, path validation helpers, `checkpoint_*` async APIs, `--last` resolution by highest D-Bus checkpoint number.
- **Dependencies:** `NM.Client`, `GLib.MainLoop`, `re`, NetworkManager checkpoint support.
- **Integration role:** Demonstrates transactional networking operations and recovery semantics.
- **Risks:** Several exception paths use `e.message` (Python 3 compatibility issue); permissive warning on missing checkpoint path rather than hard failure.
- **Study notes:** Useful reference for mapping human input (`NUMBER`, `--last`) to canonical D-Bus object paths.

## `sources/base-system/networkmanager/examples/python/gi/deactivate-all.py`
- **Purpose:** Deactivates active connections, optionally filtered by connection type.
- **Important symbols/configuration:** `connection_types` allowlist; iterates `client.get_active_connections()` and calls `deactivate_connection()`.
- **Dependencies:** `NM.Client`; GI constants for setting names.
- **Integration role:** Batch “down” operation example for operational scripting.
- **Risks:** Uses `e.message` in error output; type list may lag newer NM connection kinds.
- **Study notes:** Simple pattern for filtering by `ac.get_connection_type()` before control actions.

## `sources/base-system/networkmanager/examples/python/gi/device-reapply.py`
- **Purpose:** Gets/modifies/reapplies the **applied** runtime device connection (not just stored profile).
- **Important symbols/configuration:** Modes `get|reapply|modify`, keyfile conversion helpers (`NM.keyfile_read/write`), `get_applied_connection_async`, `reapply_async`, optional `--version-id`, `--preserve-external-ip`.
- **Dependencies:** `NM`, `GLib`, stdin/keyfile text format, active device.
- **Integration role:** Shows live configuration manipulation and version-guarded reapply flow.
- **Risks:** `reapply_flags = 1` hardcodes enum value instead of named constant; potential fragility if enum changes.
- **Study notes:** Strong example of round-tripping connection objects through keyfile text for manual editing pipelines.

## `sources/base-system/networkmanager/examples/python/gi/device-state-ip4config.py`
- **Purpose:** Waits for device activation and then reads `ip4-config`.
- **Important symbols/configuration:** `state-changed` signal, dynamic connection to `notify::ip4-config`, quits when config object appears.
- **Dependencies:** `NM.Client`, GLib signal/event loop.
- **Integration role:** Demonstrates property change ordering after state transitions.
- **Risks:** Uses numeric state `100` instead of enum constant; brittle/readability issue.
- **Study notes:** Good for understanding why IP config often arrives after activation state change events.

## `sources/base-system/networkmanager/examples/python/gi/dns.py`
- **Purpose:** Monitors and prints NetworkManager DNS configuration changes.
- **Important symbols/configuration:** `notify::dns-configuration`, `get_dns_configuration()`, per-entry fields (nameservers, domains, interface, priority, vpn).
- **Dependencies:** `NM.Client`, GLib main loop.
- **Integration role:** Read-only observer for resolver state as NM updates it.
- **Risks:** No debounce; frequent events can produce noisy output.
- **Study notes:** Use as baseline to inspect split-DNS behavior and per-interface resolver priorities.

## `sources/base-system/networkmanager/examples/python/gi/firewall-zone.py`
- **Purpose:** Reads or updates `connection.zone` (firewall zone) on a connection profile.
- **Important symbols/configuration:** Finds profile by id/UUID; edits `NM.SettingConnection` `zone`; commits changes.
- **Dependencies:** `NM.Client`, GLib loop.
- **Integration role:** Example of “read-modify-write whole profile” rather than per-property D-Bus calls.
- **Risks:** Print formatting is broken (`print(... ) % (...)`), likely raising runtime errors; callback/commit API usage appears outdated.
- **Study notes:** Concept is valuable, but code likely needs Python 3/API modernization before practical use.

## `sources/base-system/networkmanager/examples/python/gi/get-active-connections.py`
- **Purpose:** Lists currently active connections.
- **Important symbols/configuration:** `get_active_connections()`, prints id/uuid/type.
- **Dependencies:** `NM.Client`.
- **Integration role:** Basic inventory command equivalent for active sessions.
- **Risks:** No filtering or error handling.
- **Study notes:** Minimal smoke test for NM client access and daemon reachability.

## `sources/base-system/networkmanager/examples/python/gi/get-devices.py`
- **Purpose:** Lists real and placeholder devices.
- **Important symbols/configuration:** `get_all_devices()`, `is_real()`, type description, state.
- **Dependencies:** `NM.Client`.
- **Integration role:** Device inventory with realized vs unrealized separation.
- **Risks:** Output is informational only; no stable machine-readable format.
- **Study notes:** Useful when diagnosing why profiles exist for devices not currently realized.

## `sources/base-system/networkmanager/examples/python/gi/get-interface-flags.py`
- **Purpose:** Prints interface flags for devices.
- **Important symbols/configuration:** `get_interface_flags()`, `NM.utils_enum_to_str(NM.DeviceInterfaceFlags, ...)`.
- **Dependencies:** `NM.Client`.
- **Integration role:** Quick visibility into kernel/interface capability/state flags from NM.
- **Risks:** None major; display-only.
- **Study notes:** Good companion to `get-devices.py` when debugging carrier/admin/iface flag differences.

## `sources/base-system/networkmanager/examples/python/gi/get-lldp-neighbors.py`
- **Purpose:** Dumps LLDP neighbor attributes for a specific interface.
- **Important symbols/configuration:** `dev.get_lldp_neighbors()`, per-neighbor attribute type checks (`s`, `u` variants).
- **Dependencies:** `NM.Device`, `GLib.VariantType`.
- **Integration role:** Topology/neighbor introspection via NM’s LLDP cache.
- **Risks:** Only handles string/uint attr types; silently ignores others.
- **Study notes:** Extend with additional variant handlers for fuller LLDP key coverage.

## `sources/base-system/networkmanager/examples/python/gi/get_ips.py`
- **Purpose:** Displays IPv4/IPv6 addresses, gateways, routes, and DNS from device IP configs.
- **Important symbols/configuration:** `get_ip4_config()/get_ip6_config()`, address/route iteration, DNS fields including IPv4 WINS.
- **Dependencies:** `socket`, `NM.Client`.
- **Integration role:** Read-only introspection of effective per-device L3 state.
- **Risks:** Output formatting is human-centric; not robust for parsing.
- **Study notes:** Helpful for comparing applied runtime config to stored profile settings.

## `sources/base-system/networkmanager/examples/python/gi/gmaincontext.py`
- **Purpose:** Advanced demonstration of using `NM.Client` with explicit `GMainContext` and async APIs.
- **Important symbols/configuration:** `MainLoopRun` context manager, async `Gio.bus_get`, async NMClient init, `dbus_call`, shutdown handling via `get_context_busy_watcher()`/`wait_shutdown()`.
- **Dependencies:** `NM`, `GLib`, `Gio`, careful event-loop management.
- **Integration role:** Teaches lifecycle, cancellation, timeout, and cleanup patterns for non-trivial async apps.
- **Risks:** Complex control flow; comments note known odd behavior around exceptions/reference leaks; easy to misuse nested contexts.
- **Study notes:** High-value reference for production-grade async design, especially shutdown correctness.

## `sources/base-system/networkmanager/examples/python/gi/list-connections.py`
- **Purpose:** Lists configured connection profiles and all setting key/values.
- **Important symbols/configuration:** `get_connections()`, `for_each_setting_value()`.
- **Dependencies:** `NM.Client`.
- **Integration role:** Broad profile inspection tool for settings service data.
- **Risks:** Potentially exposes secrets/large output depending on NM behavior.
- **Study notes:** Useful for discovering exact setting/property names as serialized by libnm.

## `sources/base-system/networkmanager/examples/python/gi/nm-add-connection2.py`
- **Purpose:** Clones an existing connection and adds it via `add_connection2` with storage/autoconnect flags.
- **Important symbols/configuration:** `NM.SettingsAddConnection2Flags` (`TO_DISK`, `IN_MEMORY`, `BLOCK_AUTOCONNECT`), clone by id/uuid, optional new id/uuid.
- **Dependencies:** `NM.Client`, async add callback loop.
- **Integration role:** Example for newer add API with flag-driven behavior.
- **Risks:** `--clone` parser checks `argv[0]` where `argv[1]` seems intended for `id|uuid`; can mis-handle qualified clone syntax.
- **Study notes:** Good counterpart to `nm-update2.py` for add-vs-update semantics.

## `sources/base-system/networkmanager/examples/python/gi/nm-connection-update-stable-id.py`
- **Purpose:** Increments a profile’s `stable-id` suffix (`...-N`) and updates profile.
- **Important symbols/configuration:** Selector by id/uuid, regex suffix increment, `con.update2(...BLOCK_AUTOCONNECT...)`.
- **Dependencies:** `re`, `NM.Client`, async update callback.
- **Integration role:** Focused example of targeted property mutation using clone + `update2`.
- **Risks:** Assumes existing `stable-id`; exits on absent value.
- **Study notes:** Shows safe “clone-edit-update” approach without mutating original object directly.

## `sources/base-system/networkmanager/examples/python/gi/nm-keyfile.py`
- **Purpose:** Demonstrates keyfile parse/write hooks around `NM.keyfile_read()` and `NM.keyfile_write()`.
- **Important symbols/configuration:** custom handler callbacks (`WARN`, `WRITE_CERT`), `get_context()`, optional debug via `DEBUG=1`, post-parse `verify()`.
- **Dependencies:** `GLib.KeyFile`, libnm keyfile handler APIs.
- **Integration role:** Deep example for custom import/export behavior and diagnostics.
- **Risks:** Uses `e.message` (Python 3 issue); global counters and verbose debug can clutter.
- **Study notes:** Strong reference for intercepting parser warnings and manipulating keyfile serialization flow.

## `sources/base-system/networkmanager/examples/python/gi/nm-up-many.py`
- **Purpose:** Activates many profiles in parallel with throttling and async state tracking.
- **Important symbols/configuration:** env-tunable concurrency (`NUM_PARALLEL_STARTING`, `NUM_PARALLEL_IN_PROGRESS`), `Activation` state machine, `Manager.ac_run()`, explicit NMClient cleanup.
- **Dependencies:** `NM`, `GLib`, reliable event-loop iteration.
- **Integration role:** Demonstrates high-throughput orchestration pattern over async activation APIs.
- **Risks:** Complexity and callback orchestration can be hard to reason about; no per-profile retry strategy.
- **Study notes:** Good template for bounded parallelism and aggregate success/failure reporting.

## `sources/base-system/networkmanager/examples/python/gi/nm-update2.py`
- **Purpose:** Updates an existing connection with `update2` and selectable persistence/reapply flags.
- **Important symbols/configuration:** `NM.SettingsUpdate2Flags` (`TO_DISK`, `IN_MEMORY*`, `BLOCK_AUTOCONNECT`, `VOLATILE`, `NO_REAPPLY`), flexible connection selection.
- **Dependencies:** `NM.Client`, async callback.
- **Integration role:** Canonical “update2 flag behavior” example.
- **Risks:** No content mutation before update (clone is unchanged), so mostly demonstrates flag effects and API invocation.
- **Study notes:** Pair with a real setting edit to observe flag impacts in practice.

## `sources/base-system/networkmanager/examples/python/gi/nm-wg-set`
- **Purpose:** Reads/modifies WireGuard profile fields and peer definitions in NM connection profiles.
- **Important symbols/configuration:** selectors (`id|uuid|interface`), parser for WG-style args, secret flag handling, peer add/update/remove, commit via `commit_changes`.
- **Dependencies:** `NM.SettingWireGuard`, `NM.WireGuardPeer`, file-based key loading, NM profile APIs.
- **Integration role:** Full-featured profile editor for WireGuard-specific settings.
- **Risks:** Multiple Python-2-era issues (`long`, `e.message`, legacy base64 helpers); `_arg_parse_int` upper-bound check appears incorrect; `do_get()` uses global `conn` instead of parameter name.
- **Study notes:** Rich domain example, but requires modernization/refactoring before reliable automation use.

## `sources/base-system/networkmanager/examples/python/gi/ovs-external-ids.py`
- **Purpose:** Gets/sets/applies OVS `external-ids` and `other-config` on profiles or applied device config.
- **Important symbols/configuration:** modes `get/set/apply`, typed key prefixes (`e:`/`o:`), regex selection, cloning + `update2`, device reapply path, optional `--test`, optional `ovs-vsctl` inspection.
- **Dependencies:** `NM`, `GLib`, `re`, `subprocess`, optional `sudo`/Open vSwitch tools.
- **Integration role:** Comprehensive config-manipulation utility bridging NM settings and OVS runtime verification.
- **Risks:** `ovs-vsctl` execution requires privilege/tool presence; eventual-consistency workaround (`wait 500ms`) indicates race sensitivity after `update2`.
- **Study notes:** Strong example of robust CLI parsing and multi-target application (stored profile vs active device).

## `sources/base-system/networkmanager/examples/python/gi/secret-agent.py`
- **Purpose:** Minimal custom `NM.SecretAgentOld` implementation to supply missing secrets.
- **Important symbols/configuration:** subclass overrides `do_get_secrets`, `do_save_secrets`, `do_delete_secrets`; hardcoded PSK for SSID `home`.
- **Dependencies:** `NM`, `GLib`, secret agent registration through libnm.
- **Integration role:** Demonstrates agent-side secret callback contract and error signaling (`NOSECRETS`).
- **Risks:** Hardcoded secret is insecure; `SecretAgentOld` API may be legacy.
- **Study notes:** Good skeleton for integrating secure secret backends (keyring, vault, prompt agent).

## `sources/base-system/networkmanager/examples/python/gi/setting-user-data.py`
- **Purpose:** Reads/filters/sets/deletes `connection.user-data` key-value pairs.
- **Important symbols/configuration:** `get/set` mode parser, filters by repeated `id|uuid`, regex key selection in get mode, optional `--set-gobject` bypass path.
- **Dependencies:** `NM.SettingUser`, `re`.
- **Integration role:** Demonstrates metadata enrichment on connection profiles without affecting connectivity semantics.
- **Risks:** `--set-gobject` can push values that `set_data()` would reject; can create invalid state.
- **Study notes:** Useful for attaching automation tags/ownership metadata to NM profiles.

## `sources/base-system/networkmanager/examples/python/gi/show-wifi-networks.py`
- **Purpose:** Ensures fresh Wi-Fi scan then prints AP/device details including security and signal bars.
- **Important symbols/configuration:** scan staleness threshold, `request_scan_async`, AP flags to security mapping, locale setup for Unicode bars.
- **Dependencies:** `NM.DeviceType.WIFI`, `GLib.MainLoop`, `locale`, timing APIs.
- **Integration role:** End-to-end Wi-Fi discovery/inspection sample.
- **Risks:** Scan wait is timeout-based; may miss late results; uses dynamic enum access patterns that are less obvious.
- **Study notes:** Good reference for interpreting WPA/RSN flags and translating strength/frequency into human-readable diagnostics.

## `sources/base-system/networkmanager/examples/python/gi/update-ip4-method.py`
- **Purpose:** Updates a connection’s IPv4 method (`auto` or `manual/static`) and optional address/gateway.
- **Important symbols/configuration:** profile lookup by UUID, ensure `SettingIP4Config`, set `method`, optional `NM.IPAddress`.
- **Dependencies:** `NM`, `GLib`, `socket`.
- **Integration role:** Small targeted edit flow using `commit_changes`.
- **Risks:** For manual mode it adds address without explicitly clearing existing addresses; repeated runs can accumulate entries.
- **Study notes:** Clear example of mutating one setting while preserving rest of profile.

## `sources/base-system/networkmanager/examples/python/gi/vpn-import.py`
- **Purpose:** Imports a VPN file by trying available NM VPN editor plugins, then adds resulting connection.
- **Important symbols/configuration:** `NM.VpnPluginInfo.list_load()`, `load_editor_plugin()`, `import_()`, `connection.normalize()`, `add_connection_async`.
- **Dependencies:** Installed VPN editor plugins; `NM.Client`; GLib loop.
- **Integration role:** Demonstrates plugin-based config ingestion into NM settings.
- **Risks:** Success depends on plugin availability/compatibility; first successful importer wins.
- **Study notes:** Practical pattern for “best-effort import across multiple providers.”

## `sources/base-system/networkmanager/examples/python/gi/wifi-p2p.py`
- **Purpose:** Scans Wi-Fi P2P peers and connects to the first discovered peer using a generated profile.
- **Important symbols/configuration:** profile with type `wifi-p2p`, `SettingWifiP2P` peer MAC and WFD IEs, `start_find`, delayed peer inspection, `add_and_activate_connection2`.
- **Dependencies:** Presence of `NM.DeviceType.WIFI_P2P` device and peer discovery support.
- **Integration role:** Demonstrates P2P discovery-to-activation workflow.
- **Risks:** Auto-connects first peer without selection logic; fixed timeout and hardcoded WFD IEs may not fit all devices.
- **Study notes:** Good base for adding peer selection, retries, and richer capability filtering.

