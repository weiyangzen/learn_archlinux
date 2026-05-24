# Research: sources/desktop/kwin/po/sr@latin/kwin.po

Source group: `group-011174-bc2b42428774`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/sr@latin/kwin.po`

### Purpose
Serbian (Latin script, `sr@latin`) localization catalog for KWin UI/runtime strings.  
It maps English `msgid` strings from many KWin modules (core, Wayland/X11 backends, plugins, QML/UI forms, helpers) into localized `msgstr` text.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2017-12-03` (notably old vs current template date)
  - `Language: sr@latin`
  - `Plural-Forms: nplurals=4; ...` (Serbian plural rules; critical for `%1 second` pluralization)
  - `X-Text-Markup: kde4`, `X-Environment: kde`
- Uses `#, kde-format` and `msgctxt` heavily, meaning context-aware KDE i18n formatting.
- Contains:
  - Fully translated entries
  - Empty `msgstr ""` (untranslated)
  - `#, fuzzy` entries (needs translator review)
  - Obsolete entries at bottom (`#~`), retained as history.

### Dependencies
- Gettext PO tooling and KDE i18n extraction pipeline.
- Source references (`#: file.cpp:line`) tie entries to KWin code and UI `.ui/.qml/.kcfg` resources.
- Runtime depends on KWin/KF localization loader resolving this catalog for `sr@latin`.

### Integration role
- User-facing text layer for a broad feature surface:
  - Input/debug console
  - Window actions/menu commands
  - Wayland/X11 backend diagnostics
  - Plugins (overview, screencast, screenshot, zoom, translucency, etc.)
  - Config UIs and rule settings
- Acts as compatibility bridge between evolving KWin source strings and Serbian locale output.

### Risks
- **Localization drift:** template is recent (2026) but PO revision is 2017, so many new strings are untranslated/fuzzy.
- **UX inconsistency:** mixed translated/untranslated strings in one UI/session.
- **Semantic risk:** fuzzy/legacy carryovers may mistranslate newer concepts (e.g., input capture, tablet events, output management validation).
- **Formatting risk:** placeholders (`%1`, plural forms, technical terms like `V120`) must stay exact; translator mistakes can break runtime messages.

### Study notes
- Prioritize auditing `msgstr ""` and `fuzzy` entries in critical paths:
  - Error dialogs, termination prompts, output/display config failures, security prompts.
- Validate pluralized entries against Serbian 4-form rules.
- Check terminology consistency for:
  - “Window/desktop/screen/output”
  - “Fullscreen”, “Quick Tile”, “Input Capture”, “Wayland/Xwayland”
- Re-run PO QA (`msgfmt --check`, KDE l10n checks) after updates.

