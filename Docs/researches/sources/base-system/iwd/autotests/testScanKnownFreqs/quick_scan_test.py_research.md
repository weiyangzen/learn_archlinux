# Research: sources/base-system/iwd/autotests/testScanKnownFreqs/quick_scan_test.py

Source group: `group-003445-a90fc6268922`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/autotests/testScanKnownFreqs/.known_network.freq`
- **Purpose:** Defines per-known-network preferred scan frequencies used by iwd quick-scan logic.
- **Important symbols/configuration:**
  - Section IDs are UUID-like keys.
  - `name=/var/lib/iwd/ssid_open_1.open` with `list=5180` (5 GHz ch36).
  - `name=/var/lib/iwd/ssid_open_2.open` with `list=2412 2437` (2.4 GHz ch1/ch6).
- **Dependencies & integration role:** Consumed from iwd storage (`/var/lib/iwd`) after `copy_to_storage`; drives passive quick-scan channel selection in test.
- **Risks:** Path/name mismatch with actual known-network files breaks lookup; stale/incorrect frequency list can hide available APs.
- **Study notes:** Frequency list intentionally excludes `ssid_open_3` channel (2462), supporting negative assertion in test.

### FILE: `sources/base-system/iwd/autotests/testScanKnownFreqs/hw.conf`
- **Purpose:** Testbed orchestration for radios/AP setup.
- **Important symbols/configuration:**
  - `num_radios=4`, `start_iwd=0`, `reg_domain=US`.
  - HOSTAPD mappings: `rad0/1/2` to three AP configs.
- **Dependencies & integration role:** Used by autotest harness to spawn hostapd APs; iwd is started by test code (`IWD(True)`), not by harness bootstrap.
- **Risks:** Radio count or mapping mismatch can cause missing APs and false failures; US regulatory domain affects channel legality/behavior.
- **Study notes:** Separation of AP bring-up and iwd startup ensures test controls scan timing.

### FILE: `sources/base-system/iwd/autotests/testScanKnownFreqs/quick_scan_test.py`
- **Purpose:** Verifies autoconnect-triggered quick scan only discovers APs on known frequencies.
- **Important symbols/configuration:**
  - `dict` tracks discovery flags for `ssid_open_1/2/3`.
  - `validate_quick_scan()` enables `device.autoconnect`, waits for `obj.scanning` transition, then inspects `get_ordered_networks()`.
  - `setUpClass()` copies `.known_network.freq` and two `.open` files into storage.
  - Assertions: `ssid_open_1=True`, `ssid_open_2=True`, `ssid_open_3=False`.
- **Dependencies & integration role:** Depends on `../util/iwd` test helper API (`IWD`, device/object wait methods), hostapd AP configs from `hw.conf`, and storage files.
- **Risks:** Uses first listed device only (`devices[0]`); shared mutable class dict can leak state if test structure expands; scan timing sensitivity may create flakes.
- **Study notes:** Core behavior under test is channel-pruned passive scan based on known-network frequency cache.

### FILE: `sources/base-system/iwd/autotests/testScanKnownFreqs/ssid_open_1.conf`
- **Purpose:** Hostapd config for AP `ssid_open_1` on 5 GHz.
- **Important symbols/configuration:**
  - `hw_mode=a`, `channel=36` (5180 MHz), `country_code=US`.
  - 11d/11h/11n/11ac enabled; `beacon_int=50`.
- **Dependencies & integration role:** Referenced by `hw.conf` (`rad0`); aligns with `.known_network.freq` entry `5180`.
- **Risks:** Regulatory/channel constraints could vary outside US; capability flags may alter beacon/probe behavior versus simpler APs.
- **Study notes:** This is the positive 5 GHz discovery case for quick scan.

### FILE: `sources/base-system/iwd/autotests/testScanKnownFreqs/ssid_open_1.open`
- **Purpose:** Marker/profile file representing an open known network in iwd storage.
- **Important symbols/configuration:** Empty file content; significance is filename/path identity.
- **Dependencies & integration role:** Copied into `/var/lib/iwd`; referenced by exact path in `.known_network.freq`.
- **Risks:** Renaming/path drift breaks association with frequency list entry.
- **Study notes:** In this test, metadata linkage is externalized in `.known_network.freq`, not inside this file.

### FILE: `sources/base-system/iwd/autotests/testScanKnownFreqs/ssid_open_2.conf`
- **Purpose:** Hostapd config for AP `ssid_open_2` on 2.4 GHz.
- **Important symbols/configuration:**
  - `hw_mode=g`, `channel=6` (2437 MHz), `beacon_int=50`.
- **Dependencies & integration role:** Referenced by `hw.conf` (`rad1`); channel 6 matches one known frequency in `.known_network.freq` (`2412 2437`).
- **Risks:** If AP moved to channel not in known list, expected discovery would fail.
- **Study notes:** Second positive case; dual-frequency list suggests known-network history may include multiple channels.

### FILE: `sources/base-system/iwd/autotests/testScanKnownFreqs/ssid_open_2.open`
- **Purpose:** Marker/profile file for open known network `ssid_open_2`.
- **Important symbols/configuration:** Empty payload; filename/path is key identifier.
- **Dependencies & integration role:** Installed into iwd storage and linked by `.known_network.freq`.
- **Risks:** Missing file prevents known-network matching despite AP presence.
- **Study notes:** Works with `.known_network.freq` to seed targeted quick-scan channels.

### FILE: `sources/base-system/iwd/autotests/testScanKnownFreqs/ssid_open_3.conf`
- **Purpose:** Hostapd config for AP `ssid_open_3`, used as exclusion/negative control.
- **Important symbols/configuration:**
  - `hw_mode=g`, `channel=11` (2462 MHz), `beacon_int=50`.
- **Dependencies & integration role:** Referenced by `hw.conf` (`rad2`); intentionally absent from copied known-network/open profile set and known frequency list.
- **Risks:** If scan behavior changes to broader scanning, this AP may appear and fail test.
- **Study notes:** Validates that quick scan is selective, not full-spectrum discovery.

