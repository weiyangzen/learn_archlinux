# Research: sources/base-system/iwd/autotests/testFrameFuzzing/test_frame_fuzzing.py

Source group: `group-003416-26368f33b245`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testFrameFuzzing/fake_ap.py`

**Purpose**
Implements a minimal fake AP beacon transmitter for fuzz-style tests. It can emit crafted 802.11 beacon frames either to stdout (`stdio`) or directly on a wireless interface in monitor mode (`iface`).

**Important symbols / configuration**
- `if_hwaddr(iff)`: resolves interface MAC via Scapy raw hwaddr API.
- `config_mon(iface, channel)`: shell-calls `ip`/`iw` to force monitor mode and channel.
- `AP.__init__(ssid, psk, mac=None, mode="stdio", iface="wlan0", channel=1)`: runtime mode and TX interface/channel setup.
- `AP.dot11_beacon(contents)`: builds `RadioTap / Dot11 / Dot11Beacon / contents` and transmits.
- `AP.run(contents)`: sends 100 beacons at 50ms interval.
- `AP.sendp(...)`: custom send path; in `stdio` writes length-prefixed raw frame bytes, in `iface` uses Scapy `sendp`.

**Dependencies**
- Scapy (`RadioTap`, `Dot11`, `Dot11Beacon`, `sendp`, arch hwaddr helpers).
- System tools: `ip`, `iw` via `os.system`.
- Threading/time primitives.

**Integration role**
Acts as the test-side frame injector for `test_frame_fuzzing.py`, providing the malformed payload broadcast path that exercises IWD scanning/parsing behavior.

**Risks / caveats**
- Duplicate imports (`sys` twice), broad `except:` around Scapy import fallback.
- `ssid`/`psk` constructor args are unused in frame construction.
- `sendp` in `stdio` path uses `struct.pack` but `struct` is not imported in this file.
- `os.system` has no error handling; monitor/channel setup failures are silent.
- No explicit thread lifecycle guard beyond join; no early stop mechanism.

**Study notes**
The core fuzzing surface is `contents` appended after `Dot11Beacon`; changing this payload is the main mutation point. Mode split (`stdio` vs `iface`) suggests reuse across different harnesses.

---

## `sources/base-system/iwd/autotests/testFrameFuzzing/hw.conf`

**Purpose**
Declares hwsim testbed setup for this autotest.

**Important symbols / configuration**
- `[SETUP]`
- `num_radios=2`: two virtual radios expected.
- `start_iwd=0`: harness likely controls iwd startup manually.
- `hwsim_medium=yes`: use simulated medium behavior.
- `[rad1] reserve=true`: reserve radio `rad1` for explicit test use.

**Dependencies**
- Consumed by surrounding iwd autotest/hwsim infrastructure (not shown here).

**Integration role**
Provides environment prerequisites so the test can create/use `wlan1` on `rad1` while validating scanning behavior on the DUT device.

**Risks / caveats**
- Hard dependency on named simulated PHY/radio conventions (`rad1`).
- If harness interpretation differs, interface creation in test may fail.

**Study notes**
This file is essential to reproduce test conditions; behavior assumptions in Python test align with these radio counts/names.

---

## `sources/base-system/iwd/autotests/testFrameFuzzing/test_frame_fuzzing.py`

**Purpose**
Regression test for a beacon/probe-frame parsing crash path in IWD by transmitting a known-crashing malformed frame during scan.

**Important symbols / configuration**
- `beacon = b'...'`: fixed malformed vendor-IE-heavy frame bytes (comment says this caused crash).
- `IWD(True)`: initializes iwd test controller object.
- `wd.list_devices()` + `assertEqual(len(devs), 1)`: expects single client device.
- `devs[0].autoconnect = True`: forces scanning/connection logic.
- `os.system("iw phy rad1 interface add wlan1 type managed")`: creates managed interface for fake AP usage.
- `AP(..., mode="iface", iface="wlan1", channel=4)` + `ap.start(beacon)`: injects crafted beacons.
- `wait_for_object_condition(... scanning == True/False)`: validates scan cycle completes (and implicitly no crash).

**Dependencies**
- Local `fake_ap.AP`.
- Test utility module `../util/iwd.py` (`IWD` API).
- External command `iw`.
- unittest framework.

**Integration role**
Top-level regression case linking environment (`hw.conf`), injector (`fake_ap.py`), and IWD control plane to assert daemon stability under malformed frame exposure.

**Risks / caveats**
- Duplicate `sys` import.
- No explicit assertion on daemon health besides scan state transitions.
- No cleanup of created interface (`wlan1`) in test body.
- Relies on exact device count and radio naming, making it environment-fragile.

**Study notes**
The pass criterion is behavioral continuity (scan true→false) after frame injection. For stronger coverage, future variants could assert daemon process/aliveness or log-level error handling explicitly.

