# Research: sources/desktop/kwin/po/el/kwin.po

Source group: `group-010992-30a2935f7658`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/el/kwin.po`

### Purpose
Greek (`Language: el`) localization catalog for KWin UI, actions, errors, plugin settings, debug console labels, and Wayland/X11 runtime messages. It maps upstream `msgid` strings to Greek `msgstr` values for runtime i18n.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2024-09-19`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 24.08.1`
- `#, kde-format`: string uses KDE formatting rules; placeholders like `%1` must remain intact.
- `msgctxt`: disambiguates identical English strings by context (critical for correct Greek rendering).
- `#, fuzzy`: translation needs review/confirmation.
- Empty `msgstr ""` entries: untranslated strings (will typically fall back to source language).

### Dependencies
- Gettext PO toolchain and KDE i18n/KI18n runtime loading.
- Source string extraction from many KWin modules (`*.cpp`, `*.qml`, `*.ui`, `*.kcfg`), shown via `#:` references.
- Translator workflow tooling (Lokalize), plus KDE translation QA/review process.

### Integration Role
- Central Greek language resource spanning core compositor, input/debug tooling, effects/plugins, rules, session/window actions, and error handling.
- Acts as the localization boundary between C++/QML/UI definitions and end-user text shown in KWin.

### Risks
- **Coverage gaps:** many new/technical messages are untranslated (e.g., ICC profile, PipeWire, output management errors), causing mixed Greek/English UX.
- **Fuzzy entries:** multiple strings are flagged fuzzy, indicating potentially stale translations after source changes.
- **Terminology drift/inconsistency:** examples visible in snippet (e.g., some labels appear context-mismatched like `"Light" -> "Δεξί"` and `"All" -> "Alt"`), suggesting QA issues.
- **Placeholder/tag safety:** `%1`, KUIT/XML-like tags, and technical terms (`V120`) must be preserved exactly; mistakes can break formatting or semantics.
- **Large obsolete tail (`#~`)** increases maintenance noise and can hide regressions during review.

### Study Notes
- Prioritize QA pass on:
  1. `fuzzy` entries
  2. empty `msgstr`
  3. suspicious high-impact UI labels/actions.
- Verify technical/system messages first (Wayland/output/screencast/ICC), since mistranslation there affects diagnostics and support.
- Keep consistency for key terms across modules (window, desktop, screen, input, fullscreen, tile, layout).
- Use source references (`#:`) to confirm runtime context before editing ambiguous short strings.

