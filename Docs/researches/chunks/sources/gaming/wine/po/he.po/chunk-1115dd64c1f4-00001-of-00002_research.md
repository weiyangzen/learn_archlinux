## `sources/gaming/wine/po/he.po` (Chunk 1 of 2, bytes 0–262144)

**Purpose**
- Hebrew (`Language: he`) gettext catalog for Wine UI/resources.
- Maps English source strings (`msgid`) to Hebrew translations (`msgstr`) used across Wine DLL/program resource dialogs, menus, errors, and wizards.

**Important Symbols / Configuration**
- PO header metadata: project identity, translator/team, encoding (`UTF-8`), generator (`Virtaal`).
- Translation units include:
  - Source references via `#:` to `.rc/.mc` files (e.g., `dlls/...`, `programs/...`).
  - Flags like `#, fuzzy` (needs review).
  - Context keys via `msgctxt` (disambiguates identical English strings by UI context).
- Many format/placeholder patterns must be preserved exactly: `%s`, `%d`, `%1!u!`, `%1!d!`, etc.
- Windows accelerator markers (`&`) appear throughout and are part of keyboard shortcut behavior.

**Dependencies**
- Consumed by Wine localization build/runtime tooling (gettext PO processing).
- Coupled to upstream resource/message sources referenced in comments (`.rc`, `.mc`); msgids must match those sources.
- Depends on Hebrew-capable rendering/input handling in target UI components.

**Integration Role**
- Acts as a cross-module localization layer for many subsystems (shell, comdlg32, cryptui, msi, winerror, etc.).
- Critical for user-facing consistency in dialogs, warnings, installer flows, accessibility labels, and control panel pages.

**Risks / Quality Concerns Seen in This Chunk**
- Numerous untranslated entries (`msgstr ""`) and many `fuzzy` entries indicate incomplete or potentially stale translations.
- High risk of runtime formatting bugs if placeholders/ordering differ from `msgid`.
- Accelerator collisions or broken shortcuts possible if `&` placement conflicts in Hebrew strings.
- Potential terminology inconsistency due to age and mixed completion state.
- This is only chunk 1/2, so completeness/consistency must be validated against chunk 2 before conclusions.

**Study Notes**
- Run `msgfmt --check` (or equivalent) to catch placeholder and syntax issues.
- Track counts of `fuzzy` and empty `msgstr` for completion metrics.
- Prioritize QA on high-impact domains in this chunk: `shell32`, `comdlg32`, `cryptui`, `msi`, and `kernelbase/winerror` strings.
- Verify mnemonic uniqueness and RTL display behavior in key dialogs.
