### `ibm22v01.xml`
- **Purpose**: Baseline valid XML with XML declaration + internal DTD + empty root element; likely checks prolog handling around `doctypedecl`.
- **Important symbols/configuration**:  
  - `<?xml version="1.0" encoding="utf-8" ?>`  
  - `<!DOCTYPE doc [ <!ELEMENT doc EMPTY> ]>`  
  - `<doc/>`
- **Dependencies**: Self-contained internal subset; no external entities/files.
- **Integration role**: Reference “clean” case in `P22` valid set for parser conformance.
- **Risks**: Parsers that incorrectly treat declaration/doctype ordering or internal subset spacing could reject valid input.
- **Study notes**: Use as control when comparing comment-placement variants (`v03`–`v07`).

### `ibm22v02.xml`
- **Purpose**: Valid XML without XML declaration; tests that declaration is optional.
- **Important symbols/configuration**: `DOCTYPE doc` with `doc EMPTY`, then `<doc/>`.
- **Dependencies**: Internal DTD only.
- **Integration role**: Verifies parser accepts document starting directly with `doctypedecl`.
- **Risks**: Implementations that assume mandatory XML declaration may fail.
- **Study notes**: Contrast with `v01` to isolate declaration-related behavior.

### `ibm22v03.xml`
- **Purpose**: Valid XML with comment (`Misc`) between `DOCTYPE` and root.
- **Important symbols/configuration**: `<!-- This is a Misc -->` after DTD.
- **Dependencies**: Internal DTD only; comment is non-structural.
- **Integration role**: Tests acceptance of `Misc` in prolog/between declarations and root.
- **Risks**: Tokenization bugs around comment boundaries after `doctypedecl`.
- **Study notes**: Pair with `v06` (same relative comment position but with XML declaration).

### `ibm22v04.xml`
- **Purpose**: Valid XML with leading comment before `DOCTYPE`.
- **Important symbols/configuration**: `Misc` comment precedes DTD.
- **Dependencies**: Internal DTD only.
- **Integration role**: Confirms parser accepts pre-DOCTYPE `Misc`.
- **Risks**: Parsers with strict/incorrect startup state may reject leading comment.
- **Study notes**: Useful for checking prolog state transitions before DTD recognition.

### `ibm22v05.xml`
- **Purpose**: Valid XML declaration + leading comment + DTD + root.
- **Important symbols/configuration**: XML declaration first, then `Misc`, then `DOCTYPE`.
- **Dependencies**: Internal DTD only.
- **Integration role**: Tests combined handling of declaration and pre-DOCTYPE comment.
- **Risks**: Misordered prolog-state logic (declaration -> misc -> doctype) can break.
- **Study notes**: Compare with `v01` and `v04` to isolate effect of declaration presence.

### `ibm22v06.xml`
- **Purpose**: Valid XML declaration + DTD + comment before root.
- **Important symbols/configuration**: `Misc` placed after `DOCTYPE`.
- **Dependencies**: Internal DTD only.
- **Integration role**: Ensures parser permits post-DOCTYPE `Misc` with declaration present.
- **Risks**: Some parsers incorrectly expect root immediately after DTD.
- **Study notes**: Near-equivalent structural test to `v03`, differing only by XML declaration.

### `ibm22v07.xml`
- **Purpose**: Maximal variant in this set: declaration + comment before DTD + comment after DTD + root.
- **Important symbols/configuration**: Two `Misc` comments bracketing `DOCTYPE`.
- **Dependencies**: Internal DTD only.
- **Integration role**: Stress-valid case for multiple `Misc` nodes in allowed prolog positions.
- **Risks**: Edge-case parser bugs in repeated comment handling or state re-entry around DTD.
- **Study notes**: Treat as composite regression case covering all placements exercised by `v03`–`v06`.
