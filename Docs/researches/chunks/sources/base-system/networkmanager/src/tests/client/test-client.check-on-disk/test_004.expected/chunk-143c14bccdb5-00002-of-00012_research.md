## `src/tests/client/test-client.check-on-disk/test_004.expected` (chunk `143c14bccdb5-00002-of-00012`)

**Purpose**
- Golden-output fixture for `src/tests/client/test-client.py:test_004()`, validating `nmcli` text output across many command variants.
- This chunk focuses on VPN connection display, device status/show output, Wi‑Fi AP listing/filtering, LLDP listing, and locale behavior (`C` vs `pl_PL.UTF-8`).

**Important symbols / configuration covered**
- Connection/VPN keys: `connection.*`, `vpn.*`, `proxy.*`, `GENERAL.*`, `VPN.*`.
- Device/detail namespaces: `GENERAL.*`, `CAPABILITIES.*`, `INTERFACE-FLAGS.*`, `WIFI-PROPERTIES.*`, `WIRED-PROPERTIES.*`, `IP4.*`, `IP6.*`, `DHCP4.OPTION[*]`, `DHCP6.OPTION[*]`, `CONNECTIONS.*`.
- Wi‑Fi AP table fields: `NAME`, `SSID`, `SSID-HEX`, `BSSID`, `MODE`, `CHAN`, `FREQ`, `RATE`, `SIGNAL`, `BARS`, `SECURITY`, `WPA-FLAGS`, `RSN-FLAGS`, `DBUS-PATH`.
- Localization-sensitive tokens: `yes/no` vs `tak/nie`, `connected/disconnected/activated` vs `połączono/rozłączono/aktywowano`, `unknown` vs `nieznane`, `Infra` vs `Infrastruktura`.
- Formatting modes under test: plain, `--pretty`, `-f <fields>`, `-f all`, aliases (`dev s`, `device show`, `con s`), per-device filters (`wlan0`), and AP filter by `bssid`.

**Dependencies and assumptions visible in this chunk**
- Depends on deterministic mocked NetworkManager state: fixed DBus paths, placeholder UUIDs (`UUID-...-REPLACED...`), synthetic IP/DHCP/AP datasets.
- Depends on `nmcli` output renderer details: section separators, column widths, ordering, and ANSI color escape sequences when `--color yes`.
- Depends on locale catalogs for translated strings and units (including thin/non-breaking space in localized `Mb/s`, `MHz`).
- Depends on multi-device enumeration behavior including duplicate interface name entries (`wlan1` shown twice with distinct DBus paths).

**Integration role in test suite**
- Acts as an exact expected transcript for many `test_004()` invocations (roughly cases `/83`–`/144` in this chunk).
- Verifies consistency between:
  - profile view vs active connection view,
  - `device show` long/short/all-field forms,
  - `wifi list` common/all/custom field sets,
  - locale-specific wording while preserving structural correctness.
- Ensures regression detection for CLI UX contracts, not just semantic data.

**Risks / brittleness**
- High fragility to harmless UI changes: spacing, header titles, separator lines, field ordering, punctuation, translated wording.
- Locale updates can break snapshots without behavior regressions.
- ANSI color code changes and Unicode-space differences can cause false negatives.
- Repeated interface names (`wlan1`) may be misinterpreted by parsers or reviewers if not expecting multi-instance display.

**Study notes**
- Treat this file as a golden snapshot matrix: command variant × locale × field filter.
- When analyzing failures, first classify as data mismatch vs presentation mismatch (translation/formatting/color).
- Key invariants in this chunk: active VPN on `wlan0`, OpenVPN service type, stable DBus/UUID placeholders, consistent AP/security metadata across output forms.
