# Research: sources/desktop/kwin/po/ro/kwin.po

Source group: `group-011129-8dca3d67c71d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ro/kwin.po`

- **Purpose**: Romanian (`Language: ro`) gettext catalog for KWin UI/runtime strings, errors, shortcuts, plugin settings, and debug text across core WM, Wayland/X11 backends, effects plugins, and helper dialogs.
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version: kwin`, `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2026-04-13`, translator/team fields.
  - Plural logic is explicitly configured: `nplurals=3` with Romanian plural formula.
  - Heavy `msgctxt` usage disambiguates identical English strings by UI role (buttons, labels, gestures, actions, etc.).
  - Positional placeholders `%1`, `%2`, `%3` are widely used and must be preserved.
  - Contains active entries, `#, fuzzy` entries, and obsolete history entries (`#~ ...`) from prior releases.
- **Dependencies**:
  - Generated/consumed by KDE i18n tooling (gettext PO workflow, Lokalize marker `X-Generator`).
  - Bound to source references in KWin C++/QML/UI/KCFG files (`debug_console.cpp`, `main_wayland.cpp`, plugin UIs, rules settings, etc.).
- **Integration role**:
  - Provides runtime localization for Romanian sessions; missing/fuzzy translations fall back to source language at runtime.
  - Acts as a coverage map for KWin feature surface (input, display config, screencast, virtual desktops, window actions, effects).
- **Risks / quality hotspots**:
  - Several entries are still untranslated (`msgstr ""`) or fuzzy (notably newer EIS remote-control prompts, some output/workspace labels).
  - Placeholder integrity risk (`%1`/`%2`) across long explanatory strings.
  - Terminology consistency risk across similar domains (`input`/`pointer`/`window` actions).
  - At least one likely semantic error in snippet: `“The Meta key is now active.”` translated as `“Tasta Alt este acum activă.”`.
- **Study notes**:
  - Prioritize review of `fuzzy` + empty `msgstr` entries first (user-visible regressions).
  - Run placeholder/format validation checks before release.
  - Cross-check keybinding/action terminology with KDE Romanian glossary to keep command labels consistent across plugins and core menus.


