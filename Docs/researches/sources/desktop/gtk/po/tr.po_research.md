# Research: sources/desktop/gtk/po/tr.po

Source group: `group-010705-d587bf295d1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/tr.po`

**Purpose**
- Turkish (`tr`) gettext catalog for GTK/GDK/GSK/GTK tools UI and runtime messages.
- Localizes end-user strings, diagnostics, accessibility labels, print dialog text, inspector UI, and CLI tool help/errors.

**Important symbols/configuration**
- PO header defines core i18n behavior:
  - `Language: tr`
  - `Plural-Forms: nplurals=1; plural=0;` (Turkish uses a single plural form in gettext mapping).
  - `POT-Creation-Date: 2026-03-20`, `PO-Revision-Date: 2026-03-21`.
- Uses `msgctxt` heavily to disambiguate identical English strings by domain (`keyboard label`, `accessibility`, `printer option`, `OpenType layout`, etc.).
- Many entries are `c-format` and include positional/typed placeholders (`%s`, `%d`, `%u`, `%p`, `%2$d`, etc.), including pluralized formats.
- Contains active translations plus obsolete historical entries (`#~ msgid`).

**Dependencies**
- Runtime dependency on GTK’s gettext infrastructure and compiled `.mo` output from this `.po`.
- Tightly coupled to source string IDs from many modules (`gdk/*`, `gtk/*`, `gsk/*`, `tools/*`, `print/*`).
- Depends on translator correctness for format specifiers, markup (`<a href=...>`), and accelerator markers (`_` prefixes).

**Integration role**
- Central Turkish locale resource consumed across:
  - Cross-platform backends (X11/Wayland/Win32/macOS/Android/Broadway).
  - Core widgets, file chooser, printing stack, media controls, accessibility, inspector, and developer tools.
- Affects both GUI text and command-line tool UX, so it impacts desktop users and developers.

**Risks**
- Placeholder/order mismatch risk in `c-format` strings can cause runtime warnings or broken output.
- Context-sensitive terms can regress if `msgctxt` is ignored during edits/merge.
- Keyboard/accelerator translations can conflict with platform conventions or shortcut discoverability.
- Some translations appear stylistically inconsistent or typo-prone in a very large catalog; review burden is high.
- Obsolete entries may mislead maintainers if not periodically pruned.

**Study notes**
- Validate with gettext QA (`msgfmt --check-format`) and UI smoke tests for dialog-heavy paths (file chooser, print, inspector).
- Prioritize review of high-risk groups: formatted errors, pluralized entries, markup-bearing strings, and accelerator labels.
- Keep terminology consistent across repeated domains (`Open`, `Save`, `Print`, `Accessibility`, `Color`, `Encoding`).
- Track upstream template drift; this file’s broad coverage means frequent merge/update churn.

