## CHUNK Notes — `sources/base-system/networkmanager/po/hr.po` (bytes 262144–524288)

### Purpose
This chunk is part of the Croatian (`hr`) gettext catalog for NetworkManager. It localizes:
- `libnmc` setting/property documentation (mostly from `src/libnmc-setting/settings-docs.h.in`)
- CLI/TUI runtime messages for `nmcli`, `nm-online`, `nmtui`, and related modules.

### Important symbols / configuration patterns
- Core gettext units: `msgid` (English source), `msgstr` (Croatian translation).
- Source mapping via `#:` comments (file + line), useful for tracing each string back to C headers/sources.
- Translation-state markers:
  - `#, fuzzy` entries indicate uncertain/outdated translations.
  - Empty `msgstr ""` entries indicate untranslated strings.
- Formatting-sensitive entries:
  - `c-format` strings with `%s`, `%d`, `%u`, `%zd`, etc.
  - plural forms via `msgid_plural` + `msgstr[0..]`.
- Many strings describe typed property values/enums (e.g., `NM_SETTING_*`, `NM_DHCP_*`, `NM_TERNARY_*`, `NM_IP_TUNNEL_*`), so terminology precision matters.

### Dependencies
- Depends on NetworkManager source message templates (from code and docs headers).
- Uses GNU gettext toolchain behavior (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- Operationally tied to modules referenced in comments (`nmcli`, `nm-online`, `libnmc-setting`, `nmtui`).

### Integration role
- User-facing localization layer for:
  - property help text shown via CLI/docs-like output,
  - command usage/help screens,
  - runtime status/error/warning messages.
- Critical for non-English usability of connection setup, troubleshooting, and advanced networking features.

### Risks observed in this chunk
- Multiple untranslated `msgstr ""` entries in newer/advanced properties (coverage gaps).
- Several `fuzzy` entries and visibly stale wording suggest drift from updated upstream `msgid`.
- High placeholder density (`%...`) raises risk of runtime formatting issues if altered incorrectly.
- Security/networking semantics (routing, DHCP, MAC spoofing, WireGuard, WPA/WEP, policy routing) can be misinterpreted if translation quality is weak.
- Some translated strings contain typos/awkward phrasing, potentially reducing operator clarity.

### Study notes
- Prioritize QA on `c-format` and pluralized entries first (highest breakage impact).
- Review all `fuzzy` and empty `msgstr` entries against current upstream semantics.
- Validate terminology consistency for networking concepts (gateway/default-route, DNS priority, DHCP identifiers, tunnel/macsec/wireguard terms).
- For maintenance, this chunk is a strong indicator that translation sync with newer NetworkManager settings is incomplete.
