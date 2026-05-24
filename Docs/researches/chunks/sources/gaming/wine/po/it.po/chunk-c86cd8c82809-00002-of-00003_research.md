## `sources/gaming/wine/po/it.po` (chunk `c86cd8c82809-00002-of-00003`)

### Purpose
Italian gettext catalog segment for Wine UI/resources. This chunk localizes dialogs, menus, error messages, CLI help text, and timezone labels across many Wine DLLs/programs.

### Important symbols/configuration seen
- `msgid`/`msgstr` pairs with many `msgstr ""` entries still untranslated.
- `#, fuzzy` marks uncertain/outdated translations that need review.
- `#:` source refs map each string to concrete resource files (`*.rc`, `*.mc`) such as `shell32`, `cmd`, `regedit`, `taskmgr`, `wininet`, `vbscript`, `tzres`.
- `msgctxt` is used for disambiguation and constraints:
  - semantic context (`unit: pixels`, `recycle bin`, etc.)
  - hard UI limits (`maximum 31 characters` for timezone names).
- Format/escape tokens that must remain structurally correct:
  - positional placeholders (`%1`, `%1!u!`, `%2!04x!`)
  - control sequences (`\n`, `\t`)
  - accelerator markers (`&`) and keyboard hints (`Ctrl+...`).

### Dependencies
- Depends on Wine resource identifiers in referenced `*.rc`/`*.mc` files.
- Depends on gettext/PO processing pipeline and runtime locale selection.
- Depends on Windows-style formatting semantics used by Wine resource/message loaders.

### Integration role
- Provides Italian UX consistency across core subsystems:
  - shell/explorer/menu surfaces (`shell32`, `shdoclc`)
  - system tools (`cmd`, `reg`, `regedit`, `taskmgr`, `notepad`, `progman`)
  - networking/security (`wininet`, `urlmon`)
  - scripting/runtime diagnostics (`vbscript`)
  - timezone metadata (`tzres`)
  - multimedia/device errors (`winmm`, `sane`, `winspool`).

### Risks
- Placeholder or escape corruption can break runtime formatting or crash message rendering.
- `fuzzy` and empty translations can cause mixed-language UI or misleading prompts.
- Accelerator collisions (`&`) can create unusable keyboard navigation.
- Length-constrained strings (notably timezone names) risk truncation/regressions.
- Security- and error-critical strings (cert warnings, install prompts, registry/taskkill messages) require high semantic fidelity.

### Study notes
- Prioritize QA on:
  - `tzres` constrained entries,
  - `cmd/reg/regedit` long help blocks,
  - `vbscript` compile/runtime diagnostics,
  - `wininet/urlmon` security prompts.
- Run automated PO checks for placeholder parity, fuzzy count, and untranslated count.
- Do side-by-side review against current English `msgid` for safety-sensitive messages before shipping locale updates.
