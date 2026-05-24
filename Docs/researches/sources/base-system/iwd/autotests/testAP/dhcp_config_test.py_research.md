# Research: sources/base-system/iwd/autotests/testAP/dhcp_config_test.py

Source group: `group-003381-f9f7b9e8d4bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testAP/TestAP1.psk`
- Purpose: Seed client-side saved network profile for `TestAP1` in AP/client mode transition tests.
- Important config: `[Settings] AutoConnect=False` disables automatic association.
- Dependencies: Loaded via `IWD.copy_to_storage(...)` in Python tests.
- Integration role: Ensures connection attempts are explicit/test-driven, not background auto-connect.
- Risks: File is minimal; if other required PSK fields are expected externally, behavior depends on iwd test harness conventions.
- Study notes: This file mainly controls connection policy, not authentication parameters.

### `sources/base-system/iwd/autotests/testAP/TestAP2.ap`
- Purpose: AP profile template for `TestAP2`.
- Important config: `[Security] Passphrase=Password2`.
- Dependencies: Copied via `IWD.copy_to_ap(...)`; later mutated in `test_valid_ciphers`.
- Integration role: Baseline AP security config used for AP startup and cipher validation loops.
- Risks: Runtime mutation with shell append can cause stale/duplicate keys across iterations if cleanup fails.
- Study notes: SSID binding appears file-name driven (`TestAP2.ap`), not explicitly declared here.

### `sources/base-system/iwd/autotests/testAP/connection_test.py`
- Purpose: Core AP/client interoperability tests: connect, AP start from client-capable device, and cipher matrix validation.
- Important symbols/config: `IWD`, `ctx.start_process(iwctl ...)`, `validate(...)`, `client_connect(...)`; cipher set `['TKIP','CCMP-128','GCMP-128','CCMP-256','GCMP-256']`.
- Dependencies: `iwd` wrapper, `config.ctx`, helper functions from `validation.py`, shell writes to `/tmp/iwd/ap/TestAP2.ap`.
- Integration role: Exercises both D-Bus style API (`dev.start_ap`) and CLI path (`iwctl`) plus AP mode switching.
- Risks: Uses `os.system` string interpolation for config writes; broad `except` in cipher loop hides root cause details; lifecycle correctness depends on `IWD.clear_storage()` in `finally` and `tearDown`.
- Study notes: `test_valid_ciphers` is high-value coverage for negotiated group/pairwise behavior and can expose driver/firmware capability mismatches.

### `sources/base-system/iwd/autotests/testAP/dhcp_config_test.py`
- Purpose: Verifies AP DHCP range override behavior using SSID-specific AP config versus global `main.conf`.
- Important symbols/config: `IWD(True, '/tmp/dhcp')`, namespace `ns0`, `validate(..., sta_ip_info=('192.168.1.3', ctx), ap_ip_info=('192.168.1.1', ns0))`.
- Dependencies: `config.ctx` namespaces, `validation.validate`, AP config fixture `dhcp/APConfig.ap`.
- Integration role: Confirms multi-namespace address assignment and connectivity checks in AP mode.
- Risks: Hard-coded IP expectations can fail if DHCP policy changes; relies on specific namespace/radio mapping from `hw.conf`.
- Study notes: Explicitly disconnects extra devices to reduce contention and keep lease expectations deterministic.

### `sources/base-system/iwd/autotests/testAP/dhcp_test.py`
- Purpose: Tests DHCP subnet pool exhaustion/reuse across multiple simultaneous APs.
- Important symbols/config: expects `dev4.start_ap(...)` to raise `iwd.AlreadyExistsEx`; validates reused AP IP after `dev1.stop_ap()`.
- Dependencies: `iwd` exceptions, `testutil.test_ip_address_match`, `validation.validate`.
- Integration role: Capacity and resource-release regression test for AP DHCP allocator.
- Risks: IP assertion uses fallback branch (`192.168.80.1/.2` or `.17/.18`) indicating environment variability; broad `except` can mask unexpected failure modes.
- Study notes: Key behavioral invariant is “stopped AP releases subnet/IP slot for later AP creation.”

