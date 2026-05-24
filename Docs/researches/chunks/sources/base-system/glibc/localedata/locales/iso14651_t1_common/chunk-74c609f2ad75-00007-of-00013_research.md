## CHUNK Notes: `sources/base-system/glibc/localedata/locales/iso14651_t1_common` (chunk-74c609f2ad75-00007-of-00013)

### Purpose
This chunk is part of glibc’s shared ISO 14651 collation table. It defines how many Unicode code points compare/sort (for `strcoll`/`strxfrm` via locale data), including emoji/symbol handling, combining-mark ordering, numeric equivalences across scripts, and Latin letter expansions.

### Important symbols/configuration in this chunk
- Core rule shape is effectively: `codepoint -> collation weights (multiple levels)`.
- Large emoji/symbol range (`U+1F3B8` onward) is mostly mapped as:
  - `IGNORE;IGNORE;IGNORE;<U...>`
  - Practical effect: ignored at earlier levels, preserved at final tie-break/identity level.
- Combining-mark section assigns named diacritic buckets such as:
  - `<AIGUT>`, `<GRAVE>`, `<BREVE>`, `<CIRCF>`, `<CARON>`, `<CEDIL>`, `<OGONK>`, etc.
  - Many are `IGNORE;<name>;<MIN>;...`, meaning non-primary but ordered by diacritic class.
- Conditional collation direction switch:
  - `ifdef DIACRIT_BACKWARD`
  - `order_start <LATIN>;forward;backward;forward;forward,position`
  - else forward diacritic pass; this controls accent ordering behavior for Latin collation.
- Massive compatibility/unification mappings:
  - Currency signs (`$`, `¥`, `€`, fullwidth variants, etc.)
  - Digits 0–9 across many scripts mapped to shared `<S0030>`…`<S0039>` bases.
  - Enclosed/circled/font/superscript/subscript/fraction forms mapped via tags like `<WIDE>`, `<COMPAT>`, `<FONT>`, `<CIRCLE>`, `<MNN>`, `<MNS>`.
- Latin letters begin after `order_start <LATIN>`:
  - Base letters (`a`, `b`, `c`, …) and extensive precomposed/ligature/compatibility variants mapped to decomposed weight sequences (`<BASE><AIGUT>`, etc.).

### Dependencies
- Depends on symbol namespace defined elsewhere in this file (or included collation data): `<Sxxxx>`, `<BASE>`, `<MIN>`, `<VRNT1>`, `<RFB40>`, `<TE...>`, etc.
- Consumed by glibc locale build tooling (`localedef` pipeline) and then by runtime locale collation functions.
- Tied to Unicode repertoire/version coverage and ISO 14651 tailoring conventions.

### Integration role
- Acts as a shared “common” collation backbone used by locale definitions.
- Ensures cross-script equivalence classes (especially digits/currency/forms) and structured Latin diacritic sorting.
- Provides deterministic behavior for compatibility glyphs and stylistic variants.

### Risks / change sensitivity
- Small edits can cause wide sorting regressions across many locales.
- Mis-grouping compatibility forms (e.g., fullwidth/circled/font variants) can break expected equality/sort semantics.
- Diacritic-order changes (especially around `DIACRIT_BACKWARD`) can alter language-sensitive ordering.
- Emoji/symbol treatment as mostly ignorable at early levels may surprise users if changed inconsistently.

### Study notes
- Read each rule as multi-level collation weights, not simple Unicode code-point order.
- Quoted multi-symbol weights (e.g., ligatures/fractions) are decompositions into sortable components.
- This chunk transitions from symbol-heavy mappings to script-specific (`<LATIN>`) tailored ordering, which is a key structural boundary in the file.
