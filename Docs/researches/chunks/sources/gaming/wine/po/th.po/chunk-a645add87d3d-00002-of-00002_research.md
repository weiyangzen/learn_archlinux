## CHUNK Notes: `sources/gaming/wine/po/th.po` (bytes `262144-445134`)

### Purpose
This chunk is Thai (`th`) localization data for Wine, mapping English UI/resource strings (`msgid`) from many modules to Thai `msgstr`. It covers timezone labels, security/network dialogs, command help text, error messages, and large UI menus for tools like `notepad`, `taskmgr`, `regedit`, `winecfg`, `wordpad`, etc.

### Important symbols / configuration patterns
- PO structure: `msgid` / `msgstr`, with source refs like `#: dlls/...rc:line`.
- `#, fuzzy` marks uncertain/outdated translations needing review.
- `msgctxt` used to disambiguate identical strings (for example accelerator keys, constrained labels like `"maximum 31 characters"`).
- Many entries keep `msgstr ""` (untranslated).
- Format placeholders are frequent and critical: `%s`, `%d`, `%1!u!`, `%1!S!`, `%1!04x!`, etc.
- UI mnemonic/accelerator markers must be preserved: `&`, `\t`, key labels (`msgctxt "Yes key"` etc.).
- Multi-line help text blocks (notably `cmd`, `reg`, `xcopy`) are long and formatting-sensitive.

### Dependencies
- Consumed by Wine’s i18n/resource pipeline (gettext PO feeding strings referenced from `.rc` and `.mc` resources).
- Depends on stable source string IDs and module resource files (`dlls/*/*.rc`, `programs/*/*.rc`, `winineterror.mc`, etc.).
- Runtime behavior depends on correct placeholder/mnemonic fidelity rather than code logic in this file.

### Integration role
- Acts as a cross-module language layer: one PO file localizes UI and CLI output across core Wine DLLs and many bundled programs.
- Touches user-facing flows in security warnings, registry tooling, process/task management, networking, file operations, and editor apps.

### Risks observed in this chunk
- High fuzzy density with obvious wrong carry-overs (many unrelated strings translated as `ลบ\tDel`), indicating broad translation corruption.
- Large untranslated surface (`msgstr ""`) may cause English fallback and mixed-language UX.
- Placeholder mismatch risk is high in long diagnostic/help strings; any specifier break can cause runtime formatting errors.
- Mnemonic collisions/loss (`&`) and accelerator inconsistencies can break keyboard UX.
- Timezone labels with `maximum 31 characters` constraints may overflow if Thai translations are later added without length control.

### Study notes
- Prioritize non-negotiable correctness classes first:
  1. Placeholder-safe strings (`%...` formats).
  2. Security/error dialogs (`urlmon`, `wininet`, `reg`, `taskkill/tasklist`).
  3. Menu/accelerator-heavy UIs (`notepad`, `taskmgr`, `regedit`, `winecfg`, `wordpad`).
- Systematically triage `fuzzy` entries that currently map to obviously unrelated Thai text.
- Run PO validation (`msgfmt --check`) and add targeted checks for placeholder parity and mnemonic preservation after edits.
