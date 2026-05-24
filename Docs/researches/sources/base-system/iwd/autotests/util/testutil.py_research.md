# Research: sources/base-system/iwd/autotests/util/testutil.py

Source group: `group-003452-e3c8f8599bbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/util/config.py`
- Purpose: Minimal global test context holder; exposes `ctx` for cross-module runtime wiring.
- Important symbols/configuration: `ctx = {}` placeholder, expected to be replaced by test-runner `TestContext`.
- Dependencies: None directly; imported by nearly every util module.
- Integration role: Dependency injection anchor for bus access, process control, waits, and environment metadata.
- Risks: Default `dict` has no methods like `get_bus()`; any import-time use before initialization will fail hard.
- Study notes: Confirm where `ctx` is assigned concrete object and whether initialization ordering is guaranteed.

### `sources/base-system/iwd/autotests/util/ead.py`
- Purpose: DBus wrapper around `net.connman.ead` for adapter discovery and state inspection in tests.
- Important symbols/configuration: `EAD_SERVICE`, `EAD_ADAPTER_INTERFACE`, `Adapter`, `AdapterList`, `EAD.list_adapters(wait_to_appear, max_wait)`.
- Dependencies: `dbus`, `GLib`, local `iwd.AsyncOpAbstract`/`IWDDBusAbstract`, shared `ctx`.
- Integration role: Lets tests wait for EAD service ownership, track `InterfacesAdded/Removed`, and read adapter properties (`Active`, `Connected`, `Authenticated`).
- Risks: Class-level `_bus = ctx.get_bus()` executes at import time; breaks if `ctx` not ready. Signal-driven map mutation is not synchronized.
- Study notes: Trace how tests construct `EAD()` relative to context setup and service startup timing.

### `sources/base-system/iwd/autotests/util/hlrauc.py`
- Purpose: Local UNIX-dgram HLR/AuC emulator for hostapd SIM/AKA auth test flows.
- Important symbols/configuration: `AuthCenter`, `_read_config`, `_process_data` handlers for `SIM-REQ-AUTH`, `AKA-REQ-AUTH`, `AKA-AUTS`, Milenage helpers `_get_milenage` and `_resync_autn`.
- Dependencies: `socket`, `threading`, `os`, `signal`, `Crypto.Cipher.AES`.
- Integration role: Supplies deterministic/auth-derived responses to external test components (notably hostapd) over a local socket.
- Risks: Multiple suspicious slice assignments in `_get_milenage`/AUTN building (`[6:2]`, `[9:6]`, etc.) suggest logic defects; broad `except:` hides failures; destructor cleanup is non-deterministic.
- Study notes: Validate against known Milenage vectors and check config file format expectations (`IMSI:...` colon fields).

### `sources/base-system/iwd/autotests/util/hostapd.py`
- Purpose: Control/event wrapper for `hostapd_cli` and control socket operations in AP-side tests.
- Important symbols/configuration: `HostapdCLI` singleton-per-config, `cmdline`, event queue (`self.events`), operations like `set_value`, `reload`, `eapol_reauth`, `chan_switch`, neighbor/BTM helpers.
- Dependencies: `socket`, `select`, `GLib`, `ctx` process/wait helpers.
- Integration role: Drives AP behavior and event assertions while tests exercise IWD station/AP interactions.
- Risks: Heavy reliance on string parsing and control-socket timing; cleanup in `__del__`; `os.system` usage in `set_address`; event list is mutable shared state without locking.
- Study notes: Check hostapd config defaults in `/tmp/<config>` because unknown keys are intentionally rejected by `set_value`.

### `sources/base-system/iwd/autotests/util/hwsim.py`
- Purpose: DBus API layer for `net.connman.hwsim` rule/radio management plus spoofed 802.11 frame injection.
- Important symbols/configuration: `Rule`, `RuleSet`, `Radio`, `RadioList`, `Hwsim`, spoof helpers (`spoof_disassociate`, `spoof_deauthenticate`, `spoof_eap_fail`, `spoof_invalid_ptk_1_of_4`).
- Dependencies: `dbus`, `scapy` (`Dot11`, `EAPOL`, etc.), local `iwd.AsyncOpAbstract`, shared `ctx`.
- Integration role: Enables network-condition simulation (drop/delay/match rules) and crafted frame attacks for protocol robustness tests.
- Risks: Several apparent implementation bugs:
  - `RuleSet._interfaces_added_handler` and `RadioList._interfaces_added_handler` construct objects with wrong args.
  - `RuleSet._interfaces_removed_handler` / `RadioList._interfaces_removed_handler` reference `_dict` instead of `self._dict`.
  - `drop_ack` / `match_offset` getters use `self._properties([...])` instead of indexing.
  - `Radio.__str__` references nonexistent `destination`.
