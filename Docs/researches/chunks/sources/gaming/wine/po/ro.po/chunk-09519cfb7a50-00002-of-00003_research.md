## `sources/gaming/wine/po/ro.po` (CHUNK 2/3)

### Purpose
Romanian gettext catalog segment for Wine UI/runtime strings. This chunk maps English `msgid` text to Romanian `msgstr` across many modules (`shell32`, `tzres`, `urlmon`, `wininet`, `cmd`, `reg`, `regedit`, `taskmgr`, `winecfg`, etc.).

### Important symbols/configuration
- Core PO constructs: `msgid`, `msgstr`, `msgctxt`, source refs (`#:`), fuzzy flags (`#, fuzzy`), previous source hints (`#|`).
- Placeholder formats that must stay exact: `%s`, `%d`, `%1`, `%1!u!`, `%1!04x!`, etc.
- UI control markers that must be preserved:
  - Accelerator marker `&` (menu hotkeys)
  - `\t` shortcut labels (e.g. `Ctrl+F4`)
  - `\n` line breaks in dialog/help text
- Context-bound limits appear (e.g. `msgctxt "maximum 31 characters"` for timezone names), implying strict display-length constraints.
- Some entries are untranslated (`msgstr ""`) or still fuzzy, signaling pending localization review.

### Dependencies
- Depends on upstream resource/message definitions in referenced files (`*.rc`, `*.mc`) for key identity and semantics.
- Depends on gettext/Wine localization flow to merge/update and load translations at runtime.

### Integration role
This file is the Romanian language layer for Wine’s Windows-compatible UX: shell dialogs, control panel, security prompts, command help, registry tooling, debugger messages, and system utility output.

### Risks
- `fuzzy` entries may be semantically stale after upstream `msgid` changes.
- Empty `msgstr` values produce fallback English or missing localization.
- Placeholder mismatch is high-risk (runtime formatting errors or broken output).
- Accelerator collisions (`&`) can create duplicate hotkeys in menus/dialogs.
- Inconsistency risk across repeated concepts (“My Computer”, registry terms, task manager labels).
- Length-constrained strings (timezone labels) can overflow/truncate if translated too long.

### Study notes
- Prioritize QA on: fuzzy+empty entries, placeholder integrity, accelerator uniqueness, and consistency for repeated terms.
- For long command-help blocks (`cmd`, `reg`, `start`, etc.), verify punctuation/newlines and option syntax remain faithful.
- Chunk begins/ends mid-stream, so final validation should be done against full file context before edits.
