# Research: sources/desktop/kwin/po/gl/kwin.po

Source group: `group-011022-4d4fbdb24418`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/gl/kwin.po`

### Purpose
Galician (`gl`) localization catalog for KWin UI, diagnostics, plugin settings, shortcuts, and runtime error messages. It maps upstream `msgid` strings from KWin C++/QML/UI/KCFG sources to `msgstr` translations used when KDE runs in Galician.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2025-06-19`
  - `X-Generator: Lokalize 25.04.2`
- Context-sensitive keys via `msgctxt` are heavily used (critical for disambiguation, e.g. mouse buttons, actions, labels).
- Format markers:
  - `#, kde-format` (KDE i18n formatting expectations)
  - `#, fuzzy` (translation needs review)
- Obsolete entries retained as `#~` comments for history/backward reference.

### Dependencies
- GNU gettext PO toolchain (`msgfmt`, merge/update workflows).
- KDE i18n extraction/lookup (`ki18n`, ECM translation install rules).
- Source references span many KWin modules (`debug_console.cpp`, `main_wayland.cpp`, plugins, `rulesettings.kcfg`, QML/UI files), so catalog quality depends on upstream string churn.

### Integration role
This file is the Galician language layer for KWin at runtime:
- Powers translated UI text in window management menus, effect settings, input/debug consoles, and error dialogs.
- Covers both desktop UX and lower-level compositor/session messages (Wayland/X11, PipeWire, ICC profile errors, output management).
- Participates in release localization completeness checks and packaging of KDE language resources.

### Risks / quality concerns
- `POT` is newer than `PO` revision date, so untranslated drift is likely.
- Multiple `fuzzy` entries and some empty `msgstr` indicate partial updates (e.g., newly added strings).
- Placeholder-sensitive strings (`%1`, `%2`, markup, shortcuts) can break UX if mistranslated or reordered incorrectly.
- A few translations appear potentially inconsistent/typo-prone (example pattern: numbering mismatch like “Extra Button 21” rendered as “adicional 1”), worth QA validation.
- Security/permission prompts (remote control/input capture) require precise wording; mistranslation can alter user trust decisions.

### Study notes
- Prioritize review of `fuzzy` and empty translations first; they are highest regression risk.
- Validate all strings with format args and markup (`kde-kuit-format`, `%n`, `%1`...) using automated checks plus runtime spot tests.
- Focus QA on newly introduced domains: EIS remote-control prompts, output-management validation errors, screenshot/recording privacy actions.
- Keep terminology consistency across related surfaces (`window`, `desktop`, `output`, `screen`, `fullscreen`, `tile`, `shortcut`).

