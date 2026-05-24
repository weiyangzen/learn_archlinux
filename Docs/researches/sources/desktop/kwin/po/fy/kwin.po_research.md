# Research: sources/desktop/kwin/po/fy/kwin.po

Source group: `group-011019-28500ee595a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/fy/kwin.po`

- **Purpose:** Frisian (`fy`) gettext catalog for KWin, translating runtime/UI strings across compositor core, debug tools, helpers, effects/plugins, KCM/config UIs, shortcuts/actions, and window-management messages.
- **Important symbols/configuration:** PO header fields (`Project-Id-Version`, `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2010-07-20`, `Language: fy`, `Plural-Forms: nplurals=2; plural=n != 1;`) define catalog identity and plural behavior. `msgctxt` is heavily used to disambiguate same English tokens by UI context.
- **Structure signals:** Source references (`file.cpp:line`, `.ui`, `.qml`, `.kcfg`) show this catalog spans C++ backend/frontend, Qt Designer forms, QML, and KConfig schemas. Obsolete entries (`#~`) preserve historical strings.
- **Dependency surface:** Depends on KDE i18n extraction/lookup pipeline (`kde-format`, `kde-kuit-format`), gettext PO tooling, and exact runtime placeholder formatting (`%1`, plural entries, context keys).
- **Integration role:** Acts as the localization layer consumed by KWin and its modules at runtime, including high-impact flows like crash/reset notices, kill/freeze dialogs, output management errors, input-capture permissions, and action/shortcut labels.
- **Current state/risk indicators:** Large volume of empty `msgstr ""` for new strings and many `#, fuzzy` markers indicate stale translation coverage versus current POT. Header revision date (2010) vs POT date (2026) suggests long-lag maintenance.
- **Primary risks:** English fallback in production UI; mistranslations in safety-critical prompts (terminate app, fullscreen/no-border warnings, permission dialogs); placeholder/context mismatch bugs (`%1`, action wording); inconsistent terminology across old/new strings.
- **Study notes:** Prioritize untranslated/fuzzy strings by user impact first (session/logout, kill dialog, security/input control, screen/output errors). Validate placeholder fidelity and plural handling. Review `msgctxt` collisions and obsolete (`#~`) drift to avoid reintroducing deprecated wording.