- Study notes: This file likely needs corrective pass before trusting dynamic signal-path behavior in tests.

### `sources/base-system/iwd/autotests/util/iwd.py`
- Purpose: Core autotest client library for IWD DBus: device/network abstractions, async operation helpers, agent implementations, and test utilities.
- Important symbols/configuration: DBus constants (`IWD_*`), exception mapping (`_convert_dbus_ex`), `AsyncOpAbstract`, `IWDDBusAbstract`, key models (`Device`, `Network`, `KnownNetwork`, `OrderedNetwork`, `IWD`), agent classes (`PSKAgent`, `SignalAgent`, `SharedCodeAgent`), P2P classes.
- Dependencies: `dbus`, `dbus.service`, `dbus.mainloop.glib`, `GLib`, filesystem/process ops via `os`, shared `ctx`.
- Integration role: Foundation module used by almost all other util wrappers and tests; standardizes waits, property tracking, and daemon lifecycle.
- Risks:
  - `_wait_for_object_condition` uses `eval` on condition strings.
  - Shell-based file deletion (`rm -rf`) via `os.system`.
  - Mutable default args (`passphrases=[]`, `users=[]`, `list=[]`).
  - Probable bug in `Device._wps_manager`: assigns `_wps_manager_if` local variable, returns undefined/non-instance variable.
  - Extensive destructor-based cleanup can be timing-sensitive.
- Study notes: Prioritize understanding `ctx.non_block_wait` semantics; many correctness guarantees depend on it.

### `sources/base-system/iwd/autotests/util/ofono.py`
- Purpose: Thin helper to gate on `org.ofono`, power modem, and wait for `SimAuthentication` interface availability.
- Important symbols/configuration: `SIM_AUTH_IFACE`, `Ofono.enable_modem`, `wait_for_sim_auth`.
- Dependencies: `dbus`, `GLib`, shared `ctx`.
- Integration role: Bridges cellular/SIM auth prerequisites for tests involving EAP-SIM/AKA paths.
- Risks: Timeout/error text typo (`SimAuthetication`); assumes modem path validity and property semantics without additional guards.
- Study notes: Confirm caller provides correct modem object path and that ofono backend emits `PropertyChanged` as expected.

### `sources/base-system/iwd/autotests/util/testutil.py`
- Purpose: Low-level connectivity/assertion toolkit for interface-level packet, IP, and route verification.
- Important symbols/configuration: `raw_if_socket`, `tx/test_connected`, `test_ifaces_connected`, `test_iface_operstate`, `test_ip_address_match`, `test_ip_connected`, `get_routes4/get_routes6`, `RouteInfo`.
- Dependencies: Linux raw sockets/ioctl/procfs (`/proc/net/*`), `iwd`, shared `ctx`.
- Integration role: Validates data-plane behavior independently of high-level DBus states; used as ground-truth checks.
- Risks: Requires elevated/raw-socket capability and Linux-specific procfs formats; timing flakiness mitigated only by limited retries.
- Study notes: Distinguish expected failures (`expect_fail=True`) vs true regressions when interpreting test output.

### `sources/base-system/iwd/autotests/util/wpas.py`
- Purpose: Runtime manager/control client for `wpa_supplicant`, including P2P and DPP command/event workflows.
- Important symbols/configuration: `Wpas._start_wpas`, control socket multiplexing (`_get_socket`), event parser `_event_parse`, P2P methods (`p2p_find/connect/...`), DPP methods (`dpp_*`), cleanup lifecycle.
- Dependencies: `wpa_supplicant` binary, UNIX datagram sockets, `GLib`, `ctx`, local `utils.Process`.
- Integration role: Acts as peer/reference supplicant in interoperability and provisioning tests against IWD/hostapd flows.
- Risks: Event parsing is partial (limited escaping support), global/static mutable state (`ctrl_count`, class attrs), cleanup path handling includes remote ctrl paths, and command/result sequencing is timing-sensitive.
- Study notes: Verify `ctx.wpas_interfaces` provisioning and control interface paths before diagnosing higher-level P2P/DPP failures.

