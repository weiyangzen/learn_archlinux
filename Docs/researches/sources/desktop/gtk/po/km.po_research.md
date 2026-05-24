# Research: sources/desktop/gtk/po/km.po

Source group: `group-010670-23991cf0d28d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/km.po`

**Purpose**
- Khmer (`km`) gettext catalog for GTK (gtk+3.0-era), mapping English UI/runtime strings (`msgid`) to Khmer (`msgstr`).
- Covers broad GTK surface: core widgets, dialogs, file chooser, printing backends (CUPS/LPR/file), accessibility labels, keyboard labels, CLI help/errors.

**Important symbols/configuration**
- PO header metadata defines locale behavior and lifecycle:
  - `Language: km`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;` (Khmer singular-only plural rule in this catalog)
  - Historical source dates around 2012 (`POT-Creation-Date`, `PO-Revision-Date`).
- Context-sensitive entries use `msgctxt` (for disambiguation), e.g. `"keyboard label"`, `"Stock label"`, `"switch"`, `"paper size"`.
- Format-sensitive strings include C-style placeholders and must stay structurally intact: `%s`, `%d`, `%H:%M`, `%Y`, `%d %%`.
- GTK special “configuration-through-translation” keys appear and must stay exact-form:
  - `calendar:MY`, `calendar:week_start:0`
  - `default:mm`, `default:LTR`
  - digit format selectors like `%d` vs `%Id`.

**Dependencies**
- Consumed by gettext/libintl at runtime from GTK/GDK code paths referenced in comments (`#: ../gtk/...`, `../gdk/...`, `../modules/...`).
- Depends on locale availability and correct message domain loading by GTK packaging/runtime.
- Build/QA typically depends on gettext tooling (`msgfmt`, `msgmerge`) for validation and synchronization.

**Integration role**
- Provides Khmer localization across desktop UX and system dialogs, including high-visibility flows (open/save, print, authentication, errors).
- Bridges many modules in one catalog, so translation consistency directly affects perceived GTK quality in Khmer locale sessions.

**Risks**
- Catalog is old (2012 metadata): likely drift versus newer GTK strings; missing/obsolete entries can surface as English fallback.
- Some technical labels remain untranslated/transliterated inconsistently (for key names and paper sizes), which may be intentional but can reduce UX clarity.
- Placeholder or control-token mistakes would cause runtime formatting issues or broken semantics (especially calendar/unit/direction tokens).
- Legacy/deprecated GTK strings are still present; maintenance burden increases during migration to newer GTK stacks.

**Study notes**
- Validate with `msgfmt --check --statistics` to catch placeholder/token issues early.
- Review consistency of keyboard/media/stock labels and printing terminology (very dense sections).
- Prioritize auditing special token entries (`calendar:*`, `default:*`, `%` formats) separately from normal prose translations.
- Compare against latest Khmer GTK catalogs before reuse in modern distro pipelines.

