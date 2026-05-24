# Research: sources/desktop/kwin/po/mr/kwin.po

Source group: `group-011082-b6fdcc8d222e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/mr/kwin.po`

**Purpose**
- Marathi (`mr`) gettext catalog for KWin UI/CLI/runtime strings.
- Maps upstream English `msgid` values to Marathi `msgstr` for compositor core, window management actions, effects/plugins, debug console, Wayland/X11 paths, and helper dialogs.

**Important symbols/configuration**
- Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date: 2026-05-22`, `PO-Revision-Date: 2013-02-24`, translator metadata, charset UTF-8.
- `Plural-Forms: nplurals=2; plural=(n!=1);` controls plural selection.
- Uses:
  - `msgctxt` for disambiguation (same text, different meaning).
  - `#, fuzzy` markers indicating uncertain/outdated translations.
  - `#~` obsolete entries retained from older templates.
  - Source refs like `file.cpp:line`, `.ui`, `.qml`, `.kcfg` showing extraction origin.
- Many recent strings have empty `msgstr` (untranslated), especially newer Wayland/security/debug/output-management text.

**Dependencies**
- GNU gettext PO workflow and KDE i18n tooling (e.g., Lokalize metadata in header).
- KWin string extraction from C++/Qt UI/QML/KConfig sources.
- Runtime locale loading through KDE/Qt translation infrastructure.

**Integration role**
- Provides localized text for:
  - Window operations and shortcuts.
  - Plugin settings/effect labels.
  - Error/warning prompts (ICC profiles, PipeWire/screencast, output config).
  - Security-sensitive prompts (input capture permissions, app-not-responding termination dialogs).
- Falls back to English where Marathi `msgstr` is empty or obsolete.

**Risks**
- **Staleness mismatch**: template is current (2026), translation revision is old (2013), so coverage is incomplete.
- **Fuzzy carryover risk**: some fuzzy entries clearly inherited wrong prior meaning (e.g., “Finger count” previously mapped to unrelated “Ring Count” text).
- **Placeholder correctness risk**: strings with `%1`, `%2`, markup, and shortcut tokens must remain structurally correct when translated.
- **UX/security clarity risk**: untranslated or poorly translated permission/termination messages can reduce user comprehension.

**Study notes**
- Prioritize untranslated high-impact domains first:
  1. Security/consent flows (`Remote Control`, allow/deny input capture).
  2. Session/output failure messages (Wayland output management, screencast/PipeWire).
  3. Window action commands and shortcuts users invoke frequently.
- Review all `#, fuzzy` entries before accepting.
- Validate plural and placeholder handling in translated entries with runtime checks in `mr` locale.
- Trim or review obsolete `#~` entries only after syncing with current POT workflow.

