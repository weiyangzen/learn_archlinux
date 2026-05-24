### `sources/base-system/networkmanager/po/dz.po` (chunk `95e1326cfe65-00002-of-00002`)

**Purpose**
- Dzongkha (`dz`) gettext catalog for NetworkManager user-facing text.
- This chunk is heavily focused on `nmcli`, `nmtui`, and settings/property documentation strings.

**Important symbols / configuration surface**
- Standard PO constructs appear throughout: `msgid`, `msgstr`, `#, fuzzy`, `msgctxt`, plural forms (`msgid_plural`, `msgstr[0]`, `msgstr[1]`), and obsolete entries (`#~`).
- Source references map strings to code/docs, especially:
  - `src/libnmc-setting/settings-docs.h.in` (network setting property descriptions)
  - `src/nmcli/*.c` (CLI help, errors, status/output)
  - `src/nmtui/*.c` (TUI labels, dialogs, workflow text)
- Large property-doc block includes many protocol/setting constants and modes (team, tun/tap, VLAN/VXLAN, WireGuard, Wi-Fi security, WPS/PMF/FILS, etc.), indicating this catalog localizes technical operator docs shown via tools.

**Dependencies**
- Depends on gettext/i18n extraction and runtime lookup used by NetworkManager components.
- Depends on stability of upstream `msgid` strings and plural/context semantics to keep translations matched.

**Integration role**
- Localizes operational UX for CLI/TUI and settings introspection.
- Affects both interactive flows (prompts, confirmations) and script-visible/error/help text from `nmcli`.
- Acts as a bridge between low-level network setting definitions and end-user/operator comprehension.

**Risks observed in this chunk**
- Many `msgstr ""` entries are untranslated, so Dzongkha users will see fallback English in key paths.
- Multiple `fuzzy` translations appear semantically off for networking terms (example pattern: unrelated VPN text reused), which can mislead users.
- Obsolete (`#~`) entries indicate churn; stale translations can hide regressions if not cleaned/updated.
- Command/help strings include translator notes about not changing command tokens; incorrect localization here can break user expectations and possibly scripted parsing habits.

**Study notes**
- Prioritize review of high-impact clusters:
  - `nmcli connection/device/general` usage and error paths
  - Wi-Fi security/auth strings and key validation prompts
  - WireGuard/team/VLAN/VXLAN property descriptions
  - nmtui action labels (`Add/Edit/Delete/Activate/Cancel/OK`)
- Validate fuzzy/empty entries against current upstream msgids before relying on this locale for operations documentation or support workflows.
