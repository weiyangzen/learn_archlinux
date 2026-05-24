# Research: sources/desktop/gnome-control-center/po/tr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/tr.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/tr.po/chunk-0b3c665150e8-00001-of-00002_research.md` |
| 2 | 262144-329215 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/tr.po/chunk-0b3c665150e8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0b3c665150e8-00001-of-00002`

## `sources/desktop/gnome-control-center/po/tr.po` (chunk `0b3c665150e8-00001-of-00002`)

### Purpose
Turkish localization catalog for GNOME Control Center (Settings).  
This chunk covers a large cross-panel UI surface (Apps, Background, Bluetooth, Color, Display, Keyboard, Mouse, Network, Notifications, Online Accounts, Power, Printers, Privacy/Security, Search, Sharing, Sound, System, Users, etc.).

### Important symbols and configuration
- Standard GNU gettext PO structure:
  - Header `msgid "" / msgstr ""` with metadata.
  - Many `msgid`/`msgstr` translation pairs.
  - Source references (`#:`) tie strings to `.c`, `.blp`, `.ui`, `.desktop.in`, XML keybinding files.
- Key header settings:
  - `Language: tr`
  - `Plural-Forms: nplurals=1; plural=0;` (Turkish uses a single plural form in gettext)
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-26`
- Format-sensitive markers present:
  - `#, c-format` entries (`%s`, `%d`, `%u`, `%.2lf`, positional `%1$s`)
  - `msgctxt` disambiguation (e.g., keybinding/security/device-state contexts)
  - Mnemonic markers (`_`), markup (`<b>`, `<a href>`, HTML entities), newline-preserving messages.
- Translator notes include constraints like:
  - search keyword strings must keep semicolon format/end delimiter;
  - do-not-translate guidance for placeholders/markup.

### Dependencies
- GNOME Control Center source string extraction pipeline (gettext tooling).
- UI/resource files referenced in comments (`.blp`, `.ui`, `.desktop.in`, C sources, XML keybinding definitions).
- Runtime integration with GNOME Shell/Settings panels and service backends (e.g., NetworkManager, boltd, realmd, fingerprint stack), indirectly via translated UX strings.

### Integration role
This file is the Turkish language layer for user-visible settings text. It maps upstream English identifiers to localized strings used across dialogs, toggles, errors, policy prompts, and search keywords.

### Risks
- Placeholder/markup drift can break runtime formatting or UI rendering.
- Mnemonic collisions (`_`) may reduce keyboard accessibility.
- Search keyword formatting errors (semicolon rules) can break discoverability.
- Security/privacy wording inaccuracies can mislead users in sensitive flows.
- Inconsistent terminology across panels may create UX confusion.
- Chunk ends mid-entry, so completeness and later-file consistency cannot be assessed here.

### Study notes
- Treat this as a high-impact UX/safety artifact: validate `c-format`, `msgctxt`, and accelerator behavior first.
- Prioritize consistency audits for repeated concepts (permissions, lock/unlock, network/security states).
- Run `msgfmt --check` and UI smoke tests after edits; this chunk shows many format-critical strings.

### Chunk 2: `chunk-0b3c665150e8-00002-of-00002`

## Chunk Notes — `sources/desktop/gnome-control-center/po/tr.po` (bytes `262144-329215`)

### Purpose
This chunk is Turkish localization data for GNOME Control Center, covering multiple panels:
- `users` (account/password/fingerprint/admin/parental controls)
- `universal-access` (seeing/hearing/typing/zoom a11y features)
- `wacom` (tablet/stylus/button mapping/calibration)
- `wellbeing` (screen time, limits, breaks)
- `wwan` (mobile network/SIM/APN/mode/lock)
- `shell` (app metadata, CLI options, window/menu/shortcuts)
- `gvc` audio device count/system sounds

It maps `msgid` source strings to Turkish `msgstr` values, with source references to `.blp`, `.c`, `.desktop.in`, `.policy`, `.gschema`, etc.

### Important Symbols / Config Patterns
- Placeholder-sensitive entries: `%s`, `%d`, `%u`, `%ld`, ordered placeholders like `%1$u`.
- Pluralization blocks: `msgid` + `msgid_plural` + `msgstr[0]` (Turkish plural rule behavior handled at PO header level, not shown in this chunk).
- Context disambiguation via `msgctxt`:
  - `"Password mode"`, `"cursor size"`, `"shortcuts dialog"`, `"Network mode"`, weekday labels, etc.
- Translator-rule comments that are operationally important:
  - Search keywords in `.desktop.in` must keep semicolons and end with `;`.
- Obsolete translations present (`#~`), indicating historical strings retained for reference.

### Dependencies and Integration Role
- Depends on GNU gettext localization pipeline (`po` compilation into runtime catalogs).
- Integrates directly with GNOME Control Center UI text rendering; each `#:` reference ties to UI definitions (`.blp`) and logic (`.c`).
- Acts as the Turkish language layer for user-facing settings, errors, warnings, accessibility text, and policy/help metadata.

### Risks / Quality Concerns
- High regression risk from placeholder mismatch or corruption (`%` tokens, plural forms, positional args).
- Search-term strings are fragile; breaking semicolon format can harm settings search indexing.
- Domain terminology consistency risk across panels (e.g., “Screen Time” vs “Ekran Süresi/Ekran Zamanı” both appear).
- A likely translation inconsistency appears in WWAN modes:
  - `msgid "4G, 5G (Preferred)"` → `msgstr "3G, 5G (Yeğlenen)"` (looks incorrect vs source).
- Minor typo-quality issues appear (example: wording like `kurumuzunun` in one password-policy message).

### Study Notes
- Treat this file as cross-panel UX contract text, not just translation content.
- When auditing/editing, prioritize:
  1. Placeholder integrity
  2. `msgctxt` correctness
  3. Plural behavior
  4. Search keyword formatting rules
  5. Terminology consistency across related panels
- WWAN and security/auth strings merit extra review because user error handling clarity is critical.
