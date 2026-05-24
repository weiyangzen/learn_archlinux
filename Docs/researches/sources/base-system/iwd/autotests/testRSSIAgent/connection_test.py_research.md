# Research: sources/base-system/iwd/autotests/testRSSIAgent/connection_test.py

Source group: `group-003436-791523ac6d5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/iwd/autotests/testRSSIAgent/connection_test.py](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testRSSIAgent/connection_test.py)
- **Purpose**: End-to-end autotest for iwd RSSI signal-agent callbacks, validating that level notifications fire on threshold crossings and stay quiet for intra-band RSSI jitter.
- **Important symbols/config**:
  - `TstAgent(iwd.SignalAgent)`: captures `device_path`, `level`, and increments `calls` in `handle_new_level`.
  - `Test.test_rssi_agent`: full scenario flow (radio rule setup, connect, threshold tests, re-register with different threshold sets, disconnect).
  - `test_list(rssi_pairs)`: core helper that checks expected level transitions and non-notification windows.
  - Threshold sets: `[-20, -40, -60, -80]` (5 levels incl. out-of-range) then `[-35, -65]` (3 levels).
- **Dependencies**:
  - Local autotest helpers: `iwd`, `IWD`, `NetworkType`, `Hwsim`.
  - Runtime environment expecting hwsim radios + hostapd AP (`TestOpen`).
  - `wait_for_object_condition`/`wait` timing behavior is central to correctness.
- **Integration role**: Exercises user-space signal-agent API against simulated kernel/mac80211 RSSI behavior, complementing connection tests with signal-quality event semantics.
- **Risks / fragility**:
  - Timing-sensitive; relies on gradual RSSI averaging and fixed sleeps (`0.5s`), can be flaky under load.
  - Uses string conditions (e.g., `'obj.state == DeviceState.connected'`), which depend on evaluation context and symbol availability.
  - Mutates shared `rule.signal` frequently; concurrent test interference would be problematic if isolation breaks.
- **Study notes**:
  - Signal units appear in hundredths of dBm (`-4000` => about `-40 dBm`).
  - Notification contract inferred: callback only on level bucket change, not every RSSI update.

### [sources/base-system/iwd/autotests/testRSSIAgent/hw.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testRSSIAgent/hw.conf)
- **Purpose**: Testbed hardware/simulation topology for this autotest.
- **Important symbols/config**:
  - `num_radios=2`: one station side + one AP side expected.
  - `hwsim_medium=yes`: enables shared simulated RF medium.
  - `[HOSTAPD] rad0=open.conf`: binds AP radio to open-network config.
- **Dependencies**:
  - hwsim-enabled kernel/test harness.
  - hostapd integration in autotest framework.
- **Integration role**: Provides deterministic RF environment so `connection_test.py` can drive RSSI transitions via hwsim rules.
- **Risks**:
  - Misalignment between radio indexing and harness assumptions can break setup.
  - If hwsim medium behavior changes, RSSI transition timing may drift.
- **Study notes**:
  - This file is minimal but critical; most test semantics depend on this exact two-radio open-AP layout.

### [sources/base-system/iwd/autotests/testRSSIAgent/main.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testRSSIAgent/main.conf)
- **Purpose**: iwd runtime override for predictable scan behavior.
- **Important symbols/config**:
  - `[Scan] DisableMacAddressRandomization=true`.
- **Dependencies**:
  - iwd must load this config in autotest context.
- **Integration role**: Reduces scan-time variability/identity churn that could otherwise affect discovery/association determinism.
- **Risks**:
  - Test passes may depend on non-default privacy behavior; could mask issues related to randomized scanning flows.
- **Study notes**:
  - Typical autotest tradeoff: determinism over production-like privacy defaults.

### [sources/base-system/iwd/autotests/testRSSIAgent/open.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testRSSIAgent/open.conf)
- **Purpose**: hostapd AP profile used by the RSSI-agent test.
- **Important symbols/config**:
  - `hw_mode=g`, `channel=1`: 2.4GHz legacy mode/channel.
  - `ssid=TestOpen`, `utf8_ssid=1`: open network SSID expected by test script.
- **Dependencies**:
  - hostapd compatibility with provided mode/channel.
  - Client test logic specifically calls `get_ordered_network('TestOpen', full_scan=True)`.
- **Integration role**: Defines the target AP identity and PHY context that the station connects to before RSSI-level validation.
- **Risks**:
  - Hardcoded SSID couples strongly to test code.
  - Channel 1 assumptions may conflict with external policy/regulatory defaults in non-isolated runs.
- **Study notes**:
  - Security intentionally open to isolate RSSI-agent behavior from auth/4-way handshake complexity.

