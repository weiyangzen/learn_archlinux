# Research: sources/desktop/gnome-shell/po/tg.po

Source group: `group-010293-ece96c3480f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/tg.po`

**Purpose**
- Tajik (`tg`) localization catalog for GNOME Shell UI text, dialogs, settings descriptions, keybinding labels, auth/network prompts, and system actions.
- Maps upstream English `msgid` strings to Tajik `msgstr` translations across Shell JS, C, desktop files, and GSettings schema help text.

**Important symbols/configuration**
- PO header metadata defines localization behavior:
  - `Language: tg`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2019-03-02`, `PO-Revision-Date: 2019-03-13`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (for example button/search-result contexts)
  - `msgid_plural` + indexed plural `msgstr[0..]`
  - `#, javascript-format` and `#, no-c-format` markers for format safety
- Contains active entries plus many obsolete historical entries prefixed with `#~`.
- Contains previous-source markers `#| msgid ...` showing changed upstream strings.

**Dependencies**
- Gettext toolchain (`xgettext/msgfmt`) and GNOME i18n build process.
- Runtime consumers are GNOME Shell modules referenced in comments (`js/ui/...`, `src/...`, `.desktop.in`, `.gschema.xml.in`).
- Formatting dependencies on GLib/strftime and printf-style placeholders (`%s`, `%d`, `%H∶%M`, `%OB`, `%-d`).

**Integration role**
- Compiled to binary translation catalog and loaded when session locale is Tajik.
- Affects visible UX across login flow, network/power menus, accessibility, dialogs, extension prefs, calendar/time formatting, and system actions.
- Also localizes searchable keywords (for action search) where semicolon-separated token behavior matters.

**Risks**
- Multiple untranslated strings remain (`msgstr ""`), producing mixed-language UI.
- Several apparent semantic mismatches in translated text (examples in snippet):
  - `Copy Error` translated as “Show Errors”
  - `Visit extension homepage` mapped to unrelated UUID text
  - `Weather information is currently unavailable` mapped to encryption-related text
- Placeholder/markup risk: any `%s/%d`, HTML (`<a href=...>`), or strftime token mistakes can break rendering or runtime formatting.
- Terminology inconsistency between “extension/pasvand/vasеъшавӣ”, system action wording, and title/button contexts may reduce UX clarity.
- Old obsolete strings (`#~`) can confuse maintenance if not separated from active QA.

**Study notes**
- Prioritize QA on entries with empty `msgstr`, `javascript-format`, and `msgctxt` variants.
- Diff against current GNOME Shell POT to identify drift since 2019 and remove stale assumptions.
- Run automated checks (`msgfmt --check`) plus in-session smoke tests for:
  - Search keywords (`power off;shutdown;...`)
  - Plurals/time/date formats
  - Links and quoted strings
  - Action labels in critical dialogs (logout/power/auth/network).

