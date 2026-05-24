# Research: sources/desktop/gtk/po/fur.po

Source group: `group-010654-2d183fe14552`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/fur.po`

- **Purpose**
  - Friulian (`fur`) gettext catalog for GTK: maps upstream English `msgid` strings to Friulian `msgstr`.
  - Covers user-facing text across GTK stack (`gdk`, `gtk`, `gsk`, print backends, inspector, tools), including errors, menus, accessibility labels, keyboard labels, and dialog text.

- **Important symbols / configuration**
  - PO header metadata:
    - `Project-Id-Version: gtk+ master`
    - `POT-Creation-Date: 2023-04-28`
    - `PO-Revision-Date: 2023-04-29`
    - `Language: fur`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Uses:
    - `msgctxt` for disambiguation (e.g., `"keyboard label"`, `"accessibility"`, `"OpenType layout"`).
    - `msgid_plural` / indexed `msgstr[0..]` for pluralization.
    - `c-format` entries with positional/typed placeholders (`%s`, `%d`, `%2$d`, `%p`, `%zu`), which must stay format-compatible.
    - `#, fuzzy` markers (translations needing review).
    - `#~` obsolete historical entries retained for translator context.

- **Dependencies**
  - Standard gettext toolchain (`msgfmt`, `msgmerge`, `xgettext` workflow).
  - Upstream GTK source references in comments (`#:` paths/line anchors) indicate origin strings and update linkage.
  - Runtime dependency on locale + gettext domain loading for GTK translations.

- **Integration role**
  - Feeds localization build pipeline to produce compiled message catalogs used by GTK applications when locale is Friulian.
  - Acts as a cross-module UI language layer: one catalog influences core toolkit behavior/messages across rendering, file chooser, print dialogs, accessibility, and dev tools.

- **Risks**
  - **Fuzzy entries** may ship uncertain wording or fall back to English if unresolved.
  - **Format-string mismatch risk** in `c-format` entries can cause runtime warnings/errors if placeholders diverge.
  - **Accelerator semantics risk** (`_` mnemonics) can conflict or break keyboard shortcuts if misplaced.
  - **Context-sensitive ambiguity**: incorrect `msgctxt` handling can produce wrong term selection.
  - Large file with many domains increases merge/update conflict probability during upstream string churn.

- **Study notes**
  - High-value validation pass:
    - `msgfmt --check --verbose fur.po`
    - review/clear `#, fuzzy` entries.
  - Audit placeholder integrity for all `c-format` strings (including reordered arguments).
  - Spot-check consistency for critical UX domains: accessibility terms, keyboard labels, print/file dialogs.
  - Consider tracking untranslated/obsolete drift against current GTK POT to measure freshness.

