# Research: sources/base-system/iwd/autotests/testDPP/state_change_test.py

Source group: `group-003394-8b7d6e08ca61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testDPP/connection_test.py`
**Purpose**
- End-to-end DPP interoperability tests between iwd and wpa_supplicant for both enrollee and configurator roles, including channel-switch, delayed AP availability, no-ACK resilience, and `iwctl` client-path coverage.

**Important symbols / config**
- Core actors: `IWD`, `DeviceProvisioning`, `Wpas`, `HostapdCLI`, `Hwsim`, `ctx`.
- DPP entrypoints under test: `dpp_start_enrollee`, `dpp_start_configurator`, `dpp_stop`.
- `Hwsim` rule (`rule0`) drops one DPP action frame (`match ... 01 01`) to simulate no-ACK behavior.
- Uses `ctx.start_process(['iwctl', 'dpp', ...])` to validate CLI-driven DPP flows.

**Dependencies**
- Depends on `wpas.conf`, `hostapd.conf`, and test utility wrappers in `../util`.
- Assumes a working object-condition waiter (`wait_for_object_condition`) and device state model (`DeviceState.connected` in expression strings).

**Integration role**
- Validates that iwd can both consume DPP credentials (enrollee) and provision peers (configurator), and that DBus API + CLI API behave consistently.

**Risks**
- State checks are event/timing-sensitive; flakiness possible around AP reload timing and async waits.
- `DeviceState` is referenced in string conditions without direct import in this file, creating implicit coupling to waiter eval context.
- Broad `except` in teardown can hide real cleanup regressions.

**Study notes**
- Good map for DPP role transitions and expected event sequence from “bootstrap URI” to connection.
- Compare this file against PKEX tests for retransmit strategy differences.

---

## `sources/base-system/iwd/autotests/testDPP/existingProfile.psk`
**Purpose**
- Fixture profile with intentionally wrong passphrase to test overwrite/repair behavior during DPP/PKEX onboarding.

**Important symbols / config**
- `[Security] Passphrase=IncorrectPassphrase`.

**Dependencies**
- Consumed by PKEX tests that copy it into `/tmp/ns0/ssidCCMP.psk` or hidden profile variants.

**Integration role**
- Simulates stale/bad known-network state before provisioning.

**Risks**
- If reused accidentally outside negative-path tests, it can force misleading connection failures.

**Study notes**
- Treat as a “pre-existing corrupted profile” seed.

---

## `sources/base-system/iwd/autotests/testDPP/hostapd.conf`
**Purpose**
- Open AP test fixture for main DPP scenarios.

