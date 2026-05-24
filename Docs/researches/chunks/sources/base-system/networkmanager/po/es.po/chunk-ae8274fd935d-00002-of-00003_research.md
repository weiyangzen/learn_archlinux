## `sources/base-system/networkmanager/po/es.po` (chunk `00002/00003`)

- **Purpose**
  - Spanish (`es`) gettext catalog for NetworkManager user-facing text.
  - This chunk is dominated by translations of `settings-docs.h.in` property descriptions plus CLI/help/runtime strings from `nm-online`, `nmcli`, `nmtui`, and `libnmt-newt`.

- **Important symbols/configuration surfaced in this chunk**
  - Large coverage of NetworkManager setting keys and enums in docs text: bridge/STP/VLAN, DHCP (`dhcp-*`, IAID/DUID), IPv4/IPv6 (`method`, `route-table`, `addr-gen-mode`, privacy), tunnel/MACsec/SR-IOV/TC/WireGuard, Wi-Fi/WPA/WPS/PMF/FILS, VPN, OVS, team/bond/bridge behaviors.
  - Many constant names and flags appear verbatim in descriptions (for example `NM_SETTING_*`, `NM_IP_TUNNEL_FLAG_*`, `NM_TERNARY_*`), which are API-facing identifiers and should remain exact.
  - CLI command UX strings are present for `nmcli connection ...` and `nmcli device ...` usage/help, including interactive editor verbs (`goto`, `set`, `remove`, `verify`, `save`, `activate`).

- **Dependencies and integration role**
  - Depends on GNU gettext PO workflow (`msgid`/`msgstr`, `#, fuzzy`, empty `msgstr`).
  - References show integration with:
    - `src/libnmc-setting/settings-docs.h.in` (property docs exposed by tools/UI),
    - `src/nmcli/*.c` (CLI output/help/errors),
    - `src/nm-online/nm-online.c`,
    - `src/libnmt-newt/*` and `src/nmtui/*` (TUI dialogs).
  - Acts as a localization layer only; behavior is implemented in referenced C sources.

- **Risks observed in this chunk**
  - Multiple untranslated entries (`msgstr ""`) for newer properties/features, causing fallback to English in Spanish locale.
  - Numerous `#, fuzzy` entries: likely stale/out-of-sync translations after upstream `msgid` changes (risk of semantic drift).
  - At least one translation typo in source text appears (`"writting"` in an error string), which may propagate user-facing quality issues.
  - Some long security/networking semantics (routing, DNS priority/split DNS, WireGuard auto-route logic) are complex; partial or outdated translation can mislead operators.
  - CLI text is localized; users/scripts parsing non-`C` locale output may break if they assume English tokens.

- **Study notes**
  - Prioritize review of fuzzy/empty strings for high-impact areas: DHCP identity fields, DNS priority/search behavior, IPv6 addr-gen/privacy, WireGuard auto-default-route, Wi-Fi security modes.
  - Cross-check translated descriptions against current `msgid` for versioned behavior notes (`Since ...`, `Deprecated: 1`, defaults/fallback chains).
  - Keep enum/flag/token literals untouched while improving explanatory prose accuracy.
