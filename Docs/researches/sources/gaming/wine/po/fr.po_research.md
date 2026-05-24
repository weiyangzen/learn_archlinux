# Research: sources/gaming/wine/po/fr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/po/fr.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/po/fr.po/chunk-0703fdf74a47-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/po/fr.po/chunk-0703fdf74a47-00002-of-00003_research.md` |
| 3 | 524288-590638 | `Docs/researches/chunks/sources/gaming/wine/po/fr.po/chunk-0703fdf74a47-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0703fdf74a47-00001-of-00003`

## `sources/gaming/wine/po/fr.po` (CHUNK `00001/00003`)

### Purpose
This chunk is the French gettext catalog for Wine UI/resources. It maps English `msgid` strings to French `msgstr` across many Wine components (control panels, common dialogs, installer flows, crypto/certificate UI, joystick/input UI, error-message catalogs, etc.).

### Important symbols and configuration
- PO header metadata is present and meaningful:
  - `Project-Id-Version: Wine`
  - `PO-Revision-Date: 2023-01-11`
  - `Last-Translator: Eric Pouech`
  - UTF-8 encoding and 8-bit transfer.
- Core i18n constructs used:
  - `msgid`/`msgstr`
  - `msgctxt` (disambiguation like `hotkey`, `object state`, `Saturation`, `Luminance`)
  - flags like `#, fuzzy` (review-needed translations)
  - source references (`#: dlls/...rc:line`) tying each string to resource files.
- Format-sensitive tokens appear frequently and must be preserved:
  - C/printf style: `%s`, `%d`
  - Windows format placeholders: `%1!d!`, `%2!lu!`, `%1!s!`
  - escaped newlines and rich text fragments (`\n`, `<a href=...>`).
- UI accelerator markers (`&`) are heavily used and locale-dependent.

### Dependencies
- Depends on Wine resource/message sources (`*.rc`, `*.mc`) listed in reference comments.
- Depends on gettext/msgfmt tooling semantics for PO parsing and validation.
- Depends on runtime consumers that expect exact placeholder syntax/order from Windows-style formatters.

### Integration role
- Central localization layer for French UX across many subsystems:
  - shell/dialog UX (`comdlg32`, `shell32`, `ieframe`)
  - security/cert tooling (`crypt32`, `cryptui`, `cryptdlg`)
  - installer/app management (`msi`, `appwiz`)
  - system error surfaces (`kernelbase/winerror.mc`, `mferror.mc`)
  - device/input/audio/video stacks.
- Because this file spans many modules, translation quality directly affects perceived correctness and supportability across Wine’s UI.

### Risks
- `fuzzy` entries may be semantically stale.
- Some entries are untranslated (`msgstr ""`) in this chunk.
- Placeholder or accelerator drift can cause runtime formatting bugs or awkward keyboard navigation.
- Terminology inconsistencies across modules (security, installer, printing) can confuse users.
- This chunk ends mid-entry (`oledb32` string), so completeness checks must wait for later chunks.

### Study notes
- Prioritize review of:
  - `fuzzy` and empty translations.
  - Placeholder fidelity (`%...` and `%n!...!` patterns).
  - accelerator collisions in same dialog context.
- In remaining chunks, verify consistency for repeated high-traffic strings (`Open`, `Save`, error text) and finalize catalog-level quality checks.

### Chunk 2: `chunk-0703fdf74a47-00002-of-00003`

## Chunk Notes: `sources/gaming/wine/po/fr.po` (bytes 262144–524288)

### Purpose
This chunk is part of Wine’s French gettext catalog, mapping English UI/resource strings (`msgid`) to French (`msgstr`) across many DLL/program resources.

### Important Symbols and Configuration
- PO primitives:
  - `msgid` / `msgstr`
  - `msgctxt` (disambiguation, e.g., unit labels, “maximum 31 characters”)
  - `#, fuzzy` marks provisional translations needing review
  - `#:` source references to `.rc` / `.mc` files (origin tracking)
- Format-sensitive content:
  - Positional/runtime placeholders: `%1`, `%2`, `%1!u!`, `%1!x!`, `%s`, `%d`
  - UI accelerator markers: `&` in menu labels
  - Escapes and layout: `\n`, `\t`
  - Length-limited timezone names via context (`maximum 31 characters`)

