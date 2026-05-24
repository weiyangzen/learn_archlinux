## Chunk Notes: `sources/gaming/wine/po/eo.po` (chunk-29f0fc5a24dd-00001-of-00002)

### Purpose
This is a GNU gettext `.po` localization file for Wine’s Esperanto (`eo`) UI/error text.  
It maps English source strings (`msgid`) to Esperanto translations (`msgstr`) across many Wine components.

### Important Symbols / Configuration
- Header metadata:
  - `Project-Id-Version: Wine`
  - `Language: eo`
  - `PO-Revision-Date: 2012-03-03`
  - `Last-Translator: Automatically generated`
- Core PO constructs used heavily:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (e.g., units, object states, “home page”)
  - `#, fuzzy` markers for uncertain/stale translations
  - Source refs like `#: dlls/...rc:...` and `.mc` entries
- String-format placeholders that must stay compatible:
  - C-style: `%s`, `%d`
  - Windows format style: `%1!d!`, `%2!lu!`
  - Escaped newlines and multi-line literals

### Dependencies
- Upstream source strings from Wine resource/message files (`.rc`, `.mc`, `include/common.ver`).
- Gettext tooling/validation behavior (format checks, fuzzy handling).
- Runtime consumers are Wine UI/resource loaders across DLLs/programs.

### Integration Role
- Acts as a cross-cutting localization layer for many modules in this chunk, including:
  - UI dialogs (`comdlg32`, `shell32`, `cryptui`, `msi`, etc.)
  - System/error messages (`kernelbase/winerror.mc`, `mferror.mc`, `msxml3.mc`)
  - Time zone names/descriptions (`tzres.rc`)
- Missing `msgstr ""` entries imply fallback to source English at runtime.

### Risks
- Large number of untranslated strings (`msgstr ""`) causes mixed-language UX.
- `fuzzy` entries may be semantically outdated.
- Placeholder/format mismatch risk is high in `.mc`/error strings.
- Accelerator key markers (`&`) can conflict or break shortcuts in translated UI.
- Chunk is partial (ends mid-`tzres`), so full-file consistency cannot be verified here.

### Study Notes
- Prioritize QA on:
  - Format placeholder parity (`msgid` vs `msgstr`)
  - `fuzzy` cleanup
  - High-impact surfaces: installer, security/certificate flows, shell dialogs, error texts
- Pay attention to existing `# FIXME: Invalid formatting directive` comments; these indicate known formatting fragility.
- For future pass: normalize terminology consistency (e.g., “printilo”, “dosiero”, “registro/registrejo”) across modules.
