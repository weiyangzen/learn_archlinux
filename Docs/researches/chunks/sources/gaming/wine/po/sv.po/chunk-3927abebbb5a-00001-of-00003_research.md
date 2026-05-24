## CHUNK Notes — `sources/gaming/wine/po/sv.po` (bytes 0–262144)

- **Purpose**
  - Swedish (`sv`) gettext catalog for Wine UI/runtime text.
  - Maps English `msgid` strings from many Wine modules (`*.rc`, `*.mc`, `*.ver`) to Swedish `msgstr`.

- **Important symbols/configuration**
  - PO header fields define locale metadata: `Language: sv`, UTF-8 encoding, translator/team, revision date.
  - `#: ...` source references tie each translation to originating resource files (dialogs, control panels, error tables).
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - `msgctxt` is used to disambiguate same words in different contexts (for example hotkeys, units, object states).
  - Format tokens appear in multiple styles and must be preserved exactly:
    - C/printf-style: `%s`, `%d`
    - Windows format placeholders: `%1!u!`, `%2!lu!`
    - Escapes/newlines: `\n`
    - UI accelerators: `&` markers

- **Dependencies**
  - Depends on gettext-style tooling and Wine’s localization pipeline.
  - Consumes source strings from Wine components like `appwiz.cpl`, `comdlg32`, `cryptui`, `kernelbase/winerror.mc`, `msi`, etc.
  - Runtime behavior depends on matching these IDs exactly to compiled resources.

- **Integration role**
  - Provides Swedish UI for dialogs, wizard text, button labels, installer flows, and large system error-message coverage.
  - Centralizes localization across many subsystems (networking, printing, cryptography, MSI, multimedia, scripting errors).

- **Risks observed in this chunk**
  - Multiple untranslated entries (`msgstr ""`) and many `fuzzy` entries can produce English fallback or low-quality Swedish UX.
  - Placeholder/accelerator mismatch risk is high due to dense formatted strings; incorrect edits can break runtime formatting or keyboard shortcuts.
  - Mixed terminology quality (technical terms partly untranslated in places) may reduce consistency.
  - Chunk ends mid-entry (`"Copying Files..." -> "Kop`), so this slice is incomplete and cannot validate whole-file structural integrity.

- **Study notes**
  - When reviewing, prioritize:
    1. `fuzzy` + empty `msgstr` entries.
    2. Exact placeholder parity between `msgid` and `msgstr`.
    3. Accelerator collisions (`&`) within the same dialog scope.
    4. `msgctxt`-sensitive terms to avoid incorrect reuse.
  - For this file, high-value QA targets are long wizard/error strings and security/cryptography dialogs where precision matters most.
