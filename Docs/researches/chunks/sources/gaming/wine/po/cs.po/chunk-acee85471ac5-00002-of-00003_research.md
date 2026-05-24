## CHUNK Notes: `sources/gaming/wine/po/cs.po` (bytes 262144–524288)

### Purpose
- This chunk is part of Wine’s Czech (`cs`) gettext catalog, mapping English UI/runtime strings (`msgid`) to Czech (`msgstr`) across many Wine DLLs and programs.
- It localizes menus, dialogs, warnings, CLI help, errors, and system labels (notably `shell32`, `tzres`, `cmd`, `reg`, `regedit`, `taskmgr`, `winecfg`, `notepad`, `winmm`, etc.).

### Important Symbols and Configuration
- `msgid` / `msgstr`: source vs translated text.
- `msgctxt`: disambiguation and constraints (e.g., `maximum 31 characters`, accelerator contexts).
- `#, fuzzy`: translation marked uncertain/stale; needs review before trusted.
- Empty `msgstr ""`: untranslated entries.
- Format/escape tokens that must stay structurally aligned:
  - Positional/typed placeholders: `%1`, `%1!u!`, `%2!04x!`, `%s`, `%d`
  - Escapes: `\n`, `\t`
  - Mnemonics/accelerators: `&X`
- Large multiline help blocks for `cmd`, `reg`, `start`, etc. are embedded as single translated resources.

### Dependencies
- Consumed by Wine localization/resource pipeline (gettext + Wine resource loading).
- Coupled to originating `.rc` / `.mc` resources by module and line markers (`#: dlls/...`, `programs/...`).
- Runtime behavior depends on exact placeholder and mnemonic compatibility with caller code.

### Integration Role
- Central i18n layer for Czech UX across GUI and console tooling.
- This segment heavily covers:
  - Shell/file operations and confirmations.
  - Time zone display names/descriptions (`tzres`) with many new/updated entries.
  - Command-line help/diagnostics for built-in tools (`cmd`, `reg`, `regedit`, `taskkill`, `tasklist`, etc.).
  - Admin/config tooling (`winecfg`, `taskmgr`, `regedit`) and error flows.

### Risks Observed in This Chunk
- Many `fuzzy` and empty translations, especially in `tzres` and newer CLI texts, likely causing mixed Czech/English UI.
- Placeholder integrity risk: long formatted strings increase chance of `%` token mismatch.
- Accelerator collisions/missing mnemonics are possible when `&` placement changes.
- Context-length risk: `tzres` entries with `maximum 31 characters` may overflow if translated too long.
- Likely semantic defect visible here: Czech translations for
  - `Enter new date:` → “Zadejte nový čas:”
  - `Enter new time:` → “Zadejte nové datum:”
  appear swapped.

### Study Notes
- Prioritize QA pass on `fuzzy` + empty `msgstr` entries first.
- Run automated checks for placeholder parity and escape parity.
- Validate menu mnemonic uniqueness per dialog/menu.
- Manually test high-impact flows: `cmd` built-ins help, `reg/regedit` errors, `taskmgr`, and timezone UI rendering.
