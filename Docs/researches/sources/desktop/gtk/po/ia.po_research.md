# Research: sources/desktop/gtk/po/ia.po

Source group: `group-010663-6701cd66a353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/ia.po`

### Purpose
Interlingua (`ia`) gettext catalog for GTK/GDK/GSK user-visible strings: runtime errors, UI labels, accessibility roles/actions, print dialog text, tool CLI messages, keyboard key labels, and inspector/debug UI strings.

### Important symbols / configuration
- PO header metadata defines catalog identity and behavior:
  - `Project-Id-Version: Gtk-UI 3.6`
  - `POT-Creation-Date: 2025-03-30`
  - `PO-Revision-Date: 2025-05-16`
  - `Language: ia`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Contextual translations are heavily used via `msgctxt` (`keyboard label`, `accessibility`, `paper size`, `print operation status`, etc.), which prevents collisions for identical English `msgid`s.
- Mixed status entries:
  - Completed translations (`msgstr` filled)
  - Untranslated entries (`msgstr ""`)
  - `#, fuzzy` entries needing review
  - Obsolete history at bottom (`#~`) retained for reference.
- Format-sensitive entries include `%s`, `%d`, `%u`, `%p`, plural pairs (`msgid`/`msgid_plural` with `msgstr[0/1]`), and accelerator markers (`_`).

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and GTK i18n loading at runtime.
- Source references (`#:`) point to many GTK modules (`gdk/*`, `gtk/*`, `modules/printbackends/*`, `tools/*`), tying this catalog to extracted strings from those code paths.
- Translation workflow metadata indicates use of Gtranslator (`X-Generator: Gtranslator 48.0`).

### Integration role
- Consumed at build/install as locale message catalog for Interlingua.
- Provides localized strings across core toolkit UI and diagnostics; if missing, GTK typically falls back to original English `msgid`.
- Because this is toolkit-level, translation quality affects many downstream GTK apps.

### Risks
- High volume of empty/fuzzy entries means partial localization and inconsistent UX language.
- Placeholder/format mismatch risk in `%`-formatted messages can cause runtime warnings or broken output.
- Accelerator/keyboard-label translations can break shortcut hints if `_` markers or key naming conventions are mishandled.
- Context-heavy strings are easy to mistranslate semantically if `msgctxt` is ignored.
- Obsolete (`#~`) strings may confuse maintainers if not clearly separated from active coverage.

### Study notes
- Prioritize QA on:
  - `#, fuzzy` entries
  - empty `msgstr`
  - all `c-format` / pluralized entries.
- Validate with strict checks (`msgfmt --check --check-format`) and compare with neighboring mature locales for consistency in keyboard/accessibility terminology.
- Keep an eye on recently introduced terminology (graphics backends, inspector, OpenType/font features), where untranslated surface area appears largest.

