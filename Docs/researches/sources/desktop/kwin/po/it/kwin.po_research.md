# Research: sources/desktop/kwin/po/it/kwin.po

Source group: `group-011049-5d85d09572dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/it/kwin.po`

**Purpose**
- Italian localization catalog for KWin (window manager/compositor), mapping English `msgid` strings to Italian `msgstr`.
- Covers runtime UI text across core compositor paths, Wayland/X11 backends, debug tools, plugins/effects, KCM/QML UIs, CLI/help text, and rules/settings metadata.

**Important Symbols / Configuration**
- PO header metadata is current and explicit:
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-05-14`
  - `Language: it`, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 26.04.1`
- Uses gettext/KDE markers:
  - `msgctxt` for disambiguation (critical for same English word in different UI contexts).
  - `#, kde-format` and `#, kde-kuit-format` (Qt/KUIT formatting and markup-sensitive strings).
  - `#, fuzzy` marks uncertain translations requiring review.
  - `#~` obsolete entries retained for history, not active at runtime.

**Dependencies**
- Generated from source references in C++/QML/UI/KConfig files (e.g., `debug_console.cpp`, `main_wayland.cpp`, plugin configs).
- Consumed by KDE i18n stack (gettext/KI18n) at runtime.
- Translator workflow depends on POT sync + Lokalize/gettext validation.

**Integration Role**
- Acts as a cross-cutting UX layer: almost every KWin subsystem contributes translatable strings, so this file is the Italian surface of system state, warnings, and user actions.
- Includes both user-facing critical dialogs (termination, permissions, security prompts) and diagnostic text (debug console, support info), so correctness affects both usability and supportability.

**Risks / Quality Findings (from provided content)**
- Semantic inversion risk present in switch-state strings:
  - `"Off" -> "Acceso"` and `"On" -> "Spento"` appear swapped.
- Some visible quality issues:
  - Typo/spacing issues (e.g., `sarannopersi`).
  - Potential mistranslation/typo like `"Tip di composizione"` (likely `"Tipo"`).
  - Height description line appears to say default *width* for height option.
- Fuzzy entries still present (e.g., `Pick Window…`, EIS prompt string), which can ship stale meaning.
- Technical/placeholder sensitivity:
  - Must preserve placeholders (`%1`, `%2`), XML-like KUIT tags (`<para>`, `<application>`), and accelerator markers (`&`), otherwise runtime formatting/hotkeys can break.

**Study Notes**
- Prioritize audit of:
  - `#, fuzzy` entries.
  - State/action antonym pairs (`On/Off`, enable/disable, allow/deny).
  - Strings with placeholders or markup.
- Run translation validation (`msgfmt --check`) and targeted terminology pass for consistency across plugins.
- Obsolete `#~` block is useful for migration context but should not be treated as active behavior.

