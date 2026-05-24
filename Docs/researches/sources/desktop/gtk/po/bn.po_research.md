# Research: sources/desktop/gtk/po/bn.po

Source group: `group-010634-4b69ea3dae9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/gtk/po/bn.po](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/po/bn.po)

- **Purpose**
  - Bengali (`Language: bn`) gettext catalog for GTK/GDK/GSK/UI/tooling strings.
  - Maps English `msgid` UI/runtime/error text to Bengali `msgstr` for localized GTK applications and CLI tools.

- **Important symbols/configuration**
  - PO header metadata is present and recent (`POT-Creation-Date: 2023-10-19`, `PO-Revision-Date: 2023-10-24`, `X-Generator: Poedit 3.4`).
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Contains `c-format` entries with printf placeholders (`%s`, `%d`, `%u`, `%p`, etc.) that must remain structurally consistent.
  - Contains `msgctxt` and accelerator-marked labels (`_Open`, `_Cancel`) where underscores and context are semantically meaningful.
  - Includes many `#, fuzzy` markers and `# FIXME` comments.
  - Contains a large obsolete block (`#~ msgid ...`) from older GTK message sets.

- **Dependencies**
  - gettext toolchain (`msgfmt`, PO/MO workflow) and GTK i18n loading at runtime.
  - String extraction/upstream templates from many GTK subsystems (gdk, gtk, inspector, print backends, tools).
  - Locale behavior depends on exact sentinel values in some strings (calendar/unit directives).

- **Integration role**
  - Central Bengali localization layer spanning runtime errors, dialogs, widgets, accessibility inspector, print UI, file chooser, media, and GTK command-line tools.
  - Used transitively by most GTK apps when Bengali locale is active, so quality here affects broad UX and diagnostics.

- **Risks observed**
  - Some sentinel/config-like strings appear translated in ways that may break logic (example: `msgid "calendar:MY"` translated as natural Bengali text instead of required token form).
  - Multiple fuzzy/unfinalized translations can ship awkward or incorrect UI text.
  - Several entries look semantically mismatched or duplicated from unrelated strings (indicative of translation drift).
  - Placeholder/format safety is critical; any `%` mismatch can cause runtime formatting issues.
  - Inconsistent style and partial English leftovers (`Show Text`) reduce localization quality.

- **Study notes**
  - Prioritize QA for: `fuzzy` entries, `FIXME` entries, `c-format` entries, and directive-like msgids (`calendar:*`, `default:mm`).
  - Run automated checks (`msgfmt --check-format`, `msgattrib --only-fuzzy`) before updates.
  - Review accelerator keys for collisions and correctness in Bengali UI.
  - Separate active translations from obsolete `#~` history during maintenance to reduce reviewer noise.

