# Research: sources/desktop/gtk/po/ie.po

Source group: `group-010665-bb31ea8e6140`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/ie.po`

### Purpose
Interlingue (`Language: ie`) gettext catalog for GTK/GDK/GSK/UI/tooling strings. It localizes runtime UI text, errors, accessibility labels, keyboard labels, print dialogs, inspector text, and tool CLI/help messages.

### Important symbols/configuration
- Header metadata drives catalog behavior:
  - `Language: ie`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
  - `POT-Creation-Date` / `PO-Revision-Date` for sync freshness.
- `msgctxt` is heavily used (`keyboard label`, `accessibility`, `paper size`, `printing option`, etc.) to disambiguate same `msgid`.
- `#, c-format` and plural entries (`msgid_plural` + `msgstr[0/1]`) require strict placeholder/index correctness.
- `#, fuzzy` marks uncertain/needs-review translations.
- Some translations are functional tokens, not normal prose (for example `calendar:week_start:1`, `default:mm`, `default:LTR`, time/date format strings), so exact expected value shapes matter.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and GTK i18n build pipeline.
- GTK/GDK source references in `#:` comments indicate extraction origin and where strings surface.
- Runtime depends on locale loading (`.po` -> compiled `.mo`) via gettext/libintl.

### Integration role
This file is the Interlingue localization layer consumed by GTK-based apps/framework components. If entries are missing/invalid, users see English fallbacks or degraded UX in dialogs, accessibility surfaces, and diagnostics across desktop and tooling paths.

### Risks
- High volume of `fuzzy` and empty `msgstr ""` entries: likely partial localization and fallback leakage.
- Placeholder-sensitive strings (`%s`, `%d`, `%p`, `%u`, positional formats) can break formatting if mistranslated.
- Context-sensitive terms may be semantically wrong if `msgctxt` nuance is ignored.
- Functional pseudo-config strings (calendar/default direction/units/format specifiers) can cause behavior issues if altered incorrectly.
- Metadata inconsistency signal: top comments mention `kk@latin`, while header says `Language: ie`; may indicate copied legacy header/comment noise requiring cleanup.

### Study notes
- First-pass QA targets:
  - all `fuzzy` entries
  - empty `msgstr`
  - all `c-format`/plural entries
  - accessibility and keyboard-label contexts (high UX impact)
  - pseudo-config tokens (`calendar:*`, `default:*`, strftime-like formats)
- Recommended validation workflow:
  - `msgfmt --check --check-format ie.po`
  - grep/report fuzzy+untranslated counts, then prioritize high-frequency UI/error paths.


