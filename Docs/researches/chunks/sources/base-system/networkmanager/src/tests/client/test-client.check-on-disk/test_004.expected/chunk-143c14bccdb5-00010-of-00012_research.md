## `test_004.expected` (chunk `143c14bccdb5-00010-of-00012`)

### Purpose
- This chunk is an **expected-output fixture** for `src/tests/client/test-client.py:test_004()` (steps ~744–793 shown inline).
- It validates `nmcli` multiline/pretty output across:
  - Device inspection (`dev show`, `device show`, `dev status`)
  - Wi-Fi scan listing (`device wifi list`, filtered and unfiltered)
  - LLDP neighbors (`dev lldp list ifname eth0`)
  - Connection profile inspection (`connection show`, `con s con-vpn-1`)
- It explicitly tests both `lang: C` and `lang: pl_PL.UTF-8` outputs.

### Important symbols and configuration under test
- Field groups repeatedly asserted: `GENERAL.*`, `CAPABILITIES.*`, `INTERFACE-FLAGS.*`, `WIFI-PROPERTIES.*`, `AP[*].*`, `IP4.*`, `DHCP4.*`, `IP6.*`, `DHCP6.*`, `CONNECTIONS.*`.
- Device inventory includes:
  - `wlan0` connected to `con-vpn-1`
  - `eth0`, `eth1` disconnected
  - Two separate `wlan1` entries distinguished by different `GENERAL.DBUS-PATH` and `GENERAL.HWADDR`.
- CLI option coverage includes:
  - `-f ALL`, `-f COMMON`, explicit field lists, and mixed section lists
  - `device wifi list bssid <BSSID>` filtering
  - `--color yes` ANSI-colored output expectations
- Localization-sensitive values checked:
  - Header text (`Device details` vs `Informacje o urządzeniu`)
  - State/value strings (`connected`/`połączono`, `yes/no` vs `tak/nie`)
  - Unit formatting (`54 Mbit/s` vs `54 Mb/s`).

### Dependencies and assumptions visible in chunk
- Depends on NetworkManager test harness producing deterministic virtual devices and synthetic IP/DHCP/AP/LLDP data.
- Depends on locale catalogs for Polish translations.
- Depends on stable ordering of:
  - Devices
  - AP lists
  - DHCP options, routes, and domains
  - Connection sections and DBus paths.

### Integration role
- Serves as a golden file for regression detection in nmcli client formatting/parsing behavior.
- Verifies consistency between command aliases (`dev show` vs `device show`) and output section selection logic.
- Verifies how profile vs active-connection blocks are emitted for `con s con-vpn-1` under different `-f` selections.

### Risks / brittleness
- High fragility to superficial formatting changes:
  - Translation wording updates
  - Whitespace and Unicode thin-space differences
  - ANSI color escape sequence changes
  - Section separators/order tweaks
- Duplicate interface name (`wlan1` twice) could cause ambiguity if future code assumes unique device names.
- Expected output is large and repetitive, making manual review difficult and regressions noisy.

### Study notes
- `con s con-vpn-1` (without field restriction) includes both profile and active connection details; `-f ALL` here appears to limit to profile properties only.
- Wi-Fi `IN-USE` is blank in these fixtures even for strong-signal APs; test focuses on listing fidelity, not association state.
- Chunk is a partial slice (starts/ends mid-file), so broader fixture setup and teardown behavior must be read from adjacent chunks.
