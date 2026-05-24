# Research: sources/desktop/gtk/po/af.po

Source group: `group-010624-7c310e5054c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/af.po`

- **Purpose**
  - Afrikaans (`af`) GNU gettext catalog for GTK/GDK UI strings, errors, CLI help text, accessibility labels, inspector UI, printing dialogs, file chooser, input methods, and paper-size names.
  - Converts English `msgid` strings from source into localized `msgstr` values used at runtime.

- **Important symbols / configuration**
  - Header metadata defines catalog behavior: `Language: af`, `Content-Type: UTF-8`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - `#, c-format` marks format-sensitive strings (`%s`, `%d`) that must preserve placeholders.
  - `msgctxt` disambiguates same text in different contexts (e.g., `"keyboard label"`, `"Stock label"`, `"printing option"`).
  - Accelerator/mnemonic markers use `_` in labels (e.g., `_Open`, `_Cancel`) and must remain consistent with GTK conventions.
  - Contains active entries plus obsolete/fuzzy history (`#~`, `#, fuzzy`) that are not used at runtime but matter for maintenance.

- **Dependencies**
  - Depends on gettext toolchain semantics (`msgid/msgstr`, contexts, plurals) and GTK’s translation lookup.
  - Tied to upstream source keys in many modules (`gdk/*`, `gtk/*`, `modules/printbackends/*`, inspector `.ui` files).

- **Integration role**
  - Central locale resource for Afrikaans user-facing text across GTK stack; loaded via locale catalogs during UI rendering and error/report generation.
  - Ensures consistent terminology across widgets, dialogs, accessibility actions, keyboard labels, and print/file workflows.

- **Risks / quality concerns**
  - Many entries are still untranslated (`msgstr ""`), causing fallback to English and mixed-language UX.
  - Placeholder mismatch risk in formatted strings (`%s/%d`, plural forms) can break runtime messages if edited incorrectly.
  - Mnemonic underscore placement can conflict or disappear, hurting keyboard accessibility.
  - Some translations appear typo-prone/inconsistent (e.g., occasional spelling/spacing issues), which may reduce UX quality.
  - Large scope means upstream string churn can quickly create stale/obsolete entries.

- **Study notes**
  - Prioritize audit of empty `msgstr` entries and all `c-format` strings first.
  - Verify pluralized entries (`msgid_plural` + `msgstr[0/1]`) against Afrikaans rule already configured.
  - Review context-sensitive groups (`keyboard label`, print options, inspector) for consistency and terminology alignment.
  - Keep obsolete (`#~`) entries separate from active quality checks when measuring translation completeness.

