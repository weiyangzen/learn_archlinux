# Research: sources/desktop/kwin/po/sl/kwin.po

Source group: `group-011155-2bb7195f7aca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/sl/kwin.po`

**Purpose**
- Slovenian (`sl`) localization catalog for KWin UI/CLI/runtime messages, consumed by KDE i18n at runtime and in KCM/plugin UIs.
- Maps English `msgid` strings from many KWin modules (Wayland/X11 backends, debug console, effects, rules, user actions, dialogs) to Slovenian `msgstr`.

**Important symbols/config**
- PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team metadata, UTF-8 encoding.
- Plural logic is explicitly defined: `nplurals=4` with Slovenian plural formula; required for `%1 second(s)` and similar entries.
- Contextual keys via `msgctxt` disambiguate identical source strings (e.g., mouse button labels, action labels, KRunner keywords).
- Contains active entries and obsolete history entries prefixed with `#~` (kept for translator reference, ignored at runtime).

**Dependencies**
- Depends on source extraction from KWin C++/QML/UI files listed in references (`#: file:line`).
- Consumed by KDE translation stack (gettext-compatible PO tooling, KDE `ki18n`/`kde-format` handling).
- Updated from POT template generation workflow (noted by `scripty` metadata/date).

**Integration role**
- Central localization surface for end-user text across compositor startup options, error paths, input debugging, plugin settings, window operations, and accessibility prompts.
- Directly affects UX clarity, diagnostics, and safety prompts (e.g., kill dialog, fullscreen/border warnings, capture/privacy actions).

**Risks**
- Translation quality/inconsistency risk in technical strings (examples in snippet: mixed untranslated terms like “Output/input”; possible mistranslation such as “right control key” rendered as “right arrow”).
- High blast radius: small wording errors can mislead critical actions (termination, security prompts, output management errors).
- Drift risk when source strings change: stale or obsolete entries may hide missing/incorrect localization until runtime.
- Placeholder/format risks (`%1`, `%2`, markup like `<application>`) must stay structurally intact.

**Study notes**
- Prioritize review of security/safety and system-control strings first: EIS remote control prompts, kill/terminate dialogs, output management validation errors.
- Validate consistency glossary for key technical terms (Wayland/X11, output, input, compositor, fullscreen, quick tile, screenshot/screencast).
- Run PO validation checks (`msgfmt --check`) and targeted UI spot checks for context-heavy strings (`msgctxt`) and pluralized messages.
- Obsolete `#~` entries are useful for migration history but should not be treated as active behavior.

