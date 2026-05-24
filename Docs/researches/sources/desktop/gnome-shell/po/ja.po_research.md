# Research: sources/desktop/gnome-shell/po/ja.po

Source group: `group-010272-f65f44a22e62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/ja.po`

### Purpose
Japanese gettext catalog for GNOME Shell and related subprojects (extensions app/tool, gvc), mapping English UI/error/help strings (`msgid`) to Japanese (`msgstr`) for runtime localization.

### Important symbols / configuration
- Header metadata defines catalog identity and workflow:
  - `Project-Id-Version: gnome-shell main`
  - `POT-Creation-Date: 2026-03-20`
  - `PO-Revision-Date: 2026-03-20`
  - `Language: ja`
  - `Plural-Forms: nplurals=1; plural=0;` (Japanese single plural form)
- Translation structures used:
  - `msgctxt` for disambiguation (same English text in different UI contexts)
  - plural blocks: `msgid` + `msgid_plural` + `msgstr[0]`
  - format-marked entries (`javascript-format`, `c-format`, `no-c-format`)
- Source references (`#:`) tie strings back to XML schemas, JS UI files, C sources, and subprojects.
- Contains active strings and obsolete history entries (`#~ ...`) for removed/legacy messages.
- Translator comments show intentional non-translation decisions (for example keeping `Screenshots`, `Screencasts`, filename patterns in English).

### Dependencies
- GNU gettext toolchain (`po`/`pot` merge, msgfmt validation).
- GNOME Shell i18n extraction from:
  - GSettings schema XML
  - GNOME Shell JS UI modules
  - C components (`src/*.c`)
  - subprojects (`extensions-app`, `extensions-tool`, `gvc`).
- Runtime locale loading in GNOME session for Japanese users.

### Integration role
- User-facing localization layer for almost all shell surfaces: login/auth dialogs, quick settings, network, accessibility, screenshots/screencasts, power/session dialogs, extension management UI/CLI.
- Also localizes extensions CLI help/options/errors, so this file affects both GUI and terminal-facing UX in Japanese.

### Risks / maintenance concerns
- Placeholder integrity risk: `%s`, `%d`, `%H:%M`, `%OB`, `%V`, etc. must stay format-compatible.
- Context drift risk: same English tokens across contexts can regress if `msgctxt` handling is missed.
- Terminology consistency risk across large domains (network/auth/power/accessibility/extensions).
- Keyboard mnemonic conflicts (`_Cancel`, `_Remove`, etc.) can appear after translation.
- Obsolete (`#~`) and fuzzy-like legacy blocks can hide stale wording if not pruned/reviewed.
- Intentional English tokens (folder/file naming) must remain synchronized with upstream behavior expectations.

### Study notes
- High-value QA targets:
  - format-heavy date/time strings and pluralized notifications
  - security/authentication prompts (polkit/network/login) where wording clarity matters
  - extensions-tool command help/options (many argument labels and errors)
- Cross-check schema key descriptions for precise admin-facing meaning (extension enable/disable precedence, session/login behavior).
- Validate that preserved English literals (`Screenshots`, `Screencasts`, filename templates) are deliberate and consistently applied.