### `sources/base-system/iwd/autotests/testAP/failure_test.py`
- Purpose: Negative-authentication scenario while ensuring device can return to normal client operation.
- Important symbols/config: local `client_connect`, `PSKAgent('InvalidPassword')`, expected `iwd.FailedEx` on connect.
- Dependencies: `iwd`, `hostapd` test AP (`psk-ccmp.conf`), `testutil`.
- Integration role: Guards failure-path correctness and AP/client role transitions on same hardware.
- Risks: `sys.path.append('../util')` is brittle; cleanup depends on `finally: dev1.stop_ap()`; imported `sys, os` mostly unused.
- Study notes: Test structure validates both failure handling and post-failure recovery path.

### `sources/base-system/iwd/autotests/testAP/hw.conf`
- Purpose: Testbed topology definition.
- Important config: `num_radios=6`, `start_iwd=0`, hostapd on `rad0`, namespace `ns0=rad5`.
- Dependencies: Consumed by harness that provisions radios/namespaces/hostapd.
- Integration role: Enables scenarios requiring many devices plus one isolated namespace for DHCP tests.
- Risks: Strong coupling to available virtual/physical radios; misprovisioned environment invalidates many tests.
- Study notes: `start_iwd=0` implies tests control iwd startup explicitly rather than relying on harness default.

### `sources/base-system/iwd/autotests/testAP/main.conf`
- Purpose: iwd runtime config for scan behavior determinism.
- Important config: `[Scan] DisableMacAddressRandomization=true`.
- Dependencies: Loaded by iwd under test.
- Integration role: Stabilizes scan/discovery results and may simplify matching in test assertions.
- Risks: Diverges from privacy-default production behavior; can hide issues tied to randomized MAC scanning.
- Study notes: This is a test determinism knob, not functional AP logic.

### `sources/base-system/iwd/autotests/testAP/psk-ccmp.conf`
- Purpose: hostapd fixture for baseline WPA2-PSK/CCMP AP (`TestAP1`).
- Important config: `wpa=2`, `wpa_key_mgmt=WPA-PSK`, `wpa_pairwise=CCMP`, passphrase `Password1`, channel 2.
- Dependencies: Used by `HostapdCLI(config='psk-ccmp.conf')`.
- Integration role: External AP reference network for client-connect and recovery checks.
- Risks: Fixed channel and security mode may not reflect all regulatory/device states; no WPA3 coverage here.
- Study notes: Serves as control AP while iwd-managed AP tests run in parallel scenarios.

### `sources/base-system/iwd/autotests/testAP/scan_test.py`
- Purpose: Confirms scan visibility behavior when same device is running AP mode.
- Important symbols/config: `dev.start_ap('TestAP2', 'Password2')`, `dev.scan()`, assert one network named `TestAP1`.
- Dependencies: `iwd.IWD`; implicit dependency on pre-existing `TestAP1` AP (via harness hostapd setup).
- Integration role: Regression check for scan filtering/ordering during AP operation.
- Risks: Assumes deterministic single-network environment; fragile if additional APs are present.
- Study notes: Expected result implies self-hosted AP is not listed in scan results for that device.

### `sources/base-system/iwd/autotests/testAP/validation.py`
- Purpose: Shared connection validation helpers used across AP tests.
- Important symbols/config: `validate(...)` and `client_connect(...)`; uses `PSKAgent`, `NetworkType.psk`, `testutil` link/IP checks.
- Dependencies: `iwd`, `hostapd`, `testutil`.
- Integration role: Centralizes connect/disconnect assertions, type checks, and optional IP verification.
- Risks: `validate` only calls `ap_dev.stop_ap()` when `ip_checks=True`; callers using `ip_checks=False` must stop AP themselves; exception paths rely on external cleanup for registered PSK agents in some branches.
- Study notes: `sta_ip_info`/`ap_ip_info` tuple parameters are key for cross-namespace connectivity assertions without direct interface-pair checks.

