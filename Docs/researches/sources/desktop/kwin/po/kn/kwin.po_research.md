# Research: sources/desktop/kwin/po/kn/kwin.po

Source group: `group-011067-2fbc17214239`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/kn/kwin.po`

- **Purpose**
  - Kannada (`kn`) gettext catalog for KWin UI/runtime strings.
  - Localizes messages from core compositor, Wayland/X11 backends, debug console, plugins, window actions, and rules UI/config labels.

- **Important symbols / configuration**
  - Header metadata shows major drift: `POT-Creation-Date: 2026-05-22` vs `PO-Revision-Date: 2011-07-11`.
  - `Plural-Forms: nplurals=2; plural=n != 1;` controls plural selection for Kannada translations.
  - Uses `msgctxt` heavily to disambiguate identical text by context (mouse buttons, actions, placeholders, etc.).
  - Contains many `#, fuzzy` entries and many empty `msgstr ""` (untranslated).
  - Preserves parameterized and formatted strings (`%1`, KUIT markup, multiline prompts), plus obsolete history entries via `#~`.

- **Dependencies**
  - Standard GNU gettext PO workflow plus KDE i18n extraction (`kde-format`, `kde-kuit-format` markers).
  - Tight coupling to upstream source message IDs and contexts from many KWin modules (`main_wayland.cpp`, `debug_console.cpp`, plugins, `.ui`, `.kcfg`, QML).

- **Integration role**
  - Loaded by KDE/KWin localization stack at runtime to render Kannada UI text across compositor dialogs, effects settings, shortcuts/actions, diagnostics, and safety/security prompts.
  - Acts as the translation interface layer between evolving KWin source strings and user-visible Kannada output.

- **Risks**
  - **High staleness risk:** old revision date with very new POT date implies large untranslated/backlog surface.
  - **Semantic regression risk:** fuzzy entries include likely context-mismatched legacy translations (e.g., directional/button labels inherited from unrelated older strings).
  - **Safety/UX risk:** untranslated or incorrect strings in kill dialogs, permission prompts, fullscreen/border warnings, and output-management errors can reduce user clarity.
  - **Formatting risk:** `%1` placeholders, HTML/KUIT tags, and plural forms can break if mistranslated or reordered incorrectly.

- **Study notes**
  - Prioritize QA for: Wayland/Xwayland startup/errors, input capture permission prompts, kill/termination dialogs, screenshot/screencast strings, and window-management actions.
  - Review all `fuzzy` and empty entries first; then validate context-sensitive duplicates (`Left/Right`, `Switch`, `Default`, etc.).
  - Verify placeholder/tag integrity (`%1`, `<application>`, `<para>`, etc.) and plural behavior before merge.

