# Research: sources/base-system/iwd/autotests/testRRM/connection_test.py

Source group: `group-003435-bc395fe22a79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testRRM/connection_test.py`

**Purpose**
- End-to-end autotest for iwd + hostapd RRM beacon report behavior during a successful WPA2-PSK connection.
- Validates that different beacon request payload variants produce expected hostapd `BEACON-RESP-RX` status codes.

**Important symbols / configuration**
- Beacon request fixtures:
  - `basic_beacon`, `beacon_with_ssid`, `beacon_passive`, `beacon_active`, `beacon_passive_duration`, `beacon_passive_disabled`.
- Core classes/imports:
  - `IWD`, `PSKAgent`, `NetworkType` (from `iwd` util layer), `HostapdCLI`, `testutil`.
- Test flow:
  - Connect to `ssidRRM` with PSK `secret123`.
  - Assert network type is `NetworkType.psk`.
  - Wait for device state transitions via `wait_for_object_condition`.
  - Trigger hostapd beacon requests via `hapd.req_beacon(...)`.
  - Parse event tokens from `hapd.wait_for_event(...).split(' ')` and check `event[3]` success/failure (`'00'` expected for success).

**Dependencies**
- Python unittest runtime.
- iwd autotest utility modules in `../util` (`iwd`, `testutil`, likely DBus wrappers).
- hostapd control/test harness (`HostapdCLI`) and hostapd configs in same test directory.
- Hardware/regulatory behavior controlled by `hw.conf` (US domain, multiple radios).

**Integration role**
- Bridges station-side iwd connection state with AP-side hostapd RRM request/response verification.
- Uses two AP configs (RRM SSID + secondary SSID) to validate filtering and scanning modes.
- Confirms disallowed-frequency passive request path returns non-success status in US regulatory domain.

**Risks / fragility**
- Event parsing by fixed positional index `event[3]` is brittle to format changes.
- Timing sensitivity due to repeated `wd.wait(1)` and asynchronous events.
- TODOs indicate missing direct verification that passive/active scans were actually initiated.
- Assumes `devices[0]` and available radios; may fail in constrained or reordered environments.

**Study notes**
- Compare beacon payload hex structures with 802.11k beacon request format to map each behavior claim.
- Trace `HostapdCLI.req_beacon` implementation to confirm argument semantics and expected event schema.
- Investigate whether iwd exposes scan telemetry to replace TODO comments with assertable checks.

---

## `sources/base-system/iwd/autotests/testRRM/hw.conf`

**Purpose**
- Testbed orchestration config for this RRM test suite.

**Important symbols / configuration**
- `[SETUP]`
  - `num_radios=3`: requires three radios in harness.
  - `max_test_exec_interval_sec=40`: execution timeout budget.
  - `reg_domain=US`: regulatory domain used by test logic.
- `[HOSTAPD]`
  - `rad0=ssidRRM.conf`
  - `rad1=ssidOther.conf`

**Dependencies**
- Consumed by the autotest framework runner and hostapd launcher.
- Ties directly to local hostapd config files in this directory.

**Integration role**
- Establishes two AP instances plus regulatory constraints that enable the “disabled frequency” negative assertion in `connection_test.py`.

**Risks**
- Hard hardware requirement (`num_radios=3`) can block execution on smaller setups.
- Regulatory-domain-dependent behavior may differ if environment overrides `US`.

**Study notes**
- Confirm why `num_radios=3` is needed when only two hostapd radios are configured (likely includes station radio).
- Verify framework behavior when radio count/reg domain cannot be satisfied.

---

## `sources/base-system/iwd/autotests/testRRM/ssidOther.conf`

**Purpose**
- hostapd profile for secondary AP (`ssidOther`) used as alternate beacon source.

**Important symbols / configuration**
- `hw_mode=g`, `channel=11`: 2.4 GHz AP used in passive/active scan checks.
- `ssid=ssidOther`.
- WPA2-PSK:
  - `wpa=2`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`.
- `rrm_beacon_report=1`: enables RRM beacon reporting support.

**Dependencies**
- hostapd runtime and control interface at `/var/run/hostapd`.
- Referred by `hw.conf` as `rad1`.

**Integration role**
- Provides non-primary SSID target expected in wildcard/passive/active beacon report responses.

**Risks**
- Fixed channel and mode assumptions can conflict with local RF constraints.
- Shared passphrase with primary AP may hide auth-separation issues (acceptable here but worth noting).

**Study notes**
- Useful to inspect whether channel 11 selection is intentional for testing passive/active scan behavior specifically.

---

## `sources/base-system/iwd/autotests/testRRM/ssidRRM.conf`

**Purpose**
- Primary hostapd profile for target network `ssidRRM` used for client association and SSID-filtered RRM checks.

**Important symbols / configuration**
- `hw_mode=a`, `channel=36`: 5 GHz AP.
- `ssid=ssidRRM`.
- WPA2-PSK settings match test (`secret123`, CCMP).
- `rrm_beacon_report=1`.
- 802.11n-related settings:
  - `ieee80211n=1`
  - `ht_capab=[HT40+]`

**Dependencies**
- hostapd control interface `/var/run/hostapd`.
- Referred by `hw.conf` as `rad0`.
- Matched by `connection_test.py` network selection (`get_ordered_network('ssidRRM')`).

**Integration role**
- Acts as connection anchor AP; test asserts beacon requests can return this AP and/or alternate AP depending on request type/filter.

**Risks**
- Channel 36 and HT40+ may be unsupported or constrained in some test environments.
- Coupling to regulatory setup can impact deterministic behavior.

**Study notes**
- Cross-check hostapd capability negotiation logs if intermittent association/report failures occur on 5 GHz HT40 setups.

