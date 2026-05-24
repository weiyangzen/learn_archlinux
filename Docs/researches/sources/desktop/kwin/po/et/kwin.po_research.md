# Research: sources/desktop/kwin/po/et/kwin.po

Source group: `group-011004-c62b4932ccf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/et/kwin.po`

**Purpose**
- Estonian (`Language: et`) gettext PO catalog for KWin UI/runtime strings.
- Localizes user-facing text across core compositor, input/debug tools, Wayland/X11 backends, plugins, KCM/config UIs, window rules, and helper dialogs.

**Important symbols/configuration**
- Header metadata drives translation behavior:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2022-11-14` (translation lag vs template date)
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Uses KDE/gettext markers:
  - `#, kde-format` (KDE i18n formatting rules)
  - `msgctxt` for disambiguation
  - `%1`, `%2`, `%3` placeholders that must be preserved
  - `&` accelerator markers and ellipsis style (`…`)
- Contains active entries plus many `#, fuzzy` and obsolete (`#~`) historical strings.

**Dependencies**
- Consumed by KDE i18n/gettext runtime (KLocalizedString pipeline).
- Tightly coupled to source references (`*.cpp`, `*.qml`, `*.ui`, `*.kcfg`) where msgids originate.
- Maintained with localization tooling (e.g., Lokalize; header shows `X-Generator: Lokalize 22.08.3`).

**Integration role**
- Provides locale layer for a large cross-module surface:
  - Core/session/error messaging (compositor reset, ICC, output management).
  - Input/debug console terminology (pointer/keyboard/tablet gestures).
  - Plugin UX (overview, screencast, screenshot, zoom, tiles, night light, etc.).
  - Window actions/shortcuts/rules and helper dialogs (kill/freeze/fullscreen warnings).
- Missing translations fall back to source language at runtime, affecting consistency.

**Risks**
- High untranslated volume (many empty `msgstr ""`) implies mixed-language UI in Estonian sessions.
- Stale PO revision against newer POT likely misses newer features/wording.
- `fuzzy` entries may be semantically outdated if not reviewed.
- Placeholder/accelerator mistakes (`%n`, `%1`, `&`) can break formatting, shortcuts, or clarity.
- Safety/permission prompts (remote control/input capture/termination) require precise wording; mistranslation risk is high impact.

**Study notes**
- Prioritize review of:
  1. Empty `msgstr` entries for newly added Wayland/output/security/error paths.
  2. `fuzzy` entries in action labels/prompts.
  3. Placeholder and plural correctness (`msgfmt --check` equivalent validation).
  4. Consistency of key terms (Desktop/Overview/Grid View/Window/Screen/Output).
- Obsolete (`#~`) blocks are useful for terminology history but not active at runtime.

