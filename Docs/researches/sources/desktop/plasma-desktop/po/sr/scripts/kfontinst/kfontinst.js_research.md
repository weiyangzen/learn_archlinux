# Research: sources/desktop/plasma-desktop/po/sr/scripts/kfontinst/kfontinst.js

Source group: `group-012289-194910cee26c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sr/scripts/kfontinst/kfontinst.js`

**Purpose**
- Implements Serbian grammatical case inflection for “headed names” (a noun head plus attributes), supporting two input syntaxes:
  - Basic: `head, attr1 attr2 ...`
  - Compound: `head (group1..., group2..., ...)`
- Exposes this logic via `Ts.setcall("главорепи", headed_name_to_case)` for use by the translation/script system.

**Important symbols / behavior**
- `headed_name_to_case(gcase, composed)`: core formatter/inflector.
- Parsing strategy:
  - Uses `lastIndexOf("(")` to decide compound vs basic form.
  - In basic form, uses `lastIndexOf(",")` to split head from attrs (or treats full string as head if no comma).
- Morphology lookups:
  - `getprop(token, key)` for case and metadata retrieval.
  - `hasprop(head, "_број")` optional number handling.
  - Always reads head gender via `getprop(head, "_род")`.
- Attribute inflection key pattern: `gcase + "-" + gender + number`.
- Output preserves input structure:
  - Basic returns `inflectedHead[, inflected attrs...]`
  - Compound returns `inflectedHead (inflected group1, inflected group2, ...)`

**Dependencies**
- Relies on external runtime APIs: `getprop`, `hasprop`, `Ts.setcall`.
- Depends on lexical/morphological property tables containing:
  - Case forms for tokens
  - `_род` (gender), optional `_број` (number)
  - Composite keys like `<case>-<gender><number>`

**Integration role**
- Acts as a callable transformation hook (`"главорепи"`) likely used in localization string processing for Serbian (`po/sr/...`), specifically in the kfontinst script context.

**Risks / edge cases**
- Compound branch assumes valid parentheses and does minimal validation (`indexOf(")")` unchecked for `-1`).
- `split(" ")` only handles space-separated attrs; punctuation/other whitespace patterns may behave unexpectedly.
- `lastIndexOf` heuristics can misparse unusual text with commas/parentheses in unexpected positions.
- Missing properties in lookup tables could propagate errors or unresolved forms depending on `getprop` behavior.

**Study notes**
- The function is a concise example of morphology-aware string composition: parse structure first, then inflect attrs using head-derived grammatical agreement.
- Key design detail: head controls agreement class (gender/number), attrs are transformed against that class per target case.

