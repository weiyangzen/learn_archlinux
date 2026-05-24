### `sources/base-system/networkmanager/po/hi.po` (CHUNK `chunk-c70f808b182e-00002-of-00003`)

- **Purpose**
  - Hindi gettext catalog for NetworkManager user-facing text.
  - This chunk mainly covers long property docs (`settings-docs.h.in`) plus `nm-online`, `nmcli`, and `nmtui` help/errors/prompts.

- **Important symbols / configuration surfaced in strings**
  - NM property/enum families appear heavily: `NM_DHCP_HOSTNAME_FLAG_*`, `NM_TERNARY_*`, `NM_SETTING_*` (wired/wireless/vlan/wireguard/etc), `NM_IP_TUNNEL_*`.
  - Large configuration surface documented in translatable text: DHCP IAID/DUID behavior, DNS priority/split DNS, route tables/policy routing, IPv6 addr-gen/privacy, tunnel/MACsec/VLAN/OVS/team/sriov/tc, WireGuard defaults, Wi‑Fi security (WEP/WPA/SAE/PMF/FILS), and hostname selection logic.
  - CLI interface contracts included as text: command usage syntax and argument semantics for `nmcli connection/device/general/radio/networking`.

- **Dependencies**
  - Directly tied to source templates referenced by comments (for example `src/libnmc-setting/settings-docs.h.in`, `src/nmcli/*.c`, `src/nmtui/*.c`).
  - Uses gettext PO mechanics (`msgid`, `msgstr`, `#, fuzzy`, plural forms, `%s/%d` format placeholders).

- **Integration role**
  - Acts as localization layer consumed at runtime by NetworkManager CLI/TUI components.
  - If `msgstr` is empty or fuzzy, UI/help likely falls back to English or stale translation, affecting Hindi UX consistency.

- **Risks observed in this chunk**
  - Many entries are untranslated (`msgstr ""`) despite high-importance help text.
  - Multiple `fuzzy` entries suggest potentially outdated/incorrect translations after source updates.
  - Mixed translation quality in operational/error strings could mislead users (especially command usage and recovery guidance).
  - Format-string safety risk if `%` placeholders drift between `msgid` and translated `msgstr`.

- **Study notes**
  - This chunk is a high-density “API surface mirror” of NetworkManager configuration semantics embedded in docs/help text.
  - Good audit targets: `fuzzy` entries, empty `msgstr`, and syntax-critical CLI usage blocks (must preserve keywords/options exactly).
  - Cross-check with neighboring chunks for header metadata (`Plural-Forms`, language/team info) and final translation completeness stats.
