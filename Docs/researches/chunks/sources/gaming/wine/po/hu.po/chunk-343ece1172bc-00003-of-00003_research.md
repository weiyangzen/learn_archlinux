### CHUNK Notes — `sources/gaming/wine/po/hu.po` (chunk `00003/00003`)

**Purpose**
- Hungarian gettext catalog entries (`msgid` → `msgstr`) for many Wine program resource files (`*.rc`), covering UI labels, dialogs, warnings, CLI usage/help, and runtime errors.
- This chunk is the tail section of the file, including modules like `taskmgr`, `timeout`, `uninstaller`, `winecfg`, `winedbg`, `winefile`, `winemine`, `winhlp32`, `wmic`, `wordpad`, and `xcopy`.

**Important symbols / localization mechanics**
- `msgid` / `msgstr`: source English string and Hungarian translation.
- `#, fuzzy`: translation marked uncertain/outdated; needs review before trusted release.
- Empty `msgstr ""`: untranslated strings still falling back to English.
- `msgctxt`: disambiguation for same text in different contexts (e.g., accelerator keys, drive-letter context).
- Format placeholders and tokens that must be preserved exactly: `%s`, `%d`, `%1`, `%1!d!`, escaped `\n`, tab `\t`, and key hints like `Ctrl+...`.
- Access-key markers (`&`) and accelerator entries (e.g., `msgctxt "accelerator ..."`): critical for menu keyboard behavior.

**Dependencies**
- Depends on Wine resource definitions referenced in comments (`programs/*/*.rc` line mappings).
- Parsed/compiled through gettext/Wine i18n tooling; runtime consumers are individual Wine programs.
- Semantic coupling to Windows-style UX terms and command syntax (`XCOPY`, `TIMEOUT`, etc.).

**Integration role**
- Central localization layer bridging Wine program resources to Hungarian UI/CLI output.
- Affects both graphical dialogs and command-line help/error text; broad user-facing impact across many executables.

**Risks observed in this chunk**
- Multiple `fuzzy` entries and untranslated strings indicate partial localization quality.
- High risk of runtime/user-facing issues if placeholders or escapes diverge from `msgid` (format errors, broken text layout).
- Access-key collisions or misplaced `&` may cause keyboard-navigation regressions.
- Terminology/consistency drift across modules (same concept translated differently).
- Some visible spelling/style inconsistencies suggest legacy or unreviewed translations.

**Study notes / next checks**
- Prioritize review of all `fuzzy` + empty `msgstr` entries in this chunk.
- Validate placeholder parity (`%...` tokens) and newline/tab structure against each `msgid`.
- Run accelerator conflict checks per dialog/menu (especially dense files like `winecfg.rc`, `wordpad.rc`).
- Focus QA on long help blocks (`xcopy`, `uninstaller`) and safety-critical warnings (`taskmgr`, `wineboot`, `winedbg`).
