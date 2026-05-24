## `sources/gaming/wine/po/pl.po` (CHUNK `chunk-5aa7c85a60e8-00003-of-00003`)

### Purpose
Polish (`pl`) gettext catalog for Wine UI/CLI strings. This chunk covers translations for many built-in Wine programs (`taskmgr`, `timeout`, `uninstaller`, `winecfg`, `winedbg`, `winefile`, `winemine`, `winhlp32`, `wmic`, `wordpad`, `xcopy`, etc.).

### Important symbols/configuration
- `msgid` / `msgstr`: English source to Polish translation mapping.
- `#: programs/.../*.rc:<line>`: source linkage back to resource-script strings.
- `msgctxt`: disambiguates identical text in different contexts (e.g., accelerator keys, units).
- Format placeholders that must stay compatible:
  - printf-style: `%s`, `%d`
  - Wine/Windows style indexed formats: `%1`, `%1!d!`, `%2`, `%3!d!`
- UI control markers that must be preserved:
  - `&` for mnemonic/accelerator
  - `\t` for menu shortcut alignment
  - `\n` for multiline layout

### Dependencies
- GNU gettext/PO tooling (`msgfmt`, merge/update workflows).
- Wine resource scripts (`*.rc`) and program code that call localized strings.
- Runtime formatting/parsing expectations for placeholders and key mnemonics.

### Integration role
Acts as the localization layer consumed by Wine programs at runtime, providing Polish UI text, prompts, warnings, help output, and menu labels while keeping behavior tied to source `msgid`s from resource files.

### Risks
- Placeholder drift or type mismatch can break output or crash formatting paths.
- Mnemonic collisions (`&`) can create duplicate/invalid keyboard shortcuts.
- Semantic drift in operational messages may mislead users (notably copy/help/error prompts).
- Line-break or punctuation differences can affect dialog readability/layout.
- Terminology inconsistency across modules (`native/builtin`, drive/device terms) can confuse users.

### Study notes
- This chunk is broad and cross-module; treat it as localization infrastructure, not app logic.
- Priority checks:
  1. `msgfmt --check-format` on `pl.po`.
  2. Diff placeholder/token parity per entry (`%`, `&`, `\t`, `\n`).
  3. Spot-check high-risk flows: uninstall/remove, process termination/debug prompts, `xcopy` interactive questions, `wordpad` save/format warnings.
- `msgctxt` entries (accelerators/units) are especially sensitive; wrong context mapping can silently regress keyboard behavior.
