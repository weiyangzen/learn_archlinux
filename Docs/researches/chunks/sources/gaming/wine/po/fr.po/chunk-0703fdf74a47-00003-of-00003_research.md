## `sources/gaming/wine/po/fr.po` (chunk `00003-of-00003`)

### Purpose
This chunk is the French gettext catalog for Wine UI/CLI resources, mostly covering late-file program domains (`taskmgr`, `timeout`, `uninstaller`, `view`, `wineboot`, `winecfg`, `winedbg`, `winefile`, `winemine`, `winhlp32`, `wmic`, `wordpad`, `xcopy`).

### Important symbols and configuration
- `msgid`/`msgstr`: English source string to French translation mapping.
- `#:` references: link each message to source `.rc` resource locations (menu/dialog/control IDs).
- `#, fuzzy`: translation marked uncertain/outdated and needs review.
- Empty `msgstr ""`: untranslated strings still pending.
- `msgctxt`: disambiguation for same source text in different contexts (for example accelerator keys, units, drive-letter label).
- UI accelerator markers (`&`) and key hints (`\tCtrl+...`) are preserved in translated strings.
- Format placeholders appear in multiple styles and must stay exact:
  - C-style (`%d`, `%s`)
  - Wine/Windows-style positional (`%1!u!`, `%3d%%`)

### Dependencies
- Depends on Wine resource scripts (`programs/*/*.rc`) for source text extraction.
- Depends on gettext/PO tooling and Wine’s localization build pipeline.
- Semantically coupled to Windows-compatible UI conventions (accelerators, dialog text, warning tone).

### Integration role
- Supplies French localization for both GUI labels and CLI output/help text.
- Acts as a cross-program localization layer: one catalog contributes to many Wine tools, so changes here can affect multiple executables at once.

### Risks observed in this chunk
- Several untranslated entries in newer/less-covered commands (`timeout`, `wmic`, some `winecfg` additions).
- Multiple `fuzzy` flags indicate potentially stale mappings.
- Placeholder/accelerator integrity risk: any mismatch can break formatting or keyboard navigation.
- Terminology consistency drift across modules (e.g., process/task wording, “priority” labels) can reduce UX coherence.
- Source-link drift risk: if `.rc` strings change, old translations may remain semantically off until refreshed.

### Study notes
- Prioritize QA on `fuzzy` and empty `msgstr` entries first.
- Validate all `%` placeholders and escaped newlines line-by-line.
- Check accelerator uniqueness within each menu/dialog after translation.
- For CLI/help blocks (`xcopy`, `uninstaller`, `timeout`, `wmic`), verify option semantics and punctuation consistency against current English `msgid`s.
