### CHUNK Notes: `chunk-143c14bccdb5-00012-of-00012`
Source file: [test_004.expected](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected)

**Purpose**
- This chunk is the tail of `test_004` golden-output expectations for `nmcli`.
- It validates output correctness across many `nmcli` subcommands in both `C` and `pl_PL.UTF-8` locales.
- It covers read paths (`device/connection/lldp/wifi list/show`) and write paths (`connection add`, `connection up`) including one expected validation failure.

**Important Symbols / Configuration**
- Locale matrix: repeated command pairs in `lang: C` and `lang: pl_PL.UTF-8`.
- Output mode: mostly `--mode multiline --terse`; many checks also force `--color yes` (ANSI escapes expected in golden output).
- Field projection coverage: `-f ALL`, `-f COMMON`, targeted field lists, and mixed section selectors (`GENERAL,CAPABILITIES,...`).
- Placeholder/redaction patterns: `UUID-...-REPLACED...` keep deterministic snapshots.
- Key entities visible in this chunk:
  - Connections: `con-vpn-1`, `con-xx1`, new `con-xx2`, `con-1`.
  - Devices: `wlan0`, `eth0`, `eth1`, two separate `wlan1` devices.
  - D-Bus paths for devices, active connections, settings objects.
  - VPN block (`org.freedesktop.NetworkManager.openvpn`) and LLDP neighbor records.

**Dependencies**
- `nmcli` CLI behavior and formatting rules.
- NetworkManager runtime/device model (device inventory, AP scan data, LLDP cache, active-connection state).
- Test harness orchestration from `src/tests/client/test-client.py:test_004()` (command ordering/state setup implied by `location` entries).
- Locale catalogs impacting translated tokens (`Infra` vs `Infrastruktura`, `no` vs `nie`, units formatting).

**Integration Role**
- Serves as canonical expected output for on-disk check tests in the client suite.
- Confirms:
  - Localization-sensitive fields are translated where expected.
  - Non-localized keys remain stable (`GENERAL.*`, `IP4.*`, `VPN.*`, etc.).
  - Command aliases/equivalents behave consistently (`dev show` vs `device show`).
  - State transitions after write actions are reflected (`con-xx2` activation, status tables, connection list updates).
  - Input validation path: adding bridge port with IP config must fail (`returncode: 2`).

**Risks / Fragility**
- High brittleness to harmless formatting changes: ANSI colors, spacing, unit glyphs (`Mb/s` with narrow no-break space), locale wording.
- Ordering sensitivity: AP ordering, repeated `wlan1` entries, and duplicate active rows for `con-xx1` can change with backend logic.
- Snapshot churn risk if any default field set, section composition, or label text changes in `nmcli`.
- Write-path assertions depend on exact simulated topology and prior command side effects from earlier chunk sections.

**Study Notes**
- Good reference for `nmcli` field-selection semantics:
  - full object (`-f ALL`), reduced object (`-f COMMON`), and custom projections.
- Demonstrates that same data model is rendered differently by locale without changing key names.
- Shows port-type constraints during `connection add`:
  - bridge/port connection cannot carry IP settings (expected error case).
  - OVS/VRF related port-type/controller combinations accepted in this test setup.
- LLDP output assertions include capability bitmask + decoded labels, useful for checking parser/display regressions.
