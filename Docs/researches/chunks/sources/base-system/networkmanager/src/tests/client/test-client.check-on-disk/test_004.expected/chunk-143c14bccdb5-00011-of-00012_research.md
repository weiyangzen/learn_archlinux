## `test_004.expected` (chunk `143c14bccdb5-00011-of-00012`)

### Purpose
This chunk is a golden-output fixture for `nmcli` client tests (`test-client.py:test_004`, steps ~794–872). It validates exact CLI output across:
- command variants (`dev show`, `device show`, `dev status`, `device wifi list`, `con s`, `connection show`, `dev lldp list`)
- output styles (`--pretty` vs `--terse`)
- field filters (`-f ALL`, `COMMON`, explicit field lists)
- locales (`C` and `pl_PL.UTF-8`)

### Important symbols / configuration under test
- `GENERAL.*`, `CAPABILITIES.*`, `INTERFACE-FLAGS.*`, `WIFI-PROPERTIES.*`, `AP[*].*`, `IP4.*`, `DHCP4.*`, `IP6.*`, `DHCP6.*`, `CONNECTIONS.*`
- VPN/connection profile keys: `connection.*`, `vpn.*`, `GENERAL.VPN`, `VPN.CFG[*]`
- LLDP neighbor keys: `NEIGHBOR[*].*`
- Device identity/path keys: `DBUS-PATH`, `CON-PATH`, `AVAILABLE-CONNECTION-PATHS`
- Sanitized placeholders: `UUID-...-REPLACED...`, `vpn.secrets:<hidden>`

### Dependencies
- `nmcli` formatting/parsing paths in NetworkManager client
- i18n catalogs (notably Polish translations like `Infrastruktura`, `połączono`, `nie`)
- ANSI color rendering in pretty mode (`--color yes`)
- Test fixture state providing deterministic devices/APs/routes/DHCP options (including duplicate `wlan1` devices with different DBus paths)

### Integration role
Acts as byte-level regression oracle for `check-on-disk` tests: it ensures output stability for formatting, localization, field filtering, device/AP ordering, and profile/introspection commands.

### Risks / brittleness
- High fragility to harmless formatting shifts (spacing, unit glyphs, color escapes, header text).
- Locale-specific typography differences (`Mb/s` with narrow spaces) can break comparisons.
- Ordering sensitivity (devices/APs, duplicated `wlan1` sections) may fail if backend enumeration changes.
- Secret/UUID redaction format changes can invalidate many lines.
- Chunk ends mid-line (`CONNECTIONS.AVAILABLE-CONNECTIONS[1]: UUID-con...`), so this is a partial view.

### Study notes
- `dev show` and `device show` are both exercised as compatibility aliases.
- Terse mode keeps key names stable but still reflects locale in some values/units.
- Test intentionally repeats equivalent commands in both locales to confirm deterministic output and translation coverage.
- `wifi list bssid ...` verifies filtering down to a single AP while preserving selected field subsets.
