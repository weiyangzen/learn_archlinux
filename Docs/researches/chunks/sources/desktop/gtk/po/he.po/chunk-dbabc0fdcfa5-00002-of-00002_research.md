### CHUNK Notes: [sources/desktop/gtk/po/he.po](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/po/he.po)

- **Purpose**
  - This chunk is a Hebrew gettext catalog segment for GTK/GTK-related components, dominated by **obsolete entries** (`#~`) plus old translator comments and a few `fuzzy` marks.
  - Content covers historical UI text and diagnostics: file chooser, inspector/CSS tools, printing, input methods, keyboard labels, paper sizes, and many `gdk-pixbuf` image loader errors.

- **Important symbols / configuration patterns**
  - `msgid` / `msgstr`: source string to translation mapping.
  - `msgctxt`: disambiguation context (examples: `input method menu`, `paper size`, `switch`, `keyboard label`).
  - `msgid_plural` + indexed `msgstr[n]`: plural handling.
  - `#~`: obsolete/deactivated messages (typically not used in runtime catalogs).
  - `#, fuzzy`: translation quality flag (but here often attached to obsolete entries).
  - Placeholder-heavy strings (`%s`, `%d`, `%u`, `%ld`, `%p`, `%%`) require strict format preservation.

- **Dependencies**
  - GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) semantics.
  - Upstream GTK/GDK/gdk-pixbuf message IDs and contexts.
  - Runtime locale loading depends on compiled `.mo` outputs from non-obsolete entries.

- **Integration role**
  - Acts as locale data, not executable logic.
  - This specific chunk looks mainly archival/back-compat history; many strings are retained as old translations for removed/renamed upstream messages.
  - Provides terminology consistency if old msgids reappear during merges or backports.

- **Risks**
  - **Format-specifier mismatch risk** if obsolete entries are reactivated without validation.
  - Mixed-language/stale translations exist (some `msgstr` still English), indicating potential quality drift.
  - Obsolete/fuzzy density can hide genuinely missing active translations during review.
  - Domain-specific UI terms (e.g., GTK inspector/CSS/debug labels) may be outdated relative to modern GTK wording.

- **Study notes**
  - For correctness audits, separate active vs obsolete entries first (`msgattrib --no-obsolete` / `--only-obsolete` workflow).
  - Re-validate placeholders and plural rules with `msgfmt --check-format --check-header`.
  - If modernization is needed, prioritize active entries and treat this chunk as translation memory/history rather than current UX surface.
