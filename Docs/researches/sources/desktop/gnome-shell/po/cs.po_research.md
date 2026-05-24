# Research: sources/desktop/gnome-shell/po/cs.po

Source group: `group-010255-552106eff451`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/cs.po`

**Purpose**
- Czech (`cs`) gettext catalog for GNOME Shell and related subcomponents (core shell UI, GDM/login UI, extensions app/tool, gvc strings).
- Maps English `msgid` source strings to Czech `msgstr` for runtime localization.

**Important symbols/configuration**
- PO header metadata is current and explicit: `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-04`, language `cs`, generator `Poedit 3.8`.
- Plural rule is critical: `nplurals=3; plural=(n==1)?0:(n>=2 && n<=4)?1:2;`.
- Uses contextual and formatted entries heavily:
- `msgctxt` for disambiguation (e.g., search result labels, window/menu contexts).
- `msgid_plural` with `msgstr[0..2]` for Czech grammar.
- Format flags: `javascript-format`, `c-format`, `no-c-format`.
- Contains translator comments and many source references (`js/...`, `src/...`, `data/...`, `subprojects/...`).
- Includes obsolete historical entries (`#~`) retained for translation history.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgfmt`) and GNOME build localization flow.
- Tight coupling to source string extraction from JS, C, XML schema, desktop/metainfo, and UI definition files.
- Runtime consumers: GNOME Shell, login/session dialogs, quick settings, screenshot/recording UX, extension manager/tooling.

**Integration role**
- Central locale artifact enabling Czech UX consistency across system shell surfaces and extension-management flows.
- Bridges multiple code areas in one domain, so changes in upstream strings propagate here for translator maintenance.

**Risks**
- Placeholder/format mismatches (`%s`, `%d`, `%H:%M`, HTML fragments) can cause runtime formatting errors or broken UI text.
- Context-sensitive terms (session/login/logout, power actions, accessibility terms) can drift semantically if source changes.
- Accelerator markers (`_Label`) and punctuation/length constraints may conflict with UI layout or shortcut behavior.
- Obsolete entries can hide churn; active vs deprecated strings must be distinguished during maintenance.

**Study notes**
- Run `msgfmt --check --check-format` during validation to catch format/plural issues early.
- Prioritize review of entries with `msgctxt`, plural forms, and inline markup (`<a>`, `<i>`).
- Track high-churn areas referenced here (network, screenshots, extensions, session/power dialogs) for frequent re-translation pressure.
- When auditing regressions, compare against current POT and ensure removed `#~` strings are not mistaken for active coverage.

