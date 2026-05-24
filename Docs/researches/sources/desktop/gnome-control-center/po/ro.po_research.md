# Research: sources/desktop/gnome-control-center/po/ro.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/ro.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ro.po/chunk-315a09e851a5-00001-of-00002_research.md` |
| 2 | 262144-331695 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/ro.po/chunk-315a09e851a5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-315a09e851a5-00001-of-00002`

## `sources/desktop/gnome-control-center/po/ro.po` (chunk `00001/00002`)

### Purpose
Romanian localization catalog for GNOME Control Center.  
This chunk contains the file header metadata plus a very large set of translated UI strings for many settings panels (Apps, Background, Bluetooth, Display, Keyboard, Network, Privacy, Power, Printers, Sound, System, Users, etc.).

### Important symbols and configuration
- `msgid` / `msgstr`: source English text to Romanian translation mapping.
- `msgctxt`: disambiguates identical English strings used in different contexts (for example keyboard vs generic “None”).
- `msgid_plural` + `msgstr[0..2]`: pluralization entries tied to Romanian’s 3-form rule.
- Header metadata:
  - `POT-Creation-Date: 2026-05-19`
  - `PO-Revision-Date: 2026-05-22`
  - `Language: ro`
  - `Plural-Forms: nplurals=3; plural=(n==1 ? 0 : (n==0 || (n%100 > 0 && n%100 < 20)) ? 1 : 2);`
- Source references (`#: panels/...`) map each string to specific `.c`, `.blp`, `.ui`, `.desktop.in` files.
- Translator comments include critical constraints (for example: keep semicolon-separated search keywords format, don’t alter placeholders/markup).

### Dependencies
- GNU gettext toolchain (`po` -> `mo`) for runtime localization.
- GNOME Control Center UI/resource files as message sources.
- Correct handling of format placeholders (`%s`, `%d`, `%u`, `%1$s`), accelerator markers (`_`), and inline markup (`<b>`, `<a ...>`).

### Integration role
- This PO file is a cross-panel localization backbone: it affects labels, dialogs, warnings, status messages, search keywords, and accessibility text across the Settings app.
- At build/release time, translations from this catalog are compiled and loaded by locale (`ro`) to render the Romanian UI.

### Risks in this chunk
- Placeholder mismatch risk (`%` formats, positional params).
- Mnemonic collisions or broken accelerators from `_` placement.
- Markup corruption risk if tags or entities (`&amp;`) are altered.
- Plural-form correctness is high impact; wrong index usage causes grammatically incorrect output.
- Terminology drift across panels (for example “Settings/Preferences”, “Device/Apparat/Dispozitiv”) may reduce UX consistency.
- Search keyword entries in `.desktop` strings can break discoverability if delimiters/ordering are mishandled.
- This is only chunk 1/2; consistency and completeness require validating against chunk 2.

### Study notes
- Treat this file as data, not behavior: review focuses on linguistic correctness, formatting safety, and UI consistency.
- High-value QA checks for later:
  - `msgfmt --check --check-format ro.po`
  - accelerator uniqueness checks in key dialogs
  - spot-check long/critical security/privacy/power strings for truncation or ambiguity.

### Chunk 2: `chunk-315a09e851a5-00002-of-00002`

### `sources/desktop/gnome-control-center/po/ro.po` (chunk `00002-of-00002`)

- **Purpose**
  - Romanian gettext catalog segment for GNOME Control Center, covering UI and error strings for `users`, `universal-access`, `wacom`, `wellbeing`, `wwan`, `shell`, and `subprojects/gvc`.

- **Important symbols/configuration**
  - Uses standard gettext units: `msgid`/`msgstr`.
  - Context-sensitive keys via `msgctxt` (for example password mode, cursor size, shortcut dialog labels).
  - Format-sensitive entries flagged `#, c-format` with placeholders like `%s`, `%d`, `%u`, `%ld`.
  - Plural handling via `msgid_plural` + `msgstr[0..2]` (Romanian has 3 plural forms here).
  - Translator constraints embedded in comments, especially semicolon-delimited search-term lists that must preserve separators/trailing `;`.

- **Dependencies**
  - Extracted from and tied to source/UI definitions in `.c`, `.blp`, `.desktop.in`, `.policy.in`, `.gschema.xml`, and AppStream metadata.
  - Runtime dependency on gettext/libintl resolution and on the exact placeholder contracts expected by GNOME code.

- **Integration role**
  - Supplies end-user text for settings panels, dialogs, accessibility toggles, modem/SIM workflows, and shell/help metadata.
  - Affects discoverability through localized search keywords in `.desktop` entries.
  - Provides accessibility-facing descriptions (screen reader/chart descriptions), so wording quality impacts assistive UX directly.

- **Risks observed in this chunk**
  - Placeholder/format mismatch risk (`c-format` strings must keep specifiers and order exactly).
  - Accelerator collisions risk (`_` mnemonic markers may conflict within the same dialog/panel).
  - Localization quality drift risk in long technical strings (e.g., mixed terminology/capitalization like “Wireless Wan”).
  - Potential semantic inconsistency candidates worth review (example: translation for `Valid password. Try adding more letters, numbers and punctuation` appears to state password must be longer).

- **Study notes**
  - Prioritize QA on: `users` password flows, `wwan` SIM/PIN/PUK error prompts, and `wellbeing` chart/accessibility descriptions.
  - Run automated i18n checks for `%` specifiers, plural completeness, and mnemonic uniqueness.
  - Manually verify `.desktop` search-term strings for relevance/no accidental duplication noise.
