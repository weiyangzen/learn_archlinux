## `sources/gaming/wine/po/sl.po` (CHUNK `00002/00003`)

### Purpose
This chunk is part of Wine’s Slovenian (`sl`) gettext catalog, mapping English UI/resource strings (`msgid`) to Slovenian (`msgstr`) for many DLL/program resource files (`*.rc`, `*.mc`).

### Important symbols / configuration
- `msgid` / `msgstr`: source string to translation mapping.
- `msgctxt`: disambiguates identical source text by context (for units, timezone label constraints, etc.).
- `#, fuzzy`: translation marked uncertain/outdated; should not be treated as fully validated.
- Empty `msgstr ""`: untranslated entries.
- Format placeholders that must be preserved exactly: `%1`, `%1!u!`, `%s`, `%d`, `\n`, `\t`, accelerator `&` markers.

### Dependencies
- Depends on Wine resource definitions referenced in comments (e.g., `dlls/shell32/shell32.rc`, `programs/cmd/cmd.rc`, `programs/regedit/regedit.rc`).
- Depends on gettext/msgfmt pipeline for compilation and runtime locale loading.
- Tied to Windows-style UI semantics (mnemonics, dialog labels, help text, command usage output).

### Integration role
- Provides localized UI text for broad subsystem surface:
  - Shell/UI (`shell32`, `user32`, `shdoclc`, `conhost`, `taskmgr`, `notepad`, `progman`)
  - Networking/security (`wininet`, `urlmon`, `wldap32`, `ipconfig`, `netstat`)
  - Scripting/tools (`cmd`, `reg`, `regedit`, `regsvr32`, `wscript`, `start`, `taskkill`)
  - Time zones (`tzres`) and multimedia/device text (`winmm`, `sane`, `winspool`)
- This chunk includes many command help blocks and error messages, so localization quality directly affects CLI usability/debuggability.

### Risks observed in this chunk
- High volume of `fuzzy` entries and untranslated strings (notably many `tzres` and newer utility/help strings).
- Potential accelerator conflicts (`&`) when multiple menu items share same mnemonic in a dialog.
- Placeholder safety risk: mistranslating/reordering `%` tokens or `!u!` format segments can break output.
- Terminology inconsistency risk across modules (same English concept translated differently).
- Long multiline help strings are prone to wrapping/escaping mistakes (`\n`, quoting).

### Study notes
- Prioritize QA around:
  1. `fuzzy` + empty `msgstr` entries,
  2. format-token integrity checks,
  3. menu mnemonic collisions,
  4. consistency for repeated technical terms (registry/process/network/timezone).
- `tzres` block is especially large and appears partially untranslated; likely a major completion target in later passes.

