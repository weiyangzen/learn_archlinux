# Research: sources/desktop/gtk/po/kn.po

Source group: `group-010671-0cd7e231967c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/kn.po`

**Purpose**
- Kannada (`kn`) gettext catalog for GTK/GDK UI, CLI help, accessibility labels, print dialogs, file chooser, inspector, and backend/runtime error strings.
- Maps English `msgid` to Kannada `msgstr`, enabling locale-specific UI text at runtime.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: gtk+.master.kn`
  - `POT-Creation-Date: 2014-09-22`
  - `PO-Revision-Date: 2014-09-23`
  - `Language: kn`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses `msgctxt` heavily to disambiguate identical source strings (for example `keyboard label`, `Stock label`, `switch`, `Color name`, `print operation status`).
- Contains `c-format` entries and pluralized forms (`msgid_plural` + `msgstr[0/1]`) that must preserve format placeholders.
- Includes obsolete/deprecated translations as `#~ ...` entries (historical strings no longer active).

**Dependencies**
- GNU gettext toolchain and GTK i18n loading path (`po` catalogs compiled to `.mo`).
- Source-string coupling to many GTK/GDK modules (`gtkfilechooser`, `gtkprint*`, `inspector`, `gdk`, `cups/cloudprint/file/lpr backends`).
- Locale behavior depends on system locale data (digits/calendar formatting comments indicate this explicitly).

**Integration role**
- Central localization layer consumed across desktop widgets, dialogs, input methods, printing, accessibility, and diagnostics.
- Impacts user-facing quality broadly: menu mnemonics, action labels, warnings, status text, and command-line option help.

**Risks / quality concerns**
- Age/staleness risk: catalog tied to 2014 POT/PO dates; newer GTK strings may be missing or changed elsewhere.
- Placeholder/format risk: any mismatch in `%s/%d`, plural forms, or context can cause incorrect runtime output.
- Mnemonic risk: underscore accelerators (`_Open`, `_Save`, etc.) may conflict or be inconsistent in Kannada UI.
- Consistency risk: mixed untranslated tokens/English technical labels are present by design in places, but may reduce UX coherence.
- A few entries appear semantically suspicious (for example one Wintab default sentence translation polarity), worth validation in QA.

**Study notes**
- When auditing, prioritize:
  - `c-format` and plural entries.
  - `msgctxt` correctness where identical English strings appear in different domains.
  - Mnemonic uniqueness in high-traffic dialogs (file chooser, print, app chooser).
  - Active vs obsolete (`#~`) separation before proposing translation changes.

