## Chunk Notes: `sources/gaming/wine/po/eo.po` (bytes `262144-462181`)

### Purpose
This chunk is part of Wine’s Esperanto (`eo`) gettext catalog, mapping English UI/runtime strings (`msgid`) to Esperanto (`msgstr`) for many DLL/program resource files (`*.rc`, `*.mc`).

### Important symbols and configuration
- `msgid` / `msgstr`: source string and Esperanto translation.
- `#, fuzzy`: translation is uncertain/outdated and needs review.
- `#| msgid ...`: previous source string used for fuzzy carryover.
- `msgctxt ...`: disambiguation and constraints, notably:
  - `"maximum 31 characters"` for timezone labels (`dlls/tzres/tzres.rc`).
  - key/accelerator contexts like `"Yes key"`, `"No key"`, `"accelerator ..."` to preserve shortcut semantics.
- `#:` references map each entry to concrete resource locations (many modules in this chunk).
- Multi-line messages and printf-style placeholders (`%s`, `%1!u!`, `%08x`, etc.) are frequent and format-sensitive.
- Explicit translator warning appears: `# FIXME: Invalid formatting directive` near VBScript error text.

### Dependencies
- Depends on Wine resource/message definitions in referenced files (`dlls/*/*.rc`, `*.mc`, `programs/*/*.rc`).
- Consumed by gettext/msgfmt-style localization tooling during build/runtime localization loading.
- Behavior is tightly coupled to source-string stability in upstream resource files.

### Integration role
- Cross-cutting localization layer for core platform UX:
  - Time zone names/descriptions (`tzres`).
  - Security/network dialogs (`urlmon`, `wininet`).
  - Shell/UI menus (`user32`, `conhost`, `notepad`, `taskmgr`, `winefile`, etc.).
  - CLI help/errors (`cmd`, `reg`, `regedit`, `xcopy`, `taskkill`, etc.).
- A single catalog update can affect many Wine components simultaneously.

### Risks
- High untranslated volume: many `msgstr ""` entries remain English at runtime.
- Many fuzzy entries are clearly mismatched (e.g., timezone strings mapped to unrelated text like “Dato kaj tempo”), indicating probable bad carryover.
- Placeholder/format mismatch risk can break message rendering or produce runtime formatting errors.
- Accelerator/key translations can conflict with expected shortcuts if not aligned with context.
- Length-constrained contexts (31-char timezone names) risk truncation or UI overflow if translated naively.

### Study notes
- Prioritize de-fuzzing and filling `msgstr ""` for high-visibility/system-critical domains: security prompts, command errors, installer/uninstaller messages.
- Run format validation (`msgfmt --check`) and specifically audit `%` placeholder parity.
- Audit constrained/contextual entries (`maximum 31 characters`, accelerator contexts) separately from generic prose.
- Compare against earlier/later chunks for catalog header/plural rules and consistency conventions.
