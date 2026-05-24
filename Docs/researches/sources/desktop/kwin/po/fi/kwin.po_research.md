# Research: sources/desktop/kwin/po/fi/kwin.po

Source group: `group-011010-3bdfc1eab1ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/fi/kwin.po`

### Purpose
Finnish localization catalog for KWin (KDE window manager/compositor). It maps upstream English UI/runtime strings (`msgid`) to Finnish (`msgstr`) across core KWin, Wayland/X11 backends, plugins, helper tools, and UI forms.

### Important symbols and configuration
- PO metadata header:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-01-05`
  - `Language: fi`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 25.04.0`
- Localization structure:
  - `msgctxt` used heavily to disambiguate identical English strings.
  - Source references (`#: file:line`) tie entries to exact C++/QML/UI/KCFG locations.
  - `#, fuzzy` flags indicate translations needing review.
  - Translator comments (`TARKISTA`) mark terminology uncertainty.
- Coverage includes:
  - Runtime notifications/errors (`iccprofile`, `outputmanagement_v2`, `screencast`, `xwayland`).
  - Input/debug labels (`debug_console`).
  - KCM/plugin settings (`*.ui`, QML, config modules).
  - Window actions/shortcuts (`useractions.cpp`, `virtualdesktops.cpp`).

### Dependencies
- GNU gettext PO tooling and KDE i18n pipeline.
- KWin source string extraction (POT generation) from C++, QML, `.ui`, `.kcfg`.
- KDE formatting/context systems (`kde-format`, `kde-kuit-format`, accelerator markers like `&`).

### Integration role
This file is the Finnish language layer consumed at build/package/runtime for KWin UI text. It directly affects user-visible labels, dialogs, warnings, action names, shortcut menus, and plugin configuration text in Finnish locales.

### Risks
- **Staleness drift:** POT date is newer than PO revision; new/changed source strings may be untranslated or outdated.
- **Fuzzy/untranslated entries:** multiple `#, fuzzy` and empty `msgstr ""` entries can degrade UX or fall back to English.
- **Placeholder/markup safety:** `%1`, `%2`, HTML/KUIT tags, and accelerator `&` must stay structurally correct.
- **Terminology consistency:** comments show unresolved terms (e.g., “input”, tablet terms, “strip”, action phrasing), risking inconsistent UI wording.
- **Action ambiguity:** closely related window-management verbs (move/switch/tile/restore) are numerous and easy to mistranslate semantically.

### Study notes
- Prioritize review of all `fuzzy` entries and empty `msgstr`.
- Audit entries with translator `TARKISTA` comments for domain-accurate terminology.
- Validate placeholders and markup parity (`%n`, `%1`, `<para>`, `<application>`, etc.).
- Re-check keyboard accelerators for collisions in Finnish menus/dialogs.
- Because this file spans many subsystems, changes here can reveal upstream feature additions (e.g., remote input control prompts, screenshot/capture privacy options, output-management validation messages).

