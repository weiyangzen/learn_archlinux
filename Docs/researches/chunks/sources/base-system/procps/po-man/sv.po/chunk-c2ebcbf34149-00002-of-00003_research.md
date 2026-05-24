## `sources/base-system/procps/po-man/sv.po` (chunk `c2ebcbf34149-00002-of-00003`)

### Purpose
This chunk is Swedish (`sv`) localization data for procps-ng manpages, mainly:
- `ps(1)` field glossary + environment/personality/standards/history sections
- Start of `top(1)` (macros, overview, CLI options, display/fields/interactive commands, filtering)

It maps English `msgid` strings to Swedish `msgstr` via gettext PO format.

### Important symbols/configuration
- PO structure: translator comments/refs (`#: ../man/ps.1:...`, `#: ../man/top.1:...`), `msgid`/`msgstr`, `#, no-wrap`.
- Heavy use of roff/groff markup that must be preserved:
  - Font macros: `B<...>`, `I<...>`
  - Escapes/macros: `\\*(WE`, `\\*(SA`, `\\[oq]`, `\\[cq]`, `\\[em]`, etc.
- Table-like content and option docs are embedded as plain translated strings; correctness depends on exact markup retention.
- `top(1)` defines many reusable string macros (`.ds Em`, `.ds WE`, `.ds WX`, etc.) that translations reference later.

### Dependencies
- Upstream man sources: `../man/ps.1`, `../man/top.1`.
- gettext toolchain (`msgfmt`, PO merge/update flow).
- man rendering stack (groff/man-db), since many strings contain direct roff syntax.

### Integration role
This file is a documentation-localization artifact: it does not change procps runtime behavior, but directly affects Swedish manpage output quality/readability and correctness of option/field explanations for `ps` and `top`.

### Risks observed in this chunk
- **Terminology drift/inconsistency** in translated field labels/acronyms (examples like altered abbreviations for canonical headers), which can mislead users cross-referencing real `ps/top` output.
- **Numerous typos and malformed Swedish** (spelling/grammar), reducing documentation reliability.
- **Potential markup fragility**: translations include dense roff escapes; small mistakes can break formatting or cross-references.
- **Chunk is truncated mid-entry** at the end, so full integrity of surrounding PO entries cannot be confirmed from this slice alone.

### Study notes
- Validate syntax and placeholders with strict checks (`msgfmt --check --check-format`).
- Render-test `man ps` / `man top` in Swedish locale to catch roff/layout regressions.
- Prioritize QA on:
  - field-name/alias rows (`ps`/`top` columns),
  - option semantics (`-u/-U/-p`, scaling toggles, filtering syntax),
  - macro/escape preservation in long command reference blocks.

