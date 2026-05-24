# Research: sources/desktop/gnome-control-center/po/bn_IN.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/bn_IN.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/bn_IN.po/chunk-601b1dab23e7-00001-of-00002_research.md` |
| 2 | 262144-415829 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/bn_IN.po/chunk-601b1dab23e7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-601b1dab23e7-00001-of-00002`

## File: `sources/desktop/gnome-control-center/po/bn_IN.po` (CHUNK `00001-of-00002`)

### Purpose
This is the Bengali (India) gettext catalog for GNOME Control Center UI text.  
It maps English `msgid` strings to Bengali `msgstr` translations used across many panels (Applications, Background, Bluetooth, Camera, Color, Date & Time, Network, Power, Printers, Region, Sharing, Sound, Thunderbolt, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Language: bn_IN`
  - `Plural-Forms: nplurals=2; plural=(n != 1)`
  - `POT-Creation-Date: 2020-09-25`
  - `PO-Revision-Date: 2020-10-11`
  - `X-DamnedLies-Scope: partial`
- Location comments (`#: path:line`) bind each string to code/UI definitions.
- `#, c-format` entries require preserving placeholders like `%s`, `%d`, `%i`, `%:::z`.
- `msgctxt` disambiguates same English text in different contexts (e.g., security/type/status labels).
- Markup-bearing strings (`<a href=...>`, `<b>...</b>`) must keep valid markup.
- Mnemonic markers (`_` in labels like `_Cancel`, `_Add`) are part of accelerator behavior.

### Dependencies
- GNU gettext tooling and runtime localization loader.
- GNOME Control Center source/UI resources (`.c`, `.ui`, `.desktop.in.in`, policy files) referenced in comments.
- Correct runtime handling of GTK mnemonics, Pango markup, and plural resolution.

### Integration role
This file is the locale layer between core control-center logic and Bengali-speaking users.  
It localizes panel labels, dialog text, permissions wording, network/security states, printer errors, and policy prompts, directly affecting usability and safety comprehension.

### Risks in this chunk
- Mixed provenance (`auto translated`, copied TM strings) suggests terminology inconsistency risk.
- Placeholder/markup breakage risk in `c-format` and anchor-tag strings.
- Mnemonic collisions or misplaced `_` can break keyboard shortcuts.
- Some translations appear stylistically uneven; sensitive/security strings may lose precision.
- This is only chunk 1/2 and ends mid-entry (`"Dire..."`), so full-file consistency cannot be concluded yet.

### Study notes
- Prioritize review of:
  - `c-format` entries
  - pluralized `msgid/msgid_plural`
  - `msgctxt` variants
  - markup-containing strings
  - security/privacy/network/printer error wording
- Use source references in comments to validate UI context before changing terms.
- After chunk 2 review, run gettext checks (`msgfmt --check`) and accelerator conflict checks across the full PO.

### Chunk 2: `chunk-601b1dab23e7-00002-of-00002`

## Source Chunk: `sources/desktop/gnome-control-center/po/bn_IN.po` (partial, bytes 262144–415829)

### Purpose
Bengali (`bn_IN`) gettext catalog for GNOME Control Center UI strings. This chunk localizes multiple settings panels and shell metadata, plus contains many obsolete (`#~`) historical translations.

### Important symbols / configuration
- Core gettext units: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`, `msgstr[n]`.
- Source mapping via `#:` ties each string to C/UI/XML files (for example `panels/user-accounts/*`, `panels/wacom/*`, `shell/*`).
- Translator constraints appear in comments, especially keyword lists that must preserve semicolon format.
- Format-sensitive tokens are present and must remain intact:
  - C format placeholders: `%s`, `%d`, `%u`
  - Date/time formats: `%b %e`, `%k:%M`
  - UI mnemonic markers: `_` in labels (accelerator keys).

### Dependencies
- GNOME Control Center panel code and UI definitions referenced by `#:` entries.
- Gettext i18n pipeline for extraction, merge, and runtime lookup.
- GNOME settings components surfaced in this chunk: Thunderbolt, Universal Access, Usage, User Accounts, Wacom, shell/app metadata, GVC mixer strings.

### Integration role
This file is a cross-panel localization layer: it does not implement behavior, but directly affects visible UI text, discoverability (search keywords), accessibility wording, and clarity of security/account workflows in Bengali locale.

### Risks
- Inconsistent translation quality (many entries marked as auto/TM-copied from older projects).
- Mnemonic conflicts or misplaced `_` may break/duplicate keyboard accelerators.
- Placeholder or format-token mismatch can cause runtime formatting errors.
- Semantic drift in sensitive strings (auth/password/fingerprint/domain) could mislead users.
- Large obsolete block (`#~`) increases maintenance noise and review burden.

### Study notes
- Prioritize verification of:
  - Security/account flows (`user-accounts`, password/fingerprint/domain errors).
  - Accessibility terminology consistency (`universal-access`, zoom/cursor/screen reader).
  - Keyword lists in `.desktop.in.in` entries (semicolon-delimited search terms).
- Audit plural/context correctness (`msgid_plural`, `msgctxt`) before any cleanup.
- If modernizing, separate active vs obsolete entries to reduce translator cognitive load.
