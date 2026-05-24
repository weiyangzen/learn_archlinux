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
