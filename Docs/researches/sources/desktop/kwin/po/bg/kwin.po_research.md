# Research: sources/desktop/kwin/po/bg/kwin.po

Source group: `group-010958-418f0b13c07c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/bg/kwin.po`

- **Purpose:** Bulgarian (`Language: bg`) GNU gettext catalog for KWin; localizes runtime UI, error messages, shortcuts, plugin settings, dialogs, and CLI/help text across core compositor, Wayland/X11 backends, debug tools, and effects.
- **Important symbols/configuration:**  
  - PO header metadata: `Project-Id-Version: kwin`, `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2026-04-03`, `X-Generator: Lokalize 26.03.70`.  
  - Plurals: `Plural-Forms: nplurals=2; plural=n != 1;` (critical for `%1 second`/`%1 seconds` etc.).  
  - `msgctxt` is heavily used to disambiguate identical English strings (buttons, actions, placeholders).  
  - Source references (`#: path:line`) map each string to concrete KWin modules.  
  - Contains `#, fuzzy` entries and `#~` obsolete entries, indicating partial/outdated translation state.
- **Dependencies:**  
  - GNU gettext PO toolchain and KDE i18n pipeline (KI18n extraction/lookup).  
  - KWin source keys must stay stable (`msgid`, placeholders like `%1`, KUIT/XML markup, newline structure).  
  - Qt/KDE UI forms (`.ui`, QML, C++ i18n calls) consume these strings at runtime.
- **Integration role:**  
  - Ships as the Bulgarian locale layer for KWin and many bundled plugins (`overview`, `windowview`, `screencast`, `tileseditor`, `translucency`, etc.).  
  - Covers both user-facing UX and diagnostic/support paths (debug console, ICC profile errors, output-management validation, crash/restart notices).
- **Risks/quality concerns:**  
  - Several new strings appear untranslated (`msgstr ""`) or fuzzy (notably EIS “Remote Control” permission prompts, display labels, “Built-in Screen”, ABM validation message, “Hide from Screenshots and Screen Recordings” related text).  
  - Placeholder/markup safety is high-risk: `%1`, HTML/KUIT tags, and multiline prompts must remain structurally exact.  
  - Terminology consistency risk across a very large catalog (e.g., “Control/Ctrl”, “desktop/window/screen”, action labels).  
  - Security/consent text (remote input control) being untranslated can degrade user trust/comprehension.
- **Study notes:**  
  - This file is a good map of KWin feature surface area; scanning references quickly reveals subsystem boundaries and newly added functionality.  
  - Prioritize review of `fuzzy` and empty `msgstr` entries first, then run locale QA for plural forms, accelerator markers (`&`), and action-context correctness.