**Important symbols / config**
- 2.4 GHz (`hw_mode=g`, `channel=6`), SSID `ssidCCMP`.
- WPA2-PSK CCMP (`wpa=2`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`).

**Dependencies**
- Used by `HostapdCLI('hostapd.conf')` in connection/PKEX/state-change tests.

**Integration role**
- Canonical target network whose credentials are transferred via DPP/PKEX.

**Risks**
- Fixed channel and single AP profile can hide multi-band/channel edge cases.

**Study notes**
- Baseline “known-good secure AP” for comparing hidden-network behavior.

---

## `sources/base-system/iwd/autotests/testDPP/hw.conf`
**Purpose**
- Testbed topology declaration for hwsim-based automation.

**Important symbols / config**
- `num_radios=5`, `hwsim_medium=yes`, `start_iwd=0`.
- Binds `rad0` to `wpas.conf`, `rad1` to `hostapd.conf`, `rad2` to `ssidHidden.conf`.
- Declares namespace mapping: `ns0=rad3`.

**Dependencies**
- Consumed by test harness/orchestrator, not directly by test methods.

**Integration role**
- Enables dual-iwd-instance scenarios (default namespace + `/tmp/ns0` namespace) used heavily in PKEX tests.

**Risks**
- Misalignment between radio mapping and test assumptions causes non-obvious failures.

**Study notes**
- Key file for understanding why PKEX tests manage two devices and two storage roots.

---

## `sources/base-system/iwd/autotests/testDPP/pkex_test.py`
**Purpose**
- Comprehensive PKEX workflow tests: iwd as enrollee/configurator, retransmission handling, timeout/version rejection, existing-profile replacement, and hidden-network propagation.

**Important symbols / config**
- Helper methods:
- `start_wpas_pkex(...)` and `stop_wpas_pkex()` encapsulate supplicant-side setup.
- `start_iwd_pkex_configurator(...)` prepares iwd-configurator with live AP connectivity and optional `SharedCodeAgent`.
- `restart_wpas_if_needed()` retries around known wpa_supplicant no-ACK fragility (up to 10 cycles).
- Hwsim drop rules for exchange/reveal frame variants (`...01 08`, `...01 0a`, `...01 09`).
- Namespace split: default iwd + `IWD(... iwd_storage_dir='/tmp/ns0', namespace=ns0)`.

**Dependencies**
- Uses `hostapd.conf`, `ssidHidden.conf`, `ssidCCMP.psk`, `ssidHidden.psk`, `existingProfile.psk`, `wpas.conf`.
- Relies on DPP/PKEX event strings (`DPP-AUTH-SUCCESS`, `DPP-CONF-RECEIVED`, `DPP-FAIL`, RX/TX traces).

**Integration role**
- Primary interoperability and migration-path coverage: validates credential transfer semantics, preserved settings (`SendHostname=true`, `Hidden=true`), and recovery from bad existing profiles.

**Risks**
- Highly timing-dependent; retries mask but do not eliminate flakiness.
- Event-string assertions are brittle to log format changes.
- Teardown swallows exceptions, potentially hiding stuck PKEX sessions.
- Hardcoded `/tmp/ns0` path can collide with parallel runs.

**Study notes**
- Best file to learn expected PKEX frame/state progression and known interop pain points with wpa_supplicant.

---

## `sources/base-system/iwd/autotests/testDPP/ssidCCMP.psk`
**Purpose**
- Valid known-network profile fixture for `ssidCCMP`.

**Important symbols / config**
- Correct passphrase `secret123`.
- Additional behavior flag: `[IPv4] SendHostname=true`.

**Dependencies**
- Copied into iwd storage by multiple tests.

**Integration role**
- Baseline profile used both as connection prerequisite and as source data that should be propagated during provisioning.

**Risks**
- If passphrase or SSID diverges from `hostapd.conf`, many tests fail with misleading DPP symptoms.

**Study notes**
- `SendHostname=true` is explicitly checked post-provisioning in PKEX tests.

---

## `sources/base-system/iwd/autotests/testDPP/ssidHidden.conf`
**Purpose**
- Hidden-SSID AP fixture for testing hidden-network onboarding and profile propagation.

**Important symbols / config**
- SSID `ssidHidden`, channel 6.
- WPA/TKIP legacy config (`wpa=1`, `wpa_pairwise=TKIP`), passphrase `secret123`.
- `ignore_broadcast_ssid=1` makes network hidden.

**Dependencies**
- Driven via `HostapdCLI('ssidHidden.conf')` in PKEX hidden-network tests.

**Integration role**
- Exercises non-broadcast SSID behavior and hidden-setting persistence.

**Risks**
- TKIP/WPA1 is legacy; behavior may differ on stricter modern stacks.

**Study notes**
- Pair with `ssidHidden.psk` assertions to confirm hidden metadata carryover.

---

## `sources/base-system/iwd/autotests/testDPP/ssidHidden.psk`
**Purpose**
- Profile fixture for hidden SSID network.

**Important symbols / config**
- Correct passphrase `secret123`.
- `[Settings] Hidden=true`.

**Dependencies**
- Used when provisioning to hidden AP scenarios.

**Integration role**
- Confirms profile representation for hidden networks is preserved/generated correctly.

**Risks**
- Missing/incorrect `Hidden=true` would cause scan/connect behavior mismatches for hidden SSIDs.

**Study notes**
- Directly validated in PKEX tests by reading `/tmp/ns0/ssidHidden.psk`.

---

## `sources/base-system/iwd/autotests/testDPP/state_change_test.py`
**Purpose**
- Verifies DPP lifecycle interactions with device state changes and autoconnect semantics.

**Important symbols / config**
- `auto_connect()` helper establishes a connected baseline using `ssidCCMP.psk`.
- Tests ensure:
- configurator stops on disconnect,
- enrollee stops on connect,
- enrollee triggers disconnect when started while connected,
- autoconnect restoration behavior depends on prior state (stays on vs stays off).

**Dependencies**
- Uses `IWD`, `DeviceState`, and class-level AP setup via `HostapdCLI("hostapd.conf")`.
- Minimal direct use of wpas/hwsim here (imports include unused symbols, likely shared template residue).

**Integration role**
- Guards state-machine correctness separate from full interop flows; catches regressions in DPP start/stop policy.

**Risks**
- Async state transitions can race under load.
- Assertions inspect internal field (`_device_provisioning.started`), coupling tests to implementation detail.

**Study notes**
- Useful for understanding policy-level behavior (autoconnect toggling) independent of PKEX/auth frame details.

---

## `sources/base-system/iwd/autotests/testDPP/wpas.conf`
**Purpose**
- wpa_supplicant control/config fixture for DPP test role.

**Important symbols / config**
- `ctrl_interface=/tmp/rad1-p2p-wpas`.
- `pmf=2` (mandatory PMF), `dpp_config_processing=2` (external config flow behavior), `p2p_disabled=1`, `update_config=0`.

**Dependencies**
- Used by `Wpas('wpas.conf')` wrappers across DPP/PKEX tests.

**Integration role**
- Defines supplicant-side DPP behavior and control socket used by test automation.

**Risks**
- PMF/DPP processing mode changes can alter compatibility outcomes and event timing.
- Fixed ctrl path can clash if tests run concurrently without isolation.

**Study notes**
- Central to reproducing interop behavior seen in retry logic and DPP event assertions.

