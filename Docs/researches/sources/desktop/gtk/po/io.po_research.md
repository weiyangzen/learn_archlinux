# Research: sources/desktop/gtk/po/io.po

Source group: `group-010666-e1b61bacf264`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/io.po`

- **Purpose:** Ido (`Language: io`) gettext catalog for GTK+/GDK UI and runtime messages (dialogs, file chooser, printing, keyboard labels, errors, CLI `--help` text).
- **Important symbols/configuration:** Header metadata (`Project-Id-Version: gtk+ 2.12.1`, `POT-Creation-Date: 2010-10-01`), UTF-8 encoding, and plural rule `Plural-Forms: nplurals=2; plural=n != 1;`.
- **Important translation mechanics:** Uses `msgctxt` (e.g., `keyboard label`, `Stock label`, `paper size`) to disambiguate identical `msgid`s; uses `c-format` strings with `%s/%d`; uses plural blocks (`msgid_plural` + `msgstr[0/1]`); contains many `#, fuzzy` entries and many empty `msgstr ""`.
- **Dependencies:** GNU gettext toolchain (`msgfmt`, PO/MO flow), GTK source string domains referenced by `#:` locations (e.g., `gtk/gtkprintunixdialog.c`, `gdk/gdk.c`), locale runtime loading of compiled `.mo`.
- **Integration role:** This file is the language layer for GTK components across desktop UX: file chooser, printing stack (CUPS/LPR/file backends), calendar/format directives, icon cache tool output, input methods, and accessibility/stock labels.
- **Risks:** High incompleteness (empty/fuzzy translations) leads to mixed-language UI; format-token mistakes in `c-format` strings can break runtime formatting; special control strings must remain exact (`calendar:MY|YM`, `calendar:week_start:*`, `default:mm|inch`, `default:LTR|RTL`) or behavior can break; old/stale metadata suggests drift from upstream POT.
- **Study notes:** Prioritize `fuzzy` and empty entries in user-facing high-frequency paths (file chooser, print dialog, error prompts); validate with `msgfmt --check --check-format`; verify placeholder and plural consistency; review context-sensitive labels (`msgctxt`) separately from plain strings; ignore `#~` obsolete entries for runtime, but use them as migration hints.

