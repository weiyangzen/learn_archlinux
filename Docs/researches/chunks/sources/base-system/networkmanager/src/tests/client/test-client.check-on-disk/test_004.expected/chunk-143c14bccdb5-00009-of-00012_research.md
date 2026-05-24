## CHUNK: `test_004.expected` (partial, bytes 2097152–2359296)

### Purpose
This chunk is a golden-output fixture for `src/tests/client/test-client.py:test_004()` covering many `nmcli` read/display commands. It validates formatting, field selection, localization, and active-state rendering for connection/device/wifi/LLDP views.

### Important symbols and configuration observed
- Command patterns:
  - `con s` / `connection show` (with `-f ALL`, `-f VPN`, `-f GENERAL`, and explicit field lists)
  - `dev s` / `dev status` / `dev show` / `device wifi list` / `dev lldp list`
  - `--mode multiline`, `--pretty`, `--color yes`
  - Locale split: `lang: C` and `lang: pl_PL.UTF-8`
- Stable test entities:
  - VPN profile: `con-vpn-1`, UUID placeholder `UUID-con-vpn-1-REPLACED-...`
  - VPN plugin key: `vpn.service-type = org.freedesktop.NetworkManager.openvpn`
  - Active device: `wlan0` connected to VPN; others disconnected (`eth0`, `eth1`, two `wlan1` entries)
- Localization-sensitive strings:
  - `yes/no` vs `tak/nie`
  - `connected/disconnected` vs `połączono/rozłączono`
  - Pretty headers/titles fully localized in Polish
- Output includes ANSI color escapes and unit formatting differences (`54 Mbit/s` vs `54 Mb/s`, `MHz` spacing differences).

### Dependencies
- `nmcli` client behavior and field taxonomy.
- NetworkManager test harness with seeded virtual devices, APs, routes, DHCP options, and LLDP neighbors.
- Locale catalogs (`pl_PL.UTF-8`) and Unicode typography behavior.
- OpenVPN plugin metadata exposure through NM.

### Integration role in the test suite
- Acts as authoritative expected stdout for many subcases (`location .../681` through at least `.../743` in this chunk).
- Verifies:
  - Field filtering correctness (`ALL`, `COMMON`, explicit field lists)
  - Per-command section layout (plain multiline vs pretty mode)
  - Device/AP ordering and repeated blocks
  - Connection/DBus path mapping consistency
  - Locale-specific translations without changing semantic values.

### Risks / brittleness
- Highly fragile to benign upstream changes:
  - Translation updates
  - Formatting tweaks (headers, spacing, unicode thin spaces)
  - ANSI colorization behavior
  - Device/AP ordering
- Contains many synthetic IP/MAC/route values; any generator/seed change will churn fixture.
- Partial chunk ends mid-record (`GENERAL.NM-TYPE: NMDeviceW`), so full-tail context is not visible here.

### Study notes
- Treat this as snapshot-based contract testing for CLI UX, not just data correctness.
- When investigating failures, first classify as:
  1. semantic regression (wrong value/field), or  
  2. presentation drift (locale/spacing/color/order).
- C and Polish outputs are intentionally paired; updates should keep both synchronized for each command variant.
