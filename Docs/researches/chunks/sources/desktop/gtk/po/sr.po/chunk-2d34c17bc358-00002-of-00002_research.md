### `sources/desktop/gtk/po/sr.po` (chunk `2d34c17bc358-00002-of-00002`)

- **Purpose**
  - Serbian (`sr`, Cyrillic) gettext catalog content for GTK desktop strings.
  - This chunk is dominated by **obsolete entries** (`#~`), i.e. historical translations retained in the PO file but typically not emitted into active MO output.

- **Important symbols/configuration**
  - PO primitives: `msgctxt`, `msgid`, `msgstr`.
  - Obsolete markers: `#~` on whole entries; previous-source markers like `#~| msgid`.
  - Quality marker: `#, fuzzy` appears for at least one obsolete item.
  - UI accelerator conventions are present in translations via `_` (mnemonics), e.g. stock labels.
  - Format placeholders appear across messages (`%s`, `%d`, `%p`, `%%`) and must stay structurally aligned with source strings.
  - Context namespaces include `"Script"`, `"Stock label"`, `"Action name"`, `"Action description"`, `"Color name"`, etc., which disambiguate same English source text.

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, PO parsing rules).
  - GTK/GDK source message domains that originally emitted these strings.
  - Runtime locale loading path where compiled `.mo` files are consumed.

- **Integration role**
  - Serves as localization history/reference for Serbian UI/system strings (menus, dialogs, accessibility labels, debug/GL/GDK text, file chooser, print workflow, inspector labels).
  - Even if obsolete entries are inactive, they help translators recover prior terminology and consistency during future msgmerge cycles.

- **Risks**
  - Obsolete-heavy section can hide stale terminology and outdated platform references (`GTK+`, legacy APIs).
  - Placeholder/accelerator drift risk if entries are reactivated or copied without validation.
  - Some visible typo/inconsistency risk in old translations (historical strings may not meet current style quality).
  - Context-sensitive terms (e.g., navigation/media `_Forward`) can diverge semantically if reused outside context.

- **Study notes**
  - Treat this chunk as **translation history**, not current effective UI text.
  - If auditing localization quality, prioritize non-`#~` active entries first, then mine obsolete ones for terminology reuse.
  - When reviving strings, verify:
    - placeholder parity,
    - mnemonic collisions,
    - context correctness (`msgctxt`),
    - modern GTK wording conventions.
