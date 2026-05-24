# Research: sources/desktop/glib/po/ga.po

Source group: `group-009940-73461e5dd55d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/glib/po/ga.po](/home/sansha/Github/learn_archlinux/sources/desktop/glib/po/ga.po)
- **Purpose:** Irish (`ga`) gettext catalog for GLib/GIO user-facing strings (errors, CLI help, date/time names/formats, size units, D-Bus/tooling messages).
- **Important symbols/configuration:** Header metadata is old (`POT-Creation-Date: 2011-09-04`), `Language: ga`, UTF-8, and `Plural-Forms: nplurals=5` with a custom Irish rule. Uses `msgctxt` heavily (notably `GDateTime`) to disambiguate identical source strings. Contains `#, fuzzy` markers and many empty `msgstr`.
- **Dependencies:** GNU gettext PO workflow (`msgid/msgstr/msgctxt`, plural blocks), tied to GLib/GIO source references (`../glib/...`, `../gio/...`) for extraction/merge.
- **Integration role:** Feeds runtime localization for GLib/GIO consumers; untranslated/fuzzy entries typically fall back to English, so this file directly affects mixed-language UX in apps/tools using locale `ga`.
- **Risks:** Significant translation debt (many blanks), stale catalog age vs newer upstream strings, fuzzy entries may be semantically wrong, and pluralized entries with empty forms can produce poor output quality.
- **Study notes:** Prioritize auditing fuzzy + empty entries and validating high-frequency diagnostics (`gfile`, `gdbus`, `gsettings`, `gspawn`). Re-check plural handling correctness for Irish’s 5-form rule before bulk updates.

## [sources/desktop/glib/po/gd.po](/home/sansha/Github/learn_archlinux/sources/desktop/glib/po/gd.po)
- **Purpose:** Scottish Gaelic (`gd`) translation catalog for newer GLib/GIO era strings, with expanded coverage of modern CLI tools (`gapplication-tool`, `gio-tool`, `gresource-tool`, updated `gsettings-tool`, D-Bus flows).
- **Important symbols/configuration:** Header shows newer baseline (`POT-Creation-Date: 2017-09-11`, revision 2018), UTF-8, `Plural-Forms: nplurals=4`, plus `X-Generator: Virtaal` and GNOME style metadata. Uses typographic quotes (“ ”) and ellipsis (`…`) in many `msgid/msgstr`, requiring consistent UTF-8-safe tooling.
- **Dependencies:** Same gettext pipeline plus GLib/GIO extraction references; includes many tool-specific command help strings, so output quality affects command-line UX/documentation text.
- **Integration role:** Locale layer for `gd` across GLib runtime errors and GIO command utilities; provides both system-level diagnostics and interactive CLI help text.
- **Risks:** Coverage is still partial (many untranslated entries), so users may see mixed Gaelic/English. Plural blocks exist but some are unfilled. Quote/style differences across older vs newer strings can create inconsistency if merged mechanically.
- **Study notes:** Track translation completeness by subsystem (core runtime vs CLI help). Validate placeholders (`%s`, `%d`, `%lu`) and argument-order safety in translated command/error strings before release packaging.

