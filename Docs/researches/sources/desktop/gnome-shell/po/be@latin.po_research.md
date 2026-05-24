# Research: sources/desktop/gnome-shell/po/be@latin.po

Source group: `group-010251-aa95a114e9c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/be.po`

- **Purpose**: Belarusian (Cyrillic, `be`) gettext catalog for GNOME Shell UI, CLI tooling (`extensions-tool`), schemas, dialogs, and subprojects (`extensions-app`, `gvc`).
- **Important symbols/configuration**:
  - PO header defines locale behavior: `Language: be`, `Plural-Forms: nplurals=3; ...`.
  - Uses `msgctxt` for disambiguation (`search-result`, `title`, `button`, `window-menu`, etc.).
  - Extensive cross-module coverage via source refs (`js/ui/*`, `js/misc/*`, `src/*`, `subprojects/*`).
  - Metadata is recent (`POT-Creation-Date: 2026-04-27`, `PO-Revision-Date: 2026-05-14`), so this file tracks current upstream closely.
- **Dependencies**:
  - Consumed by gettext at build/runtime; depends on stable msgids generated from GNOME Shell code and schema XML.
  - Tied to GNOME Shell modules, GSettings schema descriptions, and Extensions app/tool strings.
- **Integration role**:
  - Provides end-user localization for nearly all shell surfaces: login/session, notifications, screenshots, networking, accessibility, power flows, extension lifecycle, and CLI help/errors.
  - Also localizes keyword lists used by shell search actions (important for discoverability).
- **Risks**:
  - At least one pluralized entry is partially untranslated: `It will be time for a break in %s` keeps English in `msgstr[1]` and `msgstr[2]`.
  - Large catalog size raises regression risk when msgids shift; stale/fuzzy carryover can silently degrade UX.
  - Terminology consistency risk across shell vs extensions subprojects (same concepts translated in many places).
- **Study notes**:
  - Prioritize QA on plural-heavy `breakManager` and time/date formatting strings.
  - Verify search keyword translations remain semicolon-delimited and meaningful in Belarusian.
  - Check `#~` obsolete block only for historical context; it is not active at runtime.

## `sources/desktop/gnome-shell/po/be@latin.po`

- **Purpose**: Belarusian Latin-script (`be@latin`) localization catalog for GNOME Shell and related subprojects.
- **Important symbols/configuration**:
  - Header: `Language: be@latin`, same 3-form plural rule as `be`.
  - Last translator is `Kanviertar Tradycyjny`, indicating conversion-driven workflow rather than direct hand translation.
  - Metadata is older (`POT-Creation-Date: 2025-03-16`, `PO-Revision-Date: 2025-03-08`) than `be.po`.
- **Dependencies**:
  - Same gettext/msgid dependency chain as `be.po`; strongly coupled to exact upstream strings and contexts.
  - Depends on script-conversion quality for punctuation, apostrophes, and natural phrasing.
- **Integration role**:
  - Supplies Latin-script alternative locale for users preferring transliterated Belarusian.
  - Covers shell UI + extensions app/tool, but against an older template snapshot.
- **Risks**:
  - **Version drift** vs current upstream: older POT means likely missing/newly changed strings compared with `be.po`.
  - Multiple punctuation/orthography artifacts suggest automated conversion issues (`Somethings gone wrong`, `Were very sorry`, `Its time`, `doesnt`), which can reduce UI quality and polish.
  - Same partial plural translation issue appears in break reminders (English text left in some plural forms).
  - Source reference line numbers and some paths differ from current tree, signaling potential merge lag.
- **Study notes**:
  - Treat this file as needing sync/rebase against current POT before quality polish.
  - Run targeted lint/QA for untranslated fragments, apostrophe loss, and Latin orthography consistency.
  - Compare string-by-string against `be.po` to catch missing entries introduced after 2025-03.

