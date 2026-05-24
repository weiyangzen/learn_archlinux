# Research: sources/desktop/gnome-shell/po/da.po

Source group: `group-010256-d0a0202fd7bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/da.po`

### Purpose
Danish (`da`) gettext catalog for GNOME Shell and related subprojects (extensions app/tool, gvc). It maps English UI/source strings (`msgid`) to Danish translations (`msgstr`) used across shell UI, login/session flows, settings, notifications, extension management, and CLI messages.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: gnome-shell`
  - `POT-Creation-Date: 2026-03-06`
  - `PO-Revision-Date: 2026-03-07`
  - `Language: da`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses gettext features heavily:
  - `msgctxt` for disambiguation (e.g., search result labels, button/title/action contexts).
  - `msgid_plural` + `msgstr[0|1]` for plural handling.
  - Format flags like `#, javascript-format`, `#, c-format`, `#, no-c-format`, `#, no-javascript-format`.
- Translator comments document terminology conventions (e.g., “dash => favoritområde”, “overview => overblik”) and edge-case interpretation notes.

### Dependencies
- Upstream POT extraction from GNOME Shell sources (`js/*`, `src/*`, `data/*.xml`, GSettings schemas, UI XML, subprojects).
- Runtime i18n stack: gettext/glib locale loading.
- Build/l10n pipeline that compiles PO -> MO and installs locale assets.
- String contract dependencies:
  - printf-style placeholders (`%s`, `%d`, `%H:%M`, etc.).
  - UI mnemonics/accelerators (`_Cancel`, `_Remove`, etc.).
  - Markup-sensitive text (e.g., `<i>%s</i>`).

### Integration role
Acts as the Danish localization layer for:
- Core shell UX (overview, dash, notifications, screenshot/screencast, quick settings, auth dialogs).
- System/session management and GDM login.
- GNOME Extensions GUI and `extensions-tool` CLI.
- Accessibility, networking, power, media, and device management text.

### Risks
- Placeholder mismatch risk in formatted strings can break rendering/runtime formatting.
- Context-sensitive mistranslation risk (`msgctxt`/technical terms like “session”, “mode”, “state”).
- Terminology drift across modules (shell vs extensions vs tool output).
- Obsolete entries (`#~`) may hide historical wording conflicts and can confuse maintenance if reintroduced upstream.
- Mixed punctuation/style inconsistencies may reduce UX coherence.

### Study notes
- Validate with strict checks (`msgfmt --check --check-format`).
- Audit high-risk categories first: formatted strings, markup, plural entries, accelerator keys.
- Track GNOME upstream churn around rapidly evolving areas (extensions, screenshot/screencast, quick settings, parental controls).
- Keep a term glossary aligned with translator comments to preserve consistency across future updates.

