## `sources/base-system/networkmanager/src/tests/client/test-client.check-on-disk/test_004.expected` (chunk `143c14bccdb5-00004-of-00012`)

### Purpose
This chunk is a golden-output segment for `test-client.py:test_004()`, validating `nmcli` textual output across many command/format/locale combinations, especially for `device`, `wifi list`, `dev show`, `con show`, and `lldp list`.

### Important symbols / configuration in this chunk
- Command axes under test:
  - `--pretty` vs `--terse`
  - `--color yes` vs plain output
  - `-f ALL`, `-f COMMON`, and explicit field lists
  - `dev` vs `device` command forms
  - `lang: C` vs `lang: pl_PL.UTF-8`
- Stable fixture identifiers:
  - Device paths: `/org/freedesktop/NetworkManager/Devices/{1..5}`
  - AP paths: `/org/freedesktop/NetworkManager/AccessPoint/{1..4}`
  - Active connection path: `/org/freedesktop/NetworkManager/ActiveConnection/2`
  - Placeholder UUIDs: `UUID-con-vpn-1-REPLACED...`, `UUID-con-xx1-REPLACED...`
- Data domains exercised:
  - Wi-Fi AP table fields (SSID, BSSID, band, freq, security, WPA/RSN flags)
  - IPv4/IPv6 addresses, routes, DNS/domains, DHCP options
  - VPN section (`openvpn`, `vpn.data`, hidden secrets)
  - LLDP neighbor records for `eth0`

### Dependencies
- `nmcli` output formatting logic (headers, separators, table layout, terse key/value serialization).
- NetworkManager state fixture with virtual devices/APs/connections.
- Locale translation catalogs (notably Polish strings like `Infrastruktura`, `nie`, localized headers).
- ANSI color escape behavior when `--color yes` is present.

### Integration role
- Acts as expected snapshot for on-disk regression checks in client tests.
- Verifies that field filtering, locale handling, and command aliases remain behaviorally identical across repeated invocations.
- Confirms deterministic ordering/serialization for multi-device and multi-AP output blocks.

### Risks / fragility
- High brittleness to harmless presentation changes (translations, spacing, Unicode thin spaces in `Mb/s`, header wording).
- ANSI color codes embedded in expected text can break with style/color-policy changes.
- Repetition magnifies maintenance cost and diff noise.
- Ordering sensitivity (duplicate `wlan1` devices, AP ordering) can fail if enumeration order changes.
- Large fixture with many random-looking route metrics is hard to audit manually.

### Study notes
- Treat this chunk as a matrix test: `command × fields × locale × pretty/terse × color`.
- Key invariant: `C` vs `pl_PL` changes labels/translated values, but structural keys in terse mode stay stable.
- `connection show con-vpn-1` validates both profile properties and active `GENERAL.*`/`VPN.*` runtime fields.
- BSSID-filtered wifi list cases confirm row filtering plus consistent field projection.
- Chunk appears to end mid-block, so full-case conclusions should be cross-checked against neighboring chunks.
