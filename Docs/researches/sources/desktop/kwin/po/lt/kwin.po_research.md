# Research: sources/desktop/kwin/po/lt/kwin.po

Source group: `group-011072-006be528435f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/lt/kwin.po`

- **Purpose**: Lithuanian (`lt`) gettext catalog for KWin UI/runtime strings. It localizes user-visible text across window management, Wayland/X11 backends, debug tools, plugins, dialogs, and KCM/config UIs.
- **Important symbols/configuration**: PO header metadata (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team), `Plural-Forms` for Lithuanian (`nplurals=4`), `msgctxt` for disambiguation, `%1`-style placeholders, and KDE/KUIT-marked strings (`kde-format`, `kde-kuit-format`).
- **Dependencies**: Depends on KDE i18n/gettext toolchain and runtime loading of locale catalogs. Source references point to C++/QML/UI/KConfig files (e.g., `debug_console.cpp`, `main_wayland.cpp`, plugin `*.ui`/`*.qml`, `rulesettings.kcfg`), showing extraction from many subsystems.
- **Integration role**: Acts as a cross-cutting localization layer for KWin internals and UX. It does not implement behavior, but directly affects clarity, warnings, prompts, accessibility notices, shortcuts text, and configuration labels seen by Lithuanian users.
- **Risks**: Placeholder/tag mismatch (`%1`, XML-like KUIT tags) can break rendering or meaning; terminology inconsistency across repeated concepts (e.g., fullscreen, switcher, output) can confuse users; stale/fuzzy/obsolete entries (`#~`, `#, fuzzy`) indicate drift from upstream strings; translation accuracy in high-impact prompts (terminate app, output management errors) is critical.
- **Study notes**:  
  Use this file mainly as a UX/localization contract, not logic. For quality checks, validate with gettext tooling (`msgfmt --check`) and review changed `msgid` blocks against current POT. Pay special attention to plural forms, context-sensitive duplicates, and safety-critical prompts (kill dialog, fullscreen/border warnings, output config errors).

