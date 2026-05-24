## `sources/gaming/wine/po/ru.po` (CHUNK `chunk-ce5b38af9344-00003-of-00003`)

### Purpose
Russian gettext catalog entries for many Wine program resource files (`*.rc`) and CLI help/error text. This chunk is the tail of the catalog, covering tools like `oleview`, `progman`, `reg`, `regedit`, `start`, `taskkill`, `tasklist`, `taskmgr`, `timeout`, `uninstaller`, `winecfg`, `winefile`, `winemine`, `winhlp32`, `wmic`, `wordpad`, `xcopy`, etc.

### Important symbols and configuration surface
- Core PO constructs: `msgid`, `msgstr`, `msgctxt`, source refs (`#: programs/...rc:<line>`), and `#, fuzzy`.
- Placeholder-heavy strings that must stay format-compatible: `%1`, `%1!u!`, `%1!x!`, `%s`, `\n`, escaped sequences.
- Keyboard/accelerator context markers (e.g., `msgctxt "accelerator ..."` and `&` mnemonic markers).
- User-facing option matrices represented in translations:
  - Registry tooling (`REG ADD/COPY/DELETE/EXPORT/IMPORT/QUERY`, `/reg:32`, `/reg:64`)
  - `start` options (includes `/machine arch` in `msgid`)
  - Task/process tools (`taskkill`, `tasklist`, `taskmgr`)
  - `winecfg` tabs/features (themes, audio devices, speaker configs, DLL overrides, drive mapping).

### Dependencies
- Depends on Wine resource/script consumers that load localized strings from PO/MO catalogs.
- Tightly coupled to source `programs/*/*.rc` message keys and option syntax.
- Build/runtime i18n pipeline must preserve placeholders, escaping, and context disambiguation.

### Integration role
Acts as the Russian localization layer for core Wine utilities and shell-like tools. It is cross-cutting: one file contributes UI/CLI text across many binaries, so translation changes here affect broad end-user behavior and docs/help consistency.

### Risks observed in this chunk
- Multiple untranslated entries (`msgstr ""`) remain (e.g., some `reg` help blocks, newer `taskkill` lines, `timeout` lines).
- `#, fuzzy` markers indicate potentially stale or partially reviewed translations.
- High risk of runtime formatting issues if placeholders or escapes drift from `msgid`.
- Terminology/quality inconsistencies are visible (mixed phrasing, occasional typos), which can reduce usability.
- New option text appears in English source (`/machine arch`) while Russian text may lag, causing feature discoverability gaps.

### Study notes
- Prioritize fuzzy/empty entries for `reg`, `start`, `taskkill`, `tasklist`, `timeout`, `wmic`, and recent `winecfg` additions.
- Validate placeholder parity automatically (count/order/type checks between `msgid`/`msgstr`).
- Re-check accelerator collisions (`&` mnemonics) per dialog/menu after translation updates.
- Review Russian consistency for registry terms (`ключ/раздел/параметр/значение`) and process-management verbs across tools.
