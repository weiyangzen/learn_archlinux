# Research: sources/desktop/gtk/po/ast.po

Source group: `group-010629-0d721dc80ca9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/ast.po`
- **Purpose:** Asturian gettext catalog for GTK/GDK user-facing strings (dialogs, file chooser, print stack, input methods, errors, keyboard labels).
- **Important symbols/configuration:** Standard PO header (`Language: ast`, `Plural-Forms: nplurals=2; plural=n != 1;`), many `msgctxt` keys (e.g., `keyboard label`, `print operation status`), plural blocks (`msgid_plural` + `msgstr[0/1]`), and several `#, fuzzy` entries indicating unreviewed translations.
- **Dependencies:** GNU gettext PO tooling; upstream GTK source references (`gtk/*.c`, `gdk/*.c`, `modules/printbackends/*`) drive msgid extraction/updates.
- **Integration role:** Loaded at runtime by GTK i18n; directly affects CLI option help text, widget labels, keyboard accelerator labels, print/file dialogs, and status/error messages.
- **Risks:** Translation quality inconsistencies and semantic drift. Examples visible in excerpt: option/help mismatches, possible polarity errors, lock-key status wording inconsistencies, and remaining fuzzy entries. These can mislead users even when technically non-fatal.
- **Study notes:** Prioritize reviewing all `fuzzy` and empty `msgstr`, validate placeholder fidelity (`%s`, `%d`, `%H:%M`), and check accelerator underscores/mnemonics for collisions.

## `sources/desktop/gtk/po/az.po`
- **Purpose:** Azerbaijani gettext catalog for GTK/GDK, but appears much older and only partially maintained against newer POT content.
- **Important symbols/configuration:** Header shows `Language: az`, `Plural-Forms: nplurals=2; plural=(n != 1);`; `PO-Revision-Date` (2004) is far older than `POT-Creation-Date` (2010), and there is a suspicious malformed header fragment (`"net>\n"`). Many entries are empty (`msgstr ""`) or `fuzzy`.
- **Dependencies:** Same gettext/GTK localization pipeline as other PO files; relies on msgid stability and periodic merge from updated POT templates.
- **Integration role:** If installed, provides Azerbaijani UI text for GTK components; untranslated/fuzzy strings likely fall back to English or stale translations depending on build/runtime handling.
- **Risks:** High localization regression risk: large untranslated surface, fuzzy auto-matches with incorrect semantics, stale terminology, and potential metadata/header parsing issues. This can produce mixed-language UI and incorrect prompts.
- **Study notes:** Treat as a modernization target: fix header integrity first, run `msgfmt --check`, triage by UI-critical domains (file chooser, print, auth, error dialogs), and systematically resolve fuzzy/empty entries with placeholder and mnemonic validation.

