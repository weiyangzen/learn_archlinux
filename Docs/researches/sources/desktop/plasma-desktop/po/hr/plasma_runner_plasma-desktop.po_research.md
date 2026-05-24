# Research: sources/desktop/plasma-desktop/po/hr/plasma_runner_plasma-desktop.po

Source group: `group-012078-dcd99db132d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/hr/plasma_runner_plasma-desktop.po`

### Purpose
Croatian (`hr`) localization catalog for the `plasma_runner_plasma-desktop` KRunner plugin strings. It maps runner keywords, action labels, and help text from source (`plasma-desktop-runner.cpp`) into Croatian for UI/runtime i18n.

### Important Symbols / Configuration
- PO header metadata:
  - `Language: hr`, `Plural-Forms: nplurals=3; ...` (Croatian plural logic).
  - `POT-Creation-Date: 2025-11-17` vs very old `PO-Revision-Date: 2009-08-28` (staleness signal).
  - `X-Generator: Lokalize 1.0`, KDE-specific markers (`X-Environment`, `X-Text-Markup`).
- Translation units include:
  - KRunner keyword contexts: `"desktop console"`, `"wm console"`, and `:q:` parameterized forms.
  - Descriptions for opening Plasma desktop and KWin interactive consoles.
  - Action titles: `"Open Plasma desktop interactive console"`, `"Open KWin interactive console"`.
- Flags:
  - Multiple `#, fuzzy` entries indicate uncertain/outdated translations needing review.

### Dependencies
- GNU gettext PO toolchain.
- KDE localization workflow (Lokalize, `kde-format`, context-aware `msgctxt` handling).
- Upstream source string IDs from `plasma-desktop-runner.cpp` must remain stable for correct lookup.

### Integration Role
This file is part of Plasma Desktop’s translation set; at build/package/runtime, gettext lookup uses these mappings to present Croatian text in KRunner results and help text for console-related runner commands.

### Risks
- `fuzzy` entries can ship with semantically wrong text (notably KWin vs Plasma wording appears reused).
- Old revision date suggests untranslated/new strings may lag behind source evolution.
- Keyword translations can affect discoverability/usability of runner commands for Croatian users.
- If context (`msgctxt`) changes upstream, existing translations may no longer match.

### Study Notes
- Prioritize reviewing all `fuzzy` units, especially:
  - `"wm console"` and `"wm console :q:"`
  - KWin-specific description/action strings currently mirroring Plasma wording.
- Validate whether KRunner keywords should be translated or partially kept in English for consistency with docs/user habits.
- Compare with other up-to-date locale files to align terminology for “interactive console,” “KWin,” and script path phrasing.

