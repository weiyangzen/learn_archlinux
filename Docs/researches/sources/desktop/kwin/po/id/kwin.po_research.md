# Research: sources/desktop/kwin/po/id/kwin.po

Source group: `group-011038-09338526bfd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/id/kwin.po`

- **Purpose:** Indonesian (`Language: id`) gettext catalog for KWin UI/CLI/QML strings, mapping `msgid` (source English) to `msgstr` (Indonesian).
- **Important symbols/config:** Standard PO header fields are present (`Project-Id-Version`, `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2023-12-03`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `X-Generator: Lokalize 23.08.3`). Context-sensitive keys use `msgctxt`; source mapping uses `#:` file:line; formatting marker `#, kde-format` indicates KDE i18n formatting rules.
- **Translation state signals:** Many entries are translated, but there are clear gaps:
  - Empty `msgstr ""` entries (untranslated).
  - `#, fuzzy` entries (needs review/confirmation).
  - `#~` obsolete entries (kept for history, not active runtime output).
- **Dependencies:** Consumed by KDE/Qt i18n stack (gettext + KI18n tooling). Built from KWin POT templates and maintained via localization tools (e.g., Lokalize).
- **Integration role:** Provides localized text across major KWin subsystems (Wayland/X11 backends, debug console, effects/plugins, rules/settings, dialogs, error handling). Impacts end-user UI text, prompts, warnings, and action labels.
- **Risks:** Untranslated/fuzzy strings in sensitive paths (permissions, termination dialogs, output management, screencast/screenshot privacy controls, ICC profile errors) can reduce clarity and cause user misinterpretation. Terminology inconsistency is visible in some legacy translations.
- **Study notes:** Prioritize QA on new 2026 strings and fuzzy entries; validate `%1` placeholders and plural forms; harmonize terminology for core window-management actions; review critical warning/permission prompts first (remote control, kill dialogs, screen capture/privacy, output config errors).

