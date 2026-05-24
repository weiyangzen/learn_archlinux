## `sources/gaming/wine/po/ca.po` (chunk `00001/00003`)

### Purpose
Catalan (`ca`) gettext catalog for Wine UI/resource strings. This chunk contains the catalog header plus a large body of `msgid`→`msgstr` mappings for dialogs, control panels, installers, error text, and subsystem messages.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: Wine`
  - `Language: ca`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 3.4.1`
- Core PO constructs present:
  - `msgid`, `msgstr`, `msgctxt`
  - source references (`#:`) to `.rc`, `.mc`, etc.
  - `#, fuzzy` flags and previous-source hints (`#| msgid ...`)
- String-format tokens that must stay intact:
  - printf-style: `%s`, `%d`
  - Wine/Windows format placeholders: `%1!u!`, `%2!d!`, `%1`
  - MSI placeholders: `[1]`, `[2]`
  - escaped newlines and markup (`\n`, HTML links)
  - accelerator markers (`&`) for hotkeys

### Dependencies
- Upstream Wine resource/message sources (e.g., `dlls/*/*.rc`, `dlls/*/*.mc`, `programs/*/*.rc`).
- gettext/PO toolchain for validation/compilation (`msgfmt`, merge/update tooling).
- Runtime consumers: Wine UI/resource loading for Catalan locale.

### Integration role
Acts as locale overlay for many Wine components (examples in this chunk: `appwiz`, `comdlg32`, `cryptui`, `kernelbase/winerror`, `msi`, `oleacc`, `joy.cpl`, `ieframe`, etc.). It is central to end-user language quality across installation flows, dialogs, accessibility labels, and error reporting.

### Risks observed in this chunk
- Multiple `fuzzy` entries and some empty `msgstr` values indicate incomplete/uncertain translations.
- High risk of breaking runtime formatting if placeholder tokens or `&` accelerators are altered.
- Terminology consistency issues likely (different domains: crypto, printing, MSI, RPC, accessibility).
- Very long technical error-message blocks (`winerror.mc`, `msi`) increase drift risk during upstream sync.

### Study notes
- Treat this as a **partial view**; remaining chunks may include more entries and closure.
- Prioritize QA on:
  - fuzzy/untranslated entries
  - placeholder integrity
  - accelerator-key conflicts in same dialog
  - context-sensitive entries (`msgctxt`) like “None”, “Home”, unit labels
- For research mapping, this chunk is mainly localization data, not executable logic; behavior impact is UX clarity, diagnostics readability, and installer/support usability.
