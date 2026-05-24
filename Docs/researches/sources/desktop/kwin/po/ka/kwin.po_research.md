# Research: sources/desktop/kwin/po/ka/kwin.po

Source group: `group-011061-e7d161125336`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ka/kwin.po`

### Purpose
Georgian (`ka`) localization catalog for KWin. It maps upstream English `msgid` strings to Georgian `msgstr` across core compositor messages, debug console labels, CLI/help text, plugin UI text, window actions, and error reporting.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-05-20`
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Context-aware entries (`msgctxt`) are heavily used to disambiguate identical English words (e.g., mouse button names, action buttons, KRunner keywords).
- Parameterized strings use placeholders like `%1`, `%2`, `%3`; these appear in runtime-critical messages (output management errors, window actions, process metadata).
- Pluralized entries use `msgid`/`msgid_plural` with two Georgian plural forms.

### Dependencies
- GNU gettext PO toolchain and KDE i18n extraction/merge workflow.
- KWin source references embedded via `#:` comments (e.g., `debug_console.cpp`, `main_wayland.cpp`, plugin QML/UI/KCFG files).
- Runtime formatting contracts from Qt/KF i18n (`kde-format`, `kde-kuit-format`).

### Integration role
- Provides user-facing Georgian text for:
  - compositor/runtime diagnostics (Wayland/X11, PipeWire, ICC profiles),
  - input/debug tooling,
  - plugin configuration UIs,
  - window management actions/shortcuts,
  - session/logout and crash/failure paths.
- Acts as a cross-module localization layer tied to many KWin subsystems through extracted source keys.

### Risks
- Placeholder integrity risk: reordered/omitted `%n` tokens would break message formatting.
- Terminology consistency risk across large mixed domains (graphics, input, window rules, accessibility).
- Some entries appear linguistically inconsistent or potentially mistranslated (including a few untranslated English fragments), which can reduce UX clarity in warning/error flows.
- High churn surface: broad source coverage means upstream key changes can easily create stale/fuzzy/missing translations.

### Study notes
- Prioritize QA on safety-critical prompts (terminate app, fullscreen/border warnings, permission dialogs) and technical error messages (output config, PipeWire, ICC).
- Run placeholder/plural validation checks during updates.
- Review context-specific duplicates (`Left/Right`, `Close`, `Default`, etc.) to ensure `msgctxt`-aligned translations stay semantically correct.
- Track this file against future POT updates; revision date is close to POT date, suggesting active maintenance but frequent sync needs.

