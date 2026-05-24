## `sources/base-system/networkmanager/po/lt.po` (chunk `00002-of-00002`)

### Purpose
This chunk is the later portion of the Lithuanian (`lt`) gettext catalog for NetworkManager user-facing text. It localizes:
- setting/property descriptions (mostly from `src/libnmc-setting/settings-docs.h.in`)
- `nmcli` command help, prompts, status/error output
- `nmtui` labels, dialogs, and workflow text

### Important symbols/configuration in this chunk
- PO primitives: `msgid`, `msgstr`, `msgid_plural`, `msgctxt`, `#, fuzzy`, and obsolete `#~` entries.
- Many `msgstr ""` entries remain untranslated, especially long help/usage blocks.
- Large configuration-description block covers many NM settings families, including:
  - PPP/PPPoE, proxy PAC/script, serial
  - SR-IOV, TC qdisc/filter, team/team-port JSON
  - TUN/TAP, VLAN, VPN, VRF/VXLAN
  - WireGuard (`fwmark`, auto-default-route behavior, peer routes)
  - Wi-Fi/Wi-Fi security (PMF, FILS, WPS, key mgmt, hidden SSID, MAC randomization)
- `nmcli`/`nmtui` command surfaces represented:
  - `nmcli connection`, `device`, `general`, `networking`, `radio`, `agent`, `monitor`
  - interactive editor menus (`goto`, `set`, `add`, `remove`, `verify`, `save`, `activate`)
  - TUI pages (bond, bridge, Wi-Fi, IP tunnel, WireGuard, etc.)

### Dependencies and integration role
- Depends on gettext/i18n pipeline and source string extraction from NetworkManager C sources.
- Runtime integration is locale-driven: these strings are shown when `LANG=lt*` in `nmcli`/`nmtui`.
- Source references (`#:` lines) tie each translation to specific upstream code paths, helping maintenance during string churn.

### Risks
- `fuzzy` entries may be semantically stale after upstream text changes.
- Empty `msgstr` means fallback to English, creating mixed-language UX.
- Placeholder-heavy strings (`%s`, `%d`, `%u`, `%lld`, `%zd`) risk runtime formatting issues if mistranslated.
- CLI/help text has script-sensitivity notes in source comments; translation drift can affect parse expectations or operator workflows.
- Long technical setting descriptions are easy to mistranslate, especially defaults/deprecation semantics.

### Study notes
- Prioritize review of `fuzzy` and empty `msgstr` entries first.
- Validate placeholder parity (`msgid` vs `msgstr`) and plural rules.
- For complex setting docs, cross-check meaning with the referenced `settings-docs.h.in` lines before editing.
- Treat obsolete `#~` entries as historical context only; they are useful for migration/diff awareness but not active output.
