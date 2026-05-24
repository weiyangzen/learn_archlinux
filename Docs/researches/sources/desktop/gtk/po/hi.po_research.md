# Research: sources/desktop/gtk/po/hi.po

Source group: `group-010659-d970b35f2114`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/hi.po`

**Purpose**
- Hindi (`hi`) GNU gettext catalog for GTK, covering user-facing strings across GDK/GTK/GSK, print backends, inspector, and CLI tools.
- Maps `msgid` (source English) to `msgstr` (Hindi) for runtime localization.

**Important symbols / configuration**
- PO header metadata defines localization behavior:
  - `Project-Id-Version: gtk main`
  - `Language: hi`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - revision and translator fields for maintenance history.
- Uses `msgctxt` for disambiguation (e.g., `"keyboard label"`, `"accessibility"`, `"print operation status"`).
- Uses plural entries via `msgid_plural` + `msgstr[0/1]`.
- Preserves GTK/UI conventions:
  - printf placeholders (`%s`, `%d`, `%u`, `%p`, `%lx`)
  - mnemonic markers (`_Open`, `_Cancel`)
  - markup/format strings (`<a href=...>`, `%H:%M`, `%d:%02d`).

**Dependencies**
- Depends on GNU gettext toolchain (`.po` -> `.mo`) and GTK i18n loading by locale.
- Coupled to GTK source string extraction; source refs (`#: path:line`) show origin for each translatable string.
- Must stay compatible with format specifiers and context keys expected by GTK code.

**Integration role**
- Central Hindi translation asset for a very broad surface: rendering/GL errors, clipboard/DnD, file chooser, printing dialogs, accessibility roles, inspector UI, and GTK tools.
- Loaded at runtime to provide localized text in GTK apps when Hindi locale is active.

**Risks**
- Format-string mismatch risk (placeholder order/count/type) can cause runtime formatting errors.
- Mnemonic collisions/incorrect underscore placement can break keyboard shortcuts.
- Context-sensitive mistranslations can alter semantics (technical strings, protocol/tool terms).
- A few entries appear suspicious and worth QA review, e.g.:
  - EGL plural translation with seemingly unrelated singular text.
  - Some filename validation messages appear to have punctuation mismatch in translation.
- Large catalog size increases regression risk when upstream `POT` changes.

**Study notes**
- Prioritize QA on:
  - all `c-format`/plural entries,
  - accessibility role/action terms,
  - file/print dialog safety-critical prompts,
  - technical tokens that should remain literal (`ftp://`, `dav://`, option names).
- Track untranslated-or-intentionally-English key labels (`Ctrl`, `Alt`, etc.) to ensure consistency with locale keyboard expectations.
- When updating, verify against source comments that explicitly constrain allowed translations (calendar/unit directives, protocol literals, etc.).

