# Research: sources/desktop/gtk/po/ga.po

Source group: `group-010655-14d65d5305f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/ga.po`

### Purpose
Irish (`ga`) gettext catalog for GTK/GDK user-facing strings, covering CLI help, UI labels, accessibility text, file chooser dialogs, printing backends, inspector/debug UI, and platform-specific error messages.

### Important symbols/configuration
- **PO header metadata**:
  - `Project-Id-Version: gtk+.master`
  - `POT-Creation-Date` / `PO-Revision-Date` around 2015-09-30
  - `Language: ga`, UTF-8 encoding
  - `Plural-Forms: nplurals=5; ...` (critical for Irish plural handling)
- **Core PO constructs used**:
  - `msgid` / `msgstr` for base mappings
  - `msgid_plural` + indexed `msgstr[0..4]` for pluralized strings
  - `msgctxt` for context disambiguation (e.g., `keyboard label`, `Stock label`, `input method menu`)
  - translator flags like `#, fuzzy`
- **Coverage pattern**: references span many GTK/GDK source files (`gtkfilechooserwidget`, `gtkprint*`, `gtkaboutdialog`, `gtkplacessidebar`, `gdkglcontext*`, etc.), showing this file is a broad locale surface, not component-specific.

### Dependencies
- Depends on **GNU gettext** toolchain and GTK i18n loading pipeline.
- Runtime dependency on locale selection (`ga`) and compiled MO artifacts generated from this PO.
- Semantic dependency on stable `msgid` keys from upstream source; changed keys invalidate existing translations.

### Integration role
- Acts as the Irish localization layer consumed at runtime by GTK/GDK.
- Impacts UX in:
  - desktop widgets and dialogs
  - accessibility action names/descriptions
  - command-line tool diagnostics and help
  - backend/platform-specific operational errors (GL, print, mount, file ops).
- Provides locale-specific behavior hints via translated pseudo-config strings (e.g., `calendar:MY`, `calendar:week_start:0`, `default:mm`, `default:LTR`).

### Risks
- **Incomplete localization**: many `msgstr ""` entries remain untranslated.
- **Potentially stale/uncertain entries**: multiple `#, fuzzy` flags indicate machine/approximate or outdated matches.
- **Terminology consistency risk** across huge surface area (accessibility, printing, filesystem, inspector).
- **Context-sensitive mistranslation risk** if `msgctxt` distinctions are lost during updates.
- **Plural correctness risk** if editors/tools mishandle 5-form Irish plural indexes.

### Study notes
- Prioritize QA on:
  - empty and `fuzzy` entries
  - accessibility strings (`Action name/description`)
  - destructive confirmation dialogs (delete/replace/unmount/eject)
  - technical error text (GL/context/serialization/print backend).
- For future maintenance, diff against updated POT and revalidate:
  - plural forms,
  - context-preserving keys,
  - keyboard label conventions and accelerator markers (`_` mnemonics).

