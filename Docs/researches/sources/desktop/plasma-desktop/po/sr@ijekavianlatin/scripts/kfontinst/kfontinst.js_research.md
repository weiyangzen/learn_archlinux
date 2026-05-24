# Research: sources/desktop/plasma-desktop/po/sr@ijekavianlatin/scripts/kfontinst/kfontinst.js

Source group: `group-012295-6bf7b21e5e03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/scripts/kfontinst/kfontinst.js`

### Purpose
Implements Serbian grammatical case inflection for “headed names” (a noun head plus attributes), then registers it as a callable transform named `glavorepi`. It supports two input syntaxes:
- Basic: `head, attr1 attr2`
- Compound: `head (attr-group1, attr-group2, ...)`

### Important symbols / configuration
- `headed_name_to_case(gcase, composed)`: main transformer.
  - `gcase`: target grammatical case key.
  - `composed`: source phrase in one of the supported formats.
- `Ts.setcall("glavorepi", headed_name_to_case)`: exposes function to the translation scripting runtime under the call name `glavorepi`.
- Morphology keys used:
  - `getprop(token, gcase)` for base case form.
  - `getprop(head, "_rod")` for gender.
  - optional `getprop(head, "_broj")` for number.
  - attribute inflection lookup key pattern: `gcase + "-" + gender + number`.

### Dependencies
External runtime helpers (not defined in this snippet):
- `getprop(...)`
- `hasprop(...)`
- `Ts.setcall(...)`
Also relies on standard JS string/array ops: `lastIndexOf`, `indexOf`, `substr`, `substring`, `split`, `filter`, `join`.

### Integration role
This is a morphology adapter in the Plasma localization script pipeline (`po/sr@ijekavianlatin/scripts/...`). It likely gets called from translation strings/macros needing grammatically correct Serbian forms for UI labels involving noun+modifier constructions.

### Risks / edge cases
- Compound path explicitly “assume valid, skip checks”; malformed parentheses can mis-parse.
- Basic parsing uses `lastIndexOf(",")` and compound uses `lastIndexOf("(")`, which may still be fragile for unusual punctuation/content.
- `split(" ")` only handles space-separated attributes (not tabs/multi-whitespace beyond simple filtering).
- Hard dependency on lexical property completeness (`_rod`, optional `_broj`, and case-specific keys). Missing properties likely cause runtime issues or wrong forms.

### Study notes
- Key design: derive attribute inflection from head noun’s gender/number, not each attribute’s own metadata.
- Behavior differs by syntax:
  - Basic preserves comma output.
  - Compound preserves grouped attributes in parentheses with comma-separated subgroups.
- `glavorepi` is the externally visible contract; searching for that call name should reveal actual usage sites and expected input shapes.

