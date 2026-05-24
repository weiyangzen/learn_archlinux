## Chunk `chunk-c605fe0923a1-00001-of-00002` — `sources/desktop/gnome-control-center/po/zh_CN.po` (partial)

### Purpose
This chunk is the Simplified Chinese (`zh_CN`) gettext catalog for GNOME Control Center. It localizes UI text across many settings panels (Apps, Display, Network, Privacy, Users, Power, Printers, etc.), including dialogs, status messages, option labels, tooltips, and search keywords.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gnome-control-center master`
  - `POT-Creation-Date: 2026-04-08`
  - `PO-Revision-Date: 2026-04-11`
  - `Language: zh_CN`
  - `Plural-Forms: nplurals=1; plural=0;` (Chinese single plural form)
- Core gettext constructs present:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]`
  - `msgctxt` for context-sensitive strings (e.g., security, notifications, keybinding)
  - `#, c-format` entries requiring placeholder fidelity (`%s`, `%d`, `%u`, `%1$s`)
- UI/markup-sensitive content:
  - Mnemonics via `_` in labels (`_Cancel`, `_Apply`)
  - XML/HTML-like markup (`<b>`, `<a href=...>`, `&amp;`)
  - Translator constraints in comments (e.g., desktop keyword semicolon rules)

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) for compile/validation.
- GNOME Control Center sources referenced by location comments (`#: ...`) across:
  - `.blp`, `.ui` (Blueprint/GTK UI)
  - `.c` (runtime messages)
  - `.desktop.in`, `.xml.in`, policy files (metadata, search terms, permissions)
- Depends on upstream string extraction from GNOME modules; this file is data-only but tightly coupled to source string IDs.

### Integration role
This catalog is a cross-cutting localization layer for GNOME Settings in `zh_CN`. It affects:
- End-user comprehensibility and accessibility
- Consistency of technical/security wording
- Discoverability via translated search keywords in panel desktop files
- Correct runtime rendering of formatted/mnemonic/markup-bearing strings

### Risks
- Placeholder/format mismatch risks in `c-format` entries (runtime formatting errors).
- Mnemonic collisions or broken accelerators from `_` placement.
- Markup corruption risk if tags/entities are altered.
- Search keyword regressions if semicolon format rules are violated.
- Terminology drift across panels (e.g., networking/security/storage/profile terms) reducing UX consistency.
- Semantic drift in long explanatory strings, especially policy/security text.

### Study notes
- High-value QA checks for this file:
  - `msgfmt -cv zh_CN.po` for structural/format validation.
  - Automated checks for placeholder parity and markup/tag balance.
  - Focus review on `msgctxt`-differentiated strings and translator-comment-constrained entries.
- For continuation (chunk 2), track consistency of:
  - security/privacy vocabulary,
  - accelerator strategy,
  - desktop search keyword formatting,
  - cross-panel term normalization.
