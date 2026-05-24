## `sources/gaming/wine/po/si.po` (chunk `00002/00003`)

### Purpose
Sinhala (`si`) gettext catalog for Wine user-facing strings. This chunk localizes UI text, diagnostics, help text, and error messages across many Wine DLLs/programs (e.g., `msxml3`, `ole*`, `shell32`, `tzres`, `cmd`, `reg`, `regedit`, `notepad`, `winmm`, `wininet`).

### Important symbols/configuration seen
- `msgid` / `msgstr`: source English string and Sinhala translation.
- `#, fuzzy`: translation marked as approximate/outdated; needs review before considered reliable.
- `msgctxt`: disambiguation context (e.g., `"object state"`, timezone name constraints).
- Source mapping comments (`#: dlls/...rc`, `...mc`): ties each string to a specific resource/message file.
- Format/control tokens that must be preserved exactly:
  - Positional/typed placeholders: `%1`, `%1!u!`, `%s`, `%d`, `%x`
  - Escapes/newlines/tabs: `\n`, `\t`
  - Menu accelerators: `&`
- Many empty `msgstr ""` entries indicate untranslated content in this slice.

### Dependencies
- Upstream Wine resource/message definitions (`*.rc`, `*.mc`) are the canonical sources.
- GNU gettext tooling/PO workflow (merge/update/compile) is implied by PO structure.
- Runtime consumers are Wine components that load localized resources.

### Integration role
This file is a cross-cutting localization layer: one PO file feeds strings for shell UI, command tools, COM/OLE dialogs, networking/security warnings, timezone labels, scripting/runtime errors, etc. A bad translation here affects UX consistency across many subsystems.

### Risks
- Placeholder corruption risk (crashes, wrong output, formatting bugs).
- `fuzzy` entries can drift semantically from updated English `msgid`.
- Untranslated strings degrade locale completeness.
- Accelerator collisions (`&`) can break keyboard navigation.
- Long/help strings are sensitive to wrapping and readability in constrained dialogs.
- Terminology inconsistency across modules (same concept translated differently).

### Study notes
- High-density domains in this chunk:
  - XML parser diagnostics (`msxml3`).
  - Shell/file-management prompts (`shell32`, `shdoclc`).
  - Time zone naming (`tzres`) with many new geopolitical entries.
  - CLI help/error text (`cmd`, `reg`, `regedit`, `taskkill`, etc.).
- Good review strategy: prioritize `fuzzy` + empty `msgstr`, then validate all placeholder/escape fidelity, then harmonize recurring technical terms across modules.
