# Research: sources/base-system/networkmanager/po/dz.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/po/dz.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/po/dz.po/chunk-95e1326cfe65-00001-of-00002_research.md` |
| 2 | 262144-421490 | `Docs/researches/chunks/sources/base-system/networkmanager/po/dz.po/chunk-95e1326cfe65-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-95e1326cfe65-00001-of-00002`

## `sources/base-system/networkmanager/po/dz.po` (chunk 1/2)

**Purpose**
- Dzongkha (`Language: dz`) gettext PO catalog for NetworkManager user-facing strings.
- Localizes policy prompts, connection type labels, validation errors, CLI/TUI text, and long setting documentation.

**Important symbols / configuration**
- PO header metadata is present: `Project-Id-Version`, `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2007-03-20`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
- Uses gettext markers and flags heavily: `msgid`, `msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`.
- `msgid` sources span many modules (`src/core/*`, `src/libnm-core-impl/*`, `src/nmcli/*`, `src/nmtui/*`, policy XML templates), showing this file aggregates nearly all NM UI/error text.
- Many entries have empty `msgstr` (untranslated), and many translated entries are marked `fuzzy`.

**Dependencies**
- Depends on gettext tooling (`xgettext/msgmerge/msgfmt`) and NetworkManager build i18n flow.
- Runtime consumers are NetworkManager daemon, `nmcli`, `nmtui`, libnm/libnmc components, and polkit-auth text (`org.freedesktop.NetworkManager.policy` strings).

**Integration role**
- Acts as locale resource layer between source code `msgid`s and Dzongkha output at runtime.
- Critical for operator-facing diagnostics (validation failures, auth prompts, plugin/load errors) and for policy authorization dialogs.

**Risks**
- Translation appears very stale (`PO-Revision-Date` far older than POT date), likely low coverage and semantic drift.
- Frequent `fuzzy` entries and repeated generic translations (many “connection” strings mapped similarly) can cause incorrect meaning in UI/errors.
- `c-format` messages must preserve placeholders (`%s`, `%u`, `%d`); mistranslation here can break formatting or clarity.
- This chunk is partial (1/2), so total completeness/quality cannot be finalized yet.

**Study notes**
- In next chunk, confirm file tail and overall translation completeness.
- Run format/consistency checks (`msgfmt --check`) and report fuzzy/untranslated counts for actionable localization debt.
- Prioritize high-impact domains first: auth prompts, policy denial messages, and connection validation errors.

### Chunk 2: `chunk-95e1326cfe65-00002-of-00002`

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
