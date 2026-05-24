# Research: sources/desktop/gtk/po/li.po

Source group: `group-010674-ac88d9b730b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/lg.po` (Luganda)

**Purpose**
- Luganda localization catalog for GTK/GDK user-facing strings (CLI options, dialogs, file chooser, printing, input methods, key labels, errors).
- Maps `msgid` (source English) to `msgstr` (Luganda), including plural forms and contextual strings.

**Important symbols / configuration**
- Header metadata indicates GTK+ era and locale wiring:
  - `Project-Id-Version: gtk+-2.22`
  - `Language: lg`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses `msgctxt` for disambiguation (e.g., `"keyboard label"`, `"Stock label"`, `"print operation status"`).
- Contains plural entries via `msgid_plural` + `msgstr[0/1]`.
- Includes many accelerator-marked labels (`_Open`, etc.) where underscore placement matters for mnemonics.

**Dependencies**
- GNU gettext PO toolchain (`msgfmt`, `msgmerge`, runtime `libintl` behavior).
- GTK source references (`#: ../gtk/...`, `../gdk/...`) tie entries to code locations.
- Locale/runtime must support UTF-8 and Luganda rendering for full effect.

**Integration role**
- Loaded by GTK i18n at runtime when `LANG/LC_MESSAGES` selects `lg`.
- Affects broad UI surface: core widgets, file dialogs, print dialogs/backends, icon cache tool messages, input modules, and status/error feedback.

**Risks**
- Significant untranslated entries (`msgstr ""`) remain, especially in newer/less common paths (print backends, serialization errors, some key labels).
- Potential terminology inconsistency across subsystems due to mixed translated/untranslated states.
- Mnemonic conflicts or broken accelerators can occur when underscores are inconsistent.
- Some translations appear semantically risky (example: `Switch` mapped to `yinci` near `gtkswitch`), suggesting possible mistranslation drift.

**Study notes**
- Prioritize QA on: empty `msgstr`, `#, fuzzy`-equivalent quality issues, and accelerator collisions.
- Validate plural correctness against Luganda grammar in real UI flows.
- Diff against template (`.pot`) to find obsolete/missing strings and re-run merge workflow.
- High-value test surfaces: file chooser, print dialog, keyboard labels, and error-reporting paths.

---

## `sources/desktop/gtk/po/li.po` (Limburgish)

**Purpose**
- Limburgish translation catalog for GTK/GDK interface strings, covering core UI, dialogs, printing, file operations, and toolkit diagnostics.
- Serves as locale resource for `li` at runtime.

**Important symbols / configuration**
- Header shows older/possibly stale metadata:
  - `Project-Id-Version: gtk+ 2.0`
  - `POT-Creation-Date: 2010-10-01`
  - `PO-Revision-Date: 2003-05-28`
  - `Language: li`
- No explicit `Plural-Forms` entry visible in provided excerpt (risk for plural handling defaults).
- Extensive `#, fuzzy` markers and many empty `msgstr`.
- Contains large block of obsolete historical entries (`#~ msgid ...`) from old gdk-pixbuf/GTK strings.

**Dependencies**
- gettext pipeline and GTK i18n runtime.
- Source references across `gdk/`, `gtk/`, `modules/printbackends/`, and tests.
- Encoding and locale infrastructure for UTF-8 Limburgish text.

**Integration role**
- Runtime UI translation layer for Limburgish users.
- Influences both interactive UI copy and technical/error messages across platform backends (X11/Win32/CUPS/file/lpr/papi).

**Risks**
- Translation coverage is incomplete and inconsistent (many untranslated/fuzzy strings).
- Very old revision metadata suggests low maintenance and potential mismatch with newer template strings.
- Obsolete entries increase maintenance noise and reviewer confusion.
- Terminology/style inconsistency likely (mixed direct English carryover, partial translations, fuzzy reuse).

**Study notes**
- Start with cleanup workflow: remove/ignore obsolete entries, refresh with current POT, then resolve fuzzy entries.
- Add/verify `Plural-Forms` for Limburgish to avoid runtime plural misselection.
- Perform mnemonic/access-key QA after translation updates.
- Focus regression checks on high-frequency UI paths: file chooser, print dialog, stock labels, and keyboard accelerator labels.

