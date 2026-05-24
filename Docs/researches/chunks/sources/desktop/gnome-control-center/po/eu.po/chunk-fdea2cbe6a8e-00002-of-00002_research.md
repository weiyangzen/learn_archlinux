## Chunk Notes: `sources/desktop/gnome-control-center/po/eu.po` (chunk 2/2)

### Purpose
This chunk is the latter half of the Basque (`eu`) gettext catalog for GNOME Control Center. It localizes UI text across multiple panels, especially:
- Users
- Universal Access
- Wacom
- Wellbeing
- WWAN (mobile network)
- Shell/app metadata
- Subproject `gvc` audio strings  
It also includes many obsolete translations (`#~`) retained for history.

### Important symbols / localization mechanics
- `msgid` / `msgstr`: source string to Basque translation mapping.
- `msgctxt`: disambiguation for identical English strings in different UI contexts.
- `msgid_plural` + `msgstr[0|1]`: plural handling.
- `#, c-format`: formatted strings requiring placeholder fidelity (`%s`, `%u`, `%d`, `%ld`, positional `%1$u` etc.).
- Keyboard accelerators via leading underscore (`_`) and mnemonic markers inside words.
- Translator constraints in comments:
  - Keep semicolon-delimited search keywords format (and trailing `;`).
  - Preserve format placeholders and special punctuation expectations.

### Dependencies and integration role
- Consumed by gettext at build/runtime; keys originate from:
  - `.blp` UI blueprints
  - `.c` source files
  - `.desktop.in`, `.policy.in`, `.gschema.xml`, appdata/metainfo templates
- Tightly coupled to GNOME Settings panel behavior and discoverability:
  - Panel names/descriptions/search terms
  - Dialog actions/errors
  - Accessibility labels and chart narration strings
- Obsolete `#~` entries are not active UI strings but influence translator maintenance and future resurrection of strings.

### Risks
- Format-string mismatch risk in `c-format` entries (runtime/UI errors).
- Mnemonic conflicts or broken accelerators from misplaced `_`.
- Search keyword quality risk: bad/duplicate terms reduce Settings search discoverability.
- Markup-sensitive strings (`<b>…</b>`) can break rendering if tags are altered.
- Plural/category correctness risk for numeric messages.
- Drift risk from large obsolete block: maintainers may edit stale entries instead of active ones.

### Study notes
- Treat this file as localization data, not logic; behavior is defined in referenced source/UI files.
- For QA focus:
  1. `msgfmt --check-format` and plural validation.
  2. Mnemonic collision scan per panel.
  3. Search-term delimiter and trailing-semicolon checks.
  4. Spot-check long accessibility/wellbeing explanatory strings in real UI for truncation/readability.
- This chunk shows broad cross-panel surface area, so localization regressions here can affect many Settings sections simultaneously.
