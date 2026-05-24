# Research: sources/base-system/iwd/autotests/testPMKSA-SAE/connection_test.py

Source group: `group-003432-59f128c3fdb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/autotests/testPMKSA-SAE/connection_test.py`

**Purpose**
- Validates iwd behavior for SAE + PMKSA lifecycle: first join via SAE, second join via cached PMKSA (no SAE group negotiation), then fallback to SAE after AP-side PMKSA flush.

**Important symbols / flow**
- `Test.validate_connection(...)`: core scenario driver.
- `PSKAgent("secret123")`: supplies SAE passphrase to iwd.
- `device.get_ordered_network(ssid, full_scan=True)`: resolves target network and verifies `NetworkType.psk`.
- `hostapd.sta_status(device.address)`: checks whether `sae_group` is present.
- `hostapd.pmksa_flush()`: invalidates AP cache to force PMKSA failure path.
- `device.wait_for_event("pmksa-invalid-pmkid")`: confirms invalid PMKID handling before reconnect success.

**Dependencies**
- iwd test helpers: `IWD`, `PSKAgent`, `NetworkType` (from `../util/iwd`).
- AP control wrapper: `HostapdCLI`.
- link-state assertions: `testutil.test_iface_operstate`, `testutil.test_ifaces_connected`.
- unittest lifecycle (`setUpClass`, `setUp`, `tearDown`).

**Integration role**
- Acts as an end-to-end auth/regression test in iwd autotests using hwsim + hostapd config `ssidSAE.conf`.
- Verifies interoperability assumptions between iwd roaming/auth logic and hostapd PMKSA cache behavior.

**Risks / fragility**
- Timing sensitivity (`wd.wait(2)`, `wd.wait(5)`) can cause flakes under slow CI.
- Assumes single device from `wd.list_devices(1)` and stable ordering.
- Assumes `sta_status` omits `sae_group` on PMKSA-based reauth; hostapd output differences could affect assertion.
- `sys.path.append('../util')` is path-fragile if test execution root changes.

**Study notes**
- This test encodes expected semantic distinction:
  - initial connect => SAE exchange visible (`sae_group == 19`),
  - cached reconnect => PMKSA path (no SAE group field),
  - stale PMKSA after AP flush => invalid PMKID event then SAE retry.

---

### FILE: `sources/base-system/iwd/autotests/testPMKSA-SAE/hw.conf`

**Purpose**
- Declares testbed topology and harness behavior for this autotest.

**Important configuration**
- `num_radios=2`: two simulated radios available.
- `start_iwd=0`: harness should not auto-start iwd (test controls startup).
- `hwsim_medium=yes`: use mac80211_hwsim shared medium simulation.
- `[HOSTAPD] rad0=ssidSAE.conf`: bind AP radio 0 to provided hostapd config.

**Dependencies**
- Consumed by iwd autotest infrastructure/harness (not by Python test directly).

**Integration role**
- Supplies runtime environment prerequisites so `connection_test.py` can orchestrate iwd and hostapd deterministically.

**Risks / fragility**
- Mismatch between declared radios and available hwsim devices will fail setup.
- `start_iwd=0` requires test code to initialize iwd correctly; otherwise silent setup gaps.

**Study notes**
- This file is minimal but critical: it pins AP config source and disables automatic iwd startup to allow explicit lifecycle control in test code.

---

### FILE: `sources/base-system/iwd/autotests/testPMKSA-SAE/ssidSAE.conf`

**Purpose**
- hostapd configuration for an SAE-only WPA2 AP used by PMKSA/SAE transition test.

**Important configuration**
- `ssid=ssidSAE`, `channel=1`, `hw_mode=g`: basic AP identity/radio setup.
- `wpa=2`, `wpa_key_mgmt=SAE`, `wpa_pairwise=CCMP`: RSN with SAE auth and CCMP cipher.
- `sae_password=secret123`: credential matching test’s `PSKAgent`.
- `sae_groups=19`: constrains SAE group; asserted by test.
- `ieee80211w=2`: mandatory PMF, typical for SAE security posture.
- `sae_pwe=0`: specific SAE PWE derivation mode.
- `rsn_preauth=1`: RSN preauth enabled.

**Dependencies**
- Loaded by `HostapdCLI(config='ssidSAE.conf')`.
- Behavior observed via `sta_status` and `pmksa_flush` in Python test.

**Integration role**
- Provides deterministic AP-side auth policy needed to distinguish SAE handshake vs PMKSA cache usage in assertions.

**Risks / fragility**
- Any change to `sae_groups` or credential must stay aligned with test expectations (`expected_group=19`, `"secret123"`).
- Security-mode flags (`ieee80211w`, SAE settings) may interact with hostapd/iwd version differences and alter event sequencing.

**Study notes**
- The test’s correctness depends on this config being strictly SAE-focused so PMKSA transitions are unambiguous.

