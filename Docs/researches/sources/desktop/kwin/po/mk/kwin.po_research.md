# Research: sources/desktop/kwin/po/mk/kwin.po

Source group: `group-011078-007c3a1791d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/mk/kwin.po`

**Purpose**
- Macedonian (`mk`) localization catalog for KWin UI, diagnostics, CLI options, plugin settings, and runtime error messages.
- Maps source `msgid` strings from many KWin components to translated `msgstr` values.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2010-01-30` (very old relative to template date)
  - `Language: mk`
  - `Plural-Forms: nplurals=3; ...`
- Core PO constructs used heavily:
  - `msgctxt` for disambiguation (buttons, actions, technical labels).
  - `#, fuzzy` flags marking uncertain/outdated translations.
  - `#~` obsolete entries kept as history.
  - `msgid_plural` blocks for pluralized text.
- Large number of untranslated entries (`msgstr ""`) across newer Wayland/debug/effects functionality.

**Dependencies**
- GNU gettext PO toolchain and KDE i18n extraction/merge workflow (`kde-format` markers).
- Bound to KWin source references (`file.cpp:line`) across modules like Wayland/X11 backends, debug console, effects plugins, user actions, tabbox, screencast, rules KConfig schemas.

**Integration role**
- Runtime localization source for KWin text shown in:
  - Window manager menus/actions.
  - Debug and diagnostics UI.
  - Plugin configuration dialogs/QML UI.
  - Error/reporting paths (ICC, PipeWire, Xwayland, output management).
- Critical for user-facing consistency in Plasma desktop behavior and accessibility for Macedonian users.

**Risks**
- Major freshness gap: 2010 revision vs 2026 template implies high untranslated surface and potential mixed-language UI.
- `fuzzy` translations may be semantically wrong for updated features/contexts.
- Technical keywords (e.g., KRunner triggers, protocol terms like `V120`, command labels) can break UX expectations if mistranslated.
- Obsolete blocks (`#~`) increase maintenance noise and can hide what is actually active.

**Study notes**
- Prioritize auditing:
  1. Empty `msgstr` entries.
  2. `fuzzy` entries tied to safety-critical prompts (terminate app, remote input control, output config errors).
  3. Action/shortcut terminology consistency (window actions, desktop/screen movement, effect toggles).
- Treat this file as a cross-cutting map of KWin feature surface; it’s useful for discovering subsystems and user-visible entry points quickly.

