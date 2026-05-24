### `src/tests/client/test-client.check-on-disk/test_004.expected` (chunk `00001/00012`)

**Purpose**
- Golden-output fixture for `src/tests/client/test-client.py:test_004()`.
- Verifies `nmcli` CLI behavior end-to-end: profile creation/modification, activation, listing, filtering, localization, and field formatting.

**Important symbols/configuration observed**
- `$NMCLI` placeholder command prefix.
- Per-step metadata: `location`, `cmd`, `lang`, `returncode`, `stdout/stderr` sizes.
- Locale coverage: `C` and `pl_PL.UTF-8` for nearly every command.
- Deterministic placeholders: `UUID-...-REPLACED...` and stable D-Bus paths.
- Return-code semantics exercised:
  - `0` success (`con add`, `con up`, show/list commands).
  - `1` validation/runtime failure (e.g., gateway without addresses).
  - `2` parse/argument errors (ambiguous setting names like `ip`, `802`).
- Field-selection/order options under test:
  - `-f ALL`, `-f GENERAL`, `-f VPN`, `-f COMMON`, explicit field lists.
  - `connection show --order na:-active` and `--order active:-na`.
  - `device wifi list` with and without `bssid` filter.

**Dependencies and integration role**
- Depends on NetworkManager CLI output contract (`nmcli`) and D-Bus model (`/org/freedesktop/NetworkManager/...` paths).
- Depends on i18n catalogs (Polish translations for booleans/states/units).
- Depends on deterministic virtual test topology:
  - devices: `wlan0`, `eth0`, `eth1`, and two `wlan1` entries,
  - synthetic AP sets and DHCP/domain data.
- Serves as regression baseline in `check-on-disk` tests to catch CLI output drift.

**Behavioral coverage in this chunk**
- Wi-Fi profile `con-xx1` creation and property edits, including validation errors.
- VPN profile `con-vpn-1` (`openvpn`) creation with parsed `vpn.data`.
- Activation sequence: Wi-Fi then VPN; `GENERAL.STATE` evolves to activated; VPN state evolves from `0 - unknown` to `5 - VPN connected`.
- Device and AP introspection breadth:
  - `con s`, `dev s`, `dev show`, `-f all dev show`, `device wifi list`,
  - LLDP neighbor output for `eth0`,
  - multi-UUID `connection show` query.

**Risks / brittleness**
- High fragility to formatting changes (column spacing/order/units like `Mb/s` vs localized typography).
- Locale text changes can break expected snapshots even when behavior is correct.
- Fixture is sensitive to output-schema evolution (new/renamed fields, reordered sections).
- Duplicate interface names (`wlan1` twice) may expose parser assumptions in consumers.
- Very large snapshot size increases maintenance cost and review noise for minor CLI changes.

**Study notes**
- This is not implementation code; it is an interface contract snapshot.
- Most assertions are output-level, so failures should be triaged as:
  1. real behavior change,
  2. localization/catalog change,
  3. harmless presentation/format drift.
- The chunk ends mid-record (partial file view), so downstream steps may include additional assertions not visible here.
