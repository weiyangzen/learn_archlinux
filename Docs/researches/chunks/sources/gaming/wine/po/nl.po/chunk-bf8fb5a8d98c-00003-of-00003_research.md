## CHUNK Notes — `sources/gaming/wine/po/nl.po` (chunk `00003/00003`)

- **Purpose**
  - Dutch (`nl`) gettext catalog entries for multiple Wine program resource files (`winecfg`, `winedbg`, `winefile`, `wordpad`, `xcopy`, etc.).
  - Maps UI/CLI source strings (`msgid`) to Dutch translations (`msgstr`) for dialogs, menus, errors, and help text.

- **Important symbols/configuration**
  - Gettext structure: `#: <source ref>`, `msgid`, `msgstr`, optional `msgctxt`.
  - Translation state marker present: `#, fuzzy` (example: `7.1 Surround` still translated as `5.1 Surround`).
  - UI mnemonic markers use `&` (e.g., `&Add`, `&Help`), accelerators use `\t` and context labels like `msgctxt "accelerator Align Left"`.
  - Format placeholders and escape sequences appear and must be preserved exactly: `%s`, `%1`, `%1!d!`, `\n`, tabs, and quoted multi-line strings.
  - Some strings include inline HTML links (`<a href=...>`) in crash/error dialogs.

- **Dependencies**
  - Bound to Wine `.rc` resource definitions referenced in comments (e.g., `programs/winecfg/winecfg.rc`).
  - Consumed by Wine localization/gettext pipeline at runtime/build time.
  - Correct behavior depends on placeholder compatibility with corresponding C/resource code.

- **Integration role**
  - Provides Dutch UX consistency across core Wine tools (configuration, debugger UI, file manager, built-in apps, command-line utilities).
  - Affects both graphical controls and terminal output/help text, including interactive prompts (`xcopy`) and crash-report guidance (`winedbg`).

- **Risks observed in this chunk**
  - **Potential functional/UI risk:** fuzzy/outdated translation for `7.1 Surround`.
  - **Hotkey collision risk:** translated mnemonic `&` positions can conflict within the same menu/dialog.
  - **Runtime-format risk:** any mismatch in `%` placeholders or newline structure can break output or cause formatting bugs.
  - **Terminology consistency risk:** mixed choices (`windows` vs `ingebouwd`, capitalization variance, some partially untranslated terms like `Clear`) can reduce UX quality.

- **Study notes**
  - When updating, validate: placeholder parity, mnemonic uniqueness, and `msgctxt`-specific accelerator mappings.
  - Recheck long instructional/help blocks (`xcopy` usage text) for line-break fidelity and command syntax preservation.
  - Prioritize cleanup of `fuzzy` entries and cross-program terminology normalization in future localization passes.
