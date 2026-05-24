## `test_004.expected` (chunk `143c14bccdb5-00006-of-00012`) — Research Notes

### Purpose
This chunk is a golden-output fixture for `src/tests/client/test-client.py:test_004()` covering many `nmcli` client display paths. It validates that `nmcli` emits stable, expected tabular/pretty output for device, Wi-Fi, LLDP, and connection views across locales (`C` and `pl_PL.UTF-8`) and formatting modes.

### Important Symbols / Configuration Observed
- Command variants:
  - `dev show`, `dev status`, `dev lldp list`, `device wifi list`, `connection show`, `con s`.
  - Field filters: `-f ALL`, `COMMON`, `GENERAL,...`, and explicit field lists.
  - Output styles: `--mode tabular`, `--pretty`, `--color yes`.
- Locale dimension:
  - Same logical data validated in English and Polish translations (e.g., `connected` vs `połączono`, `Infra` vs `Infrastruktura`).
- Test fixtures / placeholders:
  - Redacted identifiers like `UUID-con-vpn-1-REPLACED-...`, `UUID-con-xx1-REPLACED-...`.
- Network entities repeatedly asserted:
  - Devices: `wlan0`, `eth0`, `eth1`, two `wlan1` entries (distinct DBus paths).
  - Access points: `AP[1..3]` on `wlan0`, `AP[1]` on `wlan1`.
  - VPN profile: `con-vpn-1` (`org.freedesktop.NetworkManager.openvpn`).
- Rich section groups validated:
  - `GENERAL`, `CAPABILITIES`, `WIFI-PROPERTIES`, `AP`, `IP4/IP6`, `DHCP4/DHCP6`, `CONNECTIONS`.

### Dependencies
- Runtime behavior of `nmcli` output formatter (columns, headings, separators, grouping).
- NetworkManager D-Bus object model paths (`/org/freedesktop/NetworkManager/...`).
- i18n catalogs for Polish translations and localized units/spacing.
- Test harness providing deterministic virtual device/AP/DHCP/route datasets.

### Integration Role
- Acts as an on-disk expected transcript consumed by `test-client.py:test_004`.
- Ensures CLI regressions are caught in:
  - field selection and ordering,
  - pretty vs non-pretty layout,
  - colorized output behavior,
  - locale translation coverage,
  - filtering behavior (e.g., `wifi list bssid ...`).

### Risks / Fragility
- Highly brittle to intentional UX/text changes (headers, wording, spacing, Unicode thin spaces in localized units).
- Sensitive to column width/alignment logic and row ordering of APs/devices.
- Color escape sequences and locale-specific typography can cause false diffs.
- Duplicate logical names (`wlan1` appearing twice) require stable ordering assumptions.
- Any change in default field semantics or translation strings can break large fixture ranges.

### Study Notes
- This chunk heavily exercises matrix-style coverage: `{locale} x {pretty/tabular} x {field set} x {command}`.
- VPN inspection is validated at both profile and active-connection layers (`con s con-vpn-1`).
- Wi-Fi listing is checked in full, common, and explicit-column forms, including BSSID-filtered subsets.
- LLDP neighbor output is part of the same snapshot contract, indicating test_004 targets broad client display consistency, not only Wi-Fi.
