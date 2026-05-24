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
