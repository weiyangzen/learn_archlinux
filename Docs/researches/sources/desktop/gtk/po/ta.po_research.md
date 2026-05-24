# Research: sources/desktop/gtk/po/ta.po

Source group: `group-010702-0cc92d72162a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/po/ta.po`

**Purpose**  
Tamil (`ta`) gettext catalog for GTK UI/runtime strings. It localizes messages across GDK/GTK core, accessibility labels, file chooser, print dialogs, inspector UI, input methods, and backend errors/status text.

**Important symbols/configuration**  
- PO header metadata: project/version, translator history, `Language: ta`, UTF-8, and `Plural-Forms: nplurals=2; plural=(n!=1);`.
- `msgctxt` is heavily used to disambiguate same `msgid` in different UI contexts (for example keyboard labels, stock labels, print status).
- Mnemonics/accelerators appear via `_` markers in labels and must stay consistent with GTK expectations.
- Format placeholders and printf tokens (`%s`, `%d`, `%u`, `%p`, `%H:%M`, `%Y`, etc.) are pervasive and must be preserved exactly.
- Contains active entries plus obsolete history entries prefixed with `#~`.

**Dependencies**  
- Standard GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and PO syntax rules.
- GTK source references (`#:` paths) indicate origin strings in C/UI headers; this file tracks those upstream msgids.
- Runtime integration depends on compiled MO catalogs and locale selection.

**Integration role**  
Acts as the Tamil localization layer for GTK-provided strings, including text shown by applications that rely on GTK defaults (dialogs, menu labels, keyboard names, printing, inspector, backend status/errors).

**Risks / quality concerns visible in this file**  
- Mixed translation quality: some msgstr remain in English, some appear partially translated or garbled.
- Potential placeholder/grammar issues in some entries; malformed punctuation/duplication appears in places.
- Mnemonic conflicts are possible when many labels reuse the same accelerator letter.
- Large surface area and legacy/obsolete entries increase drift risk versus upstream GTK string changes.

**Study notes**  
- Validate with `msgfmt --check --check-format` to catch format and syntax problems early.
- Audit untranslated/fuzzy/odd entries (especially long technical/error strings and accessibility text).
- Review accelerator uniqueness in key dialogs/menus.
- Separate active vs obsolete (`#~`) content during maintenance to reduce noise.

