# Research: sources/desktop/kwin/po/th/kwin.po

Source group: `group-011192-8bf487cf88fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/th/kwin.po`

**Purpose**
- Thai (`th`) gettext catalog for KWin UI/runtime strings.
- Localizes user-facing text across compositor core, debug tools, helpers, plugins, window actions, Wayland/X11 paths, and rule settings.

**Important symbols/configuration**
- Header metadata drives localization behavior:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2025-03-01`
  - `Plural-Forms: nplurals=1; plural=0;` (Thai single plural form)
  - `X-Generator: Lokalize 24.12.2`
- Uses `msgctxt` heavily to disambiguate identical English strings by UI context.
- Contains translator markers (`#, fuzzy`) and many empty `msgstr ""` entries (untranslated).
- Contains obsolete history entries prefixed with `#~` for removed/old source strings.

**Dependencies**
- Consumed by KDE i18n/gettext tooling at build/runtime.
- Bound to source references in KWin C++/QML/UI/KConfig files (e.g., `debug_console.cpp`, `main_wayland.cpp`, plugin config UIs, `rulesettings.kcfg`).
- Depends on stable `msgid`/`msgctxt`; source string churn invalidates existing translations.

**Integration role**
- Provides Thai text for dialogs, actions, errors, shortcuts, compositor diagnostics, and plugin configuration.
- Affects both interactive UX (menus/buttons/warnings) and troubleshooting output (debug console, failure messages).
- Acts as language-layer glue spanning many KWin subsystems in one catalog.

**Risks**
- Date mismatch (`POT` newer than `PO` revision) indicates catalog lag; likely missing new upstream strings.
- Many untranslated strings will fall back to English, producing mixed-language UX.
- `fuzzy` entries can be semantically wrong if accepted without review.
- Context-sensitive terms (input events, graphics/color pipeline, window-rule semantics) are easy to mistranslate and may mislead users.

**Study notes**
- Prioritize completion/review of high-impact areas: crash/errors, security prompts, window-management actions, and accessibility/input messages.
- Audit all `fuzzy` + empty `msgstr` first, then obsolete `#~` entries for cleanup relevance.
- Validate terminology consistency for repeated technical terms (e.g., “fullscreen”, “compositing”, “output”, “rule type”, “desktop/screen/activity”).