### Dependencies
- Depends on stable upstream resource keys/text in many Wine modules, including:
  - `dlls/shell32`, `user32`, `wininet`, `winmm`, `urlmon`, `tzres`, `wldap32`
  - `programs/cmd`, `reg`, `regedit`, `notepad`, `taskkill`, `tasklist`, etc.
- Translation correctness is coupled to runtime formatting expectations and resource parsers in these components.

### Integration Role
- Provides localized UX for dialogs, menus, errors, CLI help, and timezone labels in French locale.
- Cross-cutting impact: shell UI, networking/security prompts, scripting/runtime diagnostics, registry tools, and console utilities.

### Risks Observed in This Chunk
- Many `fuzzy` entries and empty `msgstr` values (unfinished/uncertain translations).
- High risk of runtime issues if placeholders are altered, dropped, or reordered incorrectly.
- Accelerator collisions (`&`) can break keyboard navigation consistency.
- Terminology inconsistency risk across modules (same concept translated differently).
- Length constraints (notably timezone display names) may overflow/truncate if not respected.

### Study Notes
- Prioritize QA on:
  - Placeholder fidelity (`%...` tokens exactly preserved)
  - `fuzzy` and empty translations
  - Security/certificate prompts (`urlmon`, `wininet`) for clarity and severity accuracy
  - CLI help blocks (`cmd`, `reg`, `regedit`, `start`) for syntax precision
  - Timezone entries in `tzres` for length/context compliance and geographic correctness.

### Chunk 3: `chunk-0703fdf74a47-00003-of-00003`

## `sources/gaming/wine/po/fr.po` (chunk `00003-of-00003`)

### Purpose
This chunk is the French gettext catalog for Wine UI/CLI resources, mostly covering late-file program domains (`taskmgr`, `timeout`, `uninstaller`, `view`, `wineboot`, `winecfg`, `winedbg`, `winefile`, `winemine`, `winhlp32`, `wmic`, `wordpad`, `xcopy`).

### Important symbols and configuration
- `msgid`/`msgstr`: English source string to French translation mapping.
- `#:` references: link each message to source `.rc` resource locations (menu/dialog/control IDs).
- `#, fuzzy`: translation marked uncertain/outdated and needs review.
- Empty `msgstr ""`: untranslated strings still pending.
- `msgctxt`: disambiguation for same source text in different contexts (for example accelerator keys, units, drive-letter label).
- UI accelerator markers (`&`) and key hints (`\tCtrl+...`) are preserved in translated strings.
- Format placeholders appear in multiple styles and must stay exact:
  - C-style (`%d`, `%s`)
  - Wine/Windows-style positional (`%1!u!`, `%3d%%`)

### Dependencies
- Depends on Wine resource scripts (`programs/*/*.rc`) for source text extraction.
- Depends on gettext/PO tooling and Wine’s localization build pipeline.
- Semantically coupled to Windows-compatible UI conventions (accelerators, dialog text, warning tone).

### Integration role
- Supplies French localization for both GUI labels and CLI output/help text.
- Acts as a cross-program localization layer: one catalog contributes to many Wine tools, so changes here can affect multiple executables at once.

### Risks observed in this chunk
- Several untranslated entries in newer/less-covered commands (`timeout`, `wmic`, some `winecfg` additions).
- Multiple `fuzzy` flags indicate potentially stale mappings.
- Placeholder/accelerator integrity risk: any mismatch can break formatting or keyboard navigation.
- Terminology consistency drift across modules (e.g., process/task wording, “priority” labels) can reduce UX coherence.
- Source-link drift risk: if `.rc` strings change, old translations may remain semantically off until refreshed.

### Study notes
- Prioritize QA on `fuzzy` and empty `msgstr` entries first.
- Validate all `%` placeholders and escaped newlines line-by-line.
- Check accelerator uniqueness within each menu/dialog after translation.
- For CLI/help blocks (`xcopy`, `uninstaller`, `timeout`, `wmic`), verify option semantics and punctuation consistency against current English `msgid`s.
