### `sources/base-system/networkmanager/po/da.po` (chunk `00002/00002`) — Research Notes

**Purpose**
- Danish gettext catalog for NetworkManager, focused here on:
  - `nm-settings` property descriptions (from `settings-docs.h.in` references).
  - `nmcli` CLI help/usage/error text (`connections.c`, `devices.c`, `general.c`, `nmcli.c`, etc.).
  - `nmtui` TUI labels/actions/messages.
- This chunk is primarily user-facing operational text, not executable logic.

**Important symbols / configuration surfaced in this chunk**
- Large set of setting constants and enums exposed to users via docs text, including:
  - VLAN/Wi-Fi/WireGuard/Wired flags (`NM_VLAN_FLAG_*`, `NM_SETTING_WIRED_WAKE_ON_LAN_*`, `NM_SETTING_WIRELESS_WAKE_ON_WLAN_*`).
  - Wi-Fi security controls (`PMF`, `FILS`, WEP/WPA/SAE/OWE key-management strings).
  - Ternary/default semantics (`NM_TERNARY_DEFAULT/TRUE/FALSE`) and behavior fallbacks.
- CLI command surface expanded in help text:
  - `nmcli connection` subcommands include `migrate`.
  - `nmcli device` includes `checkpoint`.
  - `nmcli general` includes `reload` and reload flags (`conf`, `dns-rc`, `dns-full`).
- Operational argument contracts are explicit in strings (required args, mutually exclusive flags, accepted values).

**Dependencies / integration role**
- Depends on GNU gettext PO workflow (`msgid` from source, `msgstr` translations).
- Integrated across multiple NetworkManager binaries/modules:
  - `nmcli` (automation + admin CLI),
  - `nmtui` (interactive text UI),
  - settings/property documentation shown through tooling.
- Source references map strings back to C modules, making PO updates tightly coupled to upstream command/feature changes.

**Risks observed in this chunk**
- Many entries are still `#, fuzzy` or empty `msgstr ""`:
  - Risk of English fallback or stale/incorrect Danish wording.
- Help text is long and argument-dense; mistranslation can cause command misuse.
- Newer features (`migrate`, `checkpoint`, `general reload`) appear partially untranslated/fuzzy, suggesting localization lag against feature additions.
- Some wording quality issues/typos in source-visible strings (e.g., “writting”) may propagate to users even if translated.

**Study notes / follow-up**
- Validate catalog quality with strict PO checks (`fuzzy`, missing, format placeholders).
- Prioritize review of:
  - command usage blocks (`nmcli connection/device/general`),
  - security-sensitive descriptions (Wi-Fi auth, key handling, WireGuard routing defaults),
  - newly added command families (`migrate`, `checkpoint`, `reload`).
- Cross-check chunk `00001/00002` for header metadata (plural forms, language/team info) and consistency with this chunk.
