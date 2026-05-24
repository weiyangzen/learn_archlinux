# Research: sources/desktop/plasma-desktop/po/sr@latin/scripts/kfontinst/kfontinst.js

Source group: `group-012302-d1eef39d382d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sr@latin/scripts/kfontinst/kfontinst.js`

### Purpose
Implements `headed_name_to_case(gcase, composed)`, a Serbian declension helper that transforms a “headed name + attributes” string into a requested grammatical case (`gcase`). It supports two input syntaxes:
- Basic: `"head, attr1 attr2 ..."`
- Compound: `"head (attr-group1, attr-group2, ...)"`

### Important symbols / configuration
- `headed_name_to_case(gcase, composed)`: main transformer.
- `getprop(token, key)`: fetches lexical/morphological form (e.g., case form, gender, number-specific form).
- `hasprop(token, "_broj")`: checks whether number metadata exists.
- `_rod`: gender property key.
- `_broj`: number property key.
- `Ts.setcall("glavorepi", headed_name_to_case)`: registers this function under call name `glavorepi` for template/script use.

### Dependencies
Relies on externally provided runtime helpers/objects:
- `getprop`
- `hasprop`
- `Ts.setcall`
- JS string/array primitives (`lastIndexOf`, `split`, `filter`, etc.)

### Integration role
Acts as a localization morphology utility in the `sr@latin` translation scripting pipeline for Plasma Desktop (specifically under `kfontinst`). It bridges lexical property tables and rendered localized strings by:
- Declining the head noun in target case.
- Declining trailing attributes using case + head gender (+ optional number), via keys like `gcase + "-" + gender + number`.

### Risks / edge cases
- Compound branch assumes valid parentheses and does minimal validation (`// Assume valid, skip checks`).
- Attribute splitting is whitespace-based; multi-word lexical tokens may break unless represented as separate known tokens.
- `lastIndexOf("(")` / `lastIndexOf(",")` heuristics may mis-handle unusual punctuation-heavy heads despite some defensive comments.
- Missing properties in `getprop`/`hasprop` backing data can cause malformed output or runtime issues, depending on helper behavior.

### Study notes
- Core grammatical strategy: head determines agreement features (`_rod`, optional `_broj`) that drive attribute inflection.
- Basic vs compound formats differ mainly in grouping/output punctuation, not inflection logic.
- `glavorepi` is the externally visible hook name to search for in translation templates/call sites.

