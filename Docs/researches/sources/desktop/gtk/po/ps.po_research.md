# Research: sources/desktop/gtk/po/ps.po

Source group: `group-010692-873290e9959a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/po/ps.po`

- **Purpose**
  - Pashto (`ps`) GNU gettext catalog for GTK UI/runtime strings (dialogs, errors, printing, file chooser, keyboard labels, input methods, etc.).
  - Provides localized text that GTK uses at runtime when `LANG/LC_MESSAGES=ps`.

- **Important symbols / configuration**
  - Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language`, translator/team metadata.
  - Uses gettext primitives: `msgid`, `msgstr`, `msgctxt`, plural pairs (`msgid_plural` + `msgstr[n]`), and flags like `#, fuzzy`.
  - Contains localization behavior “control strings” used by GTK logic, not just UI text:
    - `calendar:MY`
    - `calendar:week_start:5`
    - `%Id` vs `%d` digit-shaping entries
    - `default:RTL`
  - Mnemonics/accelerators are encoded with `_` prefixes in labels (must remain consistent and unique in context).
  - Obsolete entries are present as `#~ ...` (historical, not active in current catalog processing).

- **Dependencies**
  - Gettext toolchain (`msgfmt`, `msgmerge`) for validation/compilation to `.mo`.
  - GTK/GDK source references (`#: gtk/...`, `gdk/...`, `modules/...`) indicate upstream string origins and coupling to GTK message IDs.
  - Runtime depends on locale resolution and GTK translation loading.

- **Integration role**
  - Acts as one locale asset in GTK’s i18n set; compiled and installed with other `.po` files.
  - Affects system-wide GTK app UX in Pashto: file dialogs, print flows, accessibility labels, error messages, and keyboard terminology.

- **Risks**
  - Many untranslated entries (`msgstr ""`) and fuzzy translations can cause English fallback and inconsistent UX.
  - Format-string safety risk: placeholders like `%s`, `%d`, `%H:%M`, `%Id` must be preserved exactly.
  - Mnemonic conflicts/placement risk from `_` markers in translated labels.
  - Semantic risk in special control translations (`calendar:*`, `default:RTL`): wrong values can change widget behavior.
  - Catalog appears old (2010 POT; 2009 revision), so drift from newer GTK strings/features is likely.

- **Study notes**
  - Prioritize QA on high-frequency surfaces: file chooser, print dialogs, mount/auth prompts, and error messages.
  - Run `msgfmt --check` and plural/context checks; ensure Pashto plural/header rules are explicitly correct.
  - Review fuzzy + empty entries first, then verify RTL wording and accelerator uniqueness in key dialogs.

