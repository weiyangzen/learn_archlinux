# Research: sources/desktop/plasma-desktop/po/sr@ijekavian/scripts/kfontinst/kfontinst.js

Source group: `group-012292-f521c7c49b56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sr@ijekavian/scripts/kfontinst/kfontinst.js`

### Purpose
Implements Serbian grammatical case transformation for “headed names” (a noun head plus trailing attributes), supporting two input syntaxes:
- Basic: `head, attr1 attr2`
- Compound: `head (attr-group1, attr-group2, ...)`

It returns a case-inflected string by inflecting head and attributes with gender/number-aware property lookups.

### Important symbols / configuration
- `headed_name_to_case(gcase, composed)`: main transformer.
  - `gcase`: target grammatical case key.
  - `composed`: source phrase in one of the supported formats.
- `Ts.setcall("главорепи", headed_name_to_case)`: registers this transformer under call name `главорепи`.
- Morphology helpers expected from runtime:
  - `getprop(token, key)`
  - `hasprop(token, key)`
- Morphology keys used:
  - `"_род"` (gender)
  - `"_број"` (number, optional)
  - attribute key pattern: `${gcase}-${gender}${number}`

### Dependencies
Hard dependency on external lexical/morphology layer (`getprop`/`hasprop`) and on a dispatcher/templating object `Ts` with `setcall`. The function itself is pure string parsing + lookup orchestration.

### Integration role
This is a locale-script hook in the ijekavian Serbian translation pipeline for `kfontinst`, enabling dynamically correct inflection in UI strings where noun head and descriptors must agree in case, gender, and number.

### Risks / edge cases
- Basic format parsing uses `lastIndexOf(",")`; malformed commas in head/attrs may mis-split.
- Compound branch assumes valid parentheses and closing `)`; no safety checks for malformed input.
- `split(" ")` only handles space separators; tabs/multiple whitespace are partially normalized via `filter(Boolean)` but not all delimiters.
- Missing morphology properties may throw or produce incorrect forms depending on `getprop` behavior.
- Uses `lastIndexOf("(")` to tolerate parentheses in head, but still heuristic-based.

### Study notes
- The algorithm inflects attributes based on head’s gender/number, not each attribute’s intrinsic features.
- Number is appended directly to the lookup suffix (possibly empty), so dictionary key design must match exactly.
- Registration name `главорепи` is the callable interface other translation strings/scripts likely invoke.

