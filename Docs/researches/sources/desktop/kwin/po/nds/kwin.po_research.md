# Research: sources/desktop/kwin/po/nds/kwin.po

Source group: `group-011087-a8bf5344f8d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/nds/kwin.po`

### Purpose
Low Saxon (`nds`) gettext catalog for KWin UI/UX strings. It localizes runtime messages, action labels, plugin/KCM UI text, CLI/help text, and error diagnostics pulled from many KWin subsystems.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `Language: nds`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2014-08-21` (very old relative to POT)
- Uses standard gettext fields:
  - `msgid` source English string
  - `msgstr` Low Saxon translation
  - `msgctxt` disambiguation context (critical for identical English terms in different UI roles)
  - `#, fuzzy` marks potentially outdated/uncertain translations
- Includes many empty `msgstr ""` entries indicating untranslated new strings.

### Dependencies
- KDE i18n pipeline (gettext + KDE extraction tooling such as `kde-format` annotations).
- KWin source references (`#: path:line`) across Wayland/X11 backends, debug console, effects/plugins, QML, KCM UIs, rules KCFG, user actions, etc.
- Runtime loading depends on locale selection and compiled translation catalogs.

### Integration role
- Acts as the localization layer between KWin code/UI resources and Low Saxon users.
- Aggregates strings from C++ (`i18n`), `.ui`, `.qml`, and `.kcfg` sources into one locale catalog.
- Affects user-visible text quality in:
  - compositor/input/output diagnostics,
  - window management actions/shortcuts,
  - effect/plugin configuration panels,
  - session/logout/kill dialogs,
  - accessibility and screencast/screenshot prompts.

### Risks
- **Staleness risk:** `PO-Revision-Date` (2014) vs 2026 POT strongly suggests drift.
- **Coverage risk:** many untranslated entries lead to English fallback and mixed-language UX.
- **Semantic risk:** fuzzy entries and reused legacy translations may mismatch updated meanings.
- **Context risk:** incorrect/missing `msgctxt` handling can produce wrong translations for overloaded terms (e.g., button names, actions).
- **Operational risk:** diagnostic/error strings not translated can reduce supportability for nds users.

### Study notes
- Prioritize auditing:
  1. Empty `msgstr` entries for high-frequency UI/actions.
  2. `#, fuzzy` entries for behavior-critical prompts (fullscreen/border warnings, kill dialogs, permissions).
  3. Newly added modern features (Wayland, PipeWire, EIS remote control, tiles editor, output management errors).
- Verify plural handling correctness for `%1 second(s)` and similar patterns.
- Cross-check old translated terms for consistency with current KDE terminology (desktop/window/action vocabulary).

