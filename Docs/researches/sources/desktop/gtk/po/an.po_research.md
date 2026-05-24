# Research: sources/desktop/gtk/po/an.po

Source group: `group-010625-62e770b15afc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/am.po`

- **Purpose**: Amharic (`Language: am`) gettext catalog for GTK UI/runtime strings (GDK/GTK core, file chooser, printing backends, input methods, icon cache tool, etc.).
- **Important symbols/configuration**:
  - PO header shows very old lineage: `Project-Id-Version: gtk+ 2.0`, `POT-Creation-Date: 2010-10-01`.
  - Uses `msgctxt` heavily (`keyboard label`, `Stock label`, `input method menu`, `paper size`, etc.).
  - Contains `c-format` entries and pluralized entries (`msgid_plural` + `msgstr[0]/[1]`), plus many `#, fuzzy` flags.
  - Many untranslated entries (`msgstr ""`) and many fuzzy mappings from unrelated older strings.
  - Includes obsolete historical strings at end (`#~`), useful for migration history but not active.
- **Dependencies**:
  - Gettext toolchain (`xgettext/msgmerge/msgfmt`) and GTK source references (`gdk/*`, `gtk/*`, `modules/*`) for extraction/merge.
  - Runtime locale loading via standard `.mo` compiled output.
- **Integration role**:
  - Feeds localized UI text across GTK widgets/dialogs and backend status messages.
  - Affects accessibility/action labels, command-line help, print/file dialogs, and error messages.
- **Risks**:
  - High localization incompleteness (many empty/fuzzy entries) likely causes English fallback and inconsistent UX.
  - Fuzzy or mismatched translations can produce wrong semantics (especially keyboard labels, stock actions, auth/print errors).
  - Format-string/plural handling needs validation; missing or wrong forms can break runtime formatting.
  - Missing explicit `Plural-Forms` in header is a maintenance risk (tool/runtime defaults may be wrong for Amharic rules).
- **Study notes**:
  - Prioritize clearing fuzzy/empty entries in safety-critical UX paths (file operations, auth, print errors).
  - Run `msgfmt --check --check-format` and a fuzzy/untranslated count pass before shipping.
  - Review mnemonic underscores (`_`) and `msgctxt`-scoped keys carefully to avoid accelerator/key-label regressions.

## `sources/desktop/gtk/po/an.po`

- **Purpose**: Aragonese (`Language: an`) GTK translation catalog, broader/newer than `am.po`, covering core GTK plus accessibility and modern chooser/dialog strings.
- **Important symbols/configuration**:
  - Header indicates GTK UI “master” era (`POT-Creation-Date: 2013-03-23`), with `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Strong use of contexts (`Action name/description`, `keyboard label`, `Stock label`, `Color name`, etc.).
  - Includes formatted strings (`c-format`), plural blocks, accelerator mnemonics, and ellipsis-style modern UI labels.
  - Contains translations for newer modules/features (a11y actions, app chooser, color chooser, lock button, gtk-launch help).
- **Dependencies**:
  - Standard gettext workflow and GTK extraction references.
  - Tight coupling to GTK string IDs and contexts; correctness depends on msgid stability and merge quality.
- **Integration role**:
  - Provides near-complete Aragonese UI for GTK apps: dialogs, file/print workflows, accessibility metadata, and backend status text.
  - Helps AR locale users across both desktop-facing UI and command/help surfaces.
- **Risks**:
  - Even with high coverage, correctness risks remain in terminology consistency and technical strings (printing/auth/backend states).
  - Mnemonic collisions/underscore placement may cause shortcut conflicts in some dialogs.
  - `c-format` placeholders and punctuation/ellipsis variants must stay synchronized with upstream msgids.
- **Study notes**:
  - Validate with `msgfmt --check --check-format` and run mnemonic-conflict review in major dialogs.
  - Track upstream msgid churn (especially GTK deprecations/renames) to avoid silent fallback to English.
  - For QA, focus on a11y action labels and print/file chooser flows where context precision matters most.

