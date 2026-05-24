## `sources/base-system/networkmanager/po/cs.po` (chunk `00002-of-00002`)

### Purpose
This chunk is a Czech gettext catalog segment for NetworkManager, covering:
- setting/property documentation text (mostly from `settings-docs.h.in`),
- CLI/TUI runtime strings (`nmcli`, `nmtui`, `nm-online`),
- errors, usage/help text, prompts, and status labels.

### Important symbols/configuration surfaced in strings
- Network setting constants and enums are heavily documented in translatable text, including:
  - `NM_TERNARY_*`, `NM_VLAN_FLAG_*`, `NM_SETTING_PROXY_METHOD_*`,
  - wireless/security flags (`PMF`, `FILS`, WPS, MAC randomization),
  - VPN/WireGuard fields (peer routes, `fwmark`, private key flags),
  - device/virtual interface settings (SR-IOV VF descriptors, TC qdiscs/filters, VXLAN, VLAN, TUN/TAP, OVS, team/bond/bridge).
- CLI contract-like help text exists for many commands:
  - `nmcli connection ...`, `nmcli device ...`, `nmcli general/networking/radio/...`.
- A notable translator comment warns that one success message is script-parsed and should not change casually.

### Dependencies
- Depends on GNU gettext PO workflow (`msgid`/`msgstr`, `#, fuzzy`, plural entries).
- Tied to many upstream source modules via `#:` references:
  - `src/libnmc-setting/...`, `src/nmcli/...`, `src/nmtui/...`, `src/nm-online/...`.

### Integration role
- Acts as the localization layer for user-facing text across NetworkManager CLI/TUI and setting docs.
- If a string is untranslated or fuzzy, runtime likely falls back to English, affecting Czech UX consistency.
- Because strings mirror command syntax/help, this file also indirectly affects operator guidance and automation readability.

### Risks observed in this chunk
- Many `msgstr ""` (untranslated) and many `#, fuzzy` entries suggest incomplete or stale localization.
- High churn risk: settings docs include many protocol-specific details and defaults; upstream changes can quickly desync translations.
- Long, complex security/networking descriptions increase mistranslation risk (especially default semantics and conditional behavior).
- Mixed obsolete (`#~`) entries indicate catalog drift and maintenance burden.

### Study notes
- This half appears to be the “dense technical” end of the catalog: advanced settings docs + full nmcli/nmtui command help.
- Prioritize review of:
  1. `fuzzy` entries for actionable error/help output,
  2. security-related strings (WEP/WPA/WPA3, PMF/FILS, WireGuard routing behavior),
  3. script-sensitive success/error messages used by tooling.
