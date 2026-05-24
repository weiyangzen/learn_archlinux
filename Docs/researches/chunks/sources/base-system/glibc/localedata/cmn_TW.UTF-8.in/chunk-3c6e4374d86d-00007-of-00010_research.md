## CHUNK Notes — `sources/base-system/glibc/localedata/cmn_TW.UTF-8.in` (bytes `1572864-1835008`)

### Purpose
This chunk is a large **data table** of CJK characters used by the `cmn_TW.UTF-8` locale source.  
From the visible line shape (`字 ; <UXXXX> # NNN...`), it appears to define **collation entries** (sort ordering weights), not executable logic.

### Important symbols / configuration in this chunk
- Entry format is consistently:
  - `character ; <Unicode code point> # numeric weight`
- Code points include:
  - BMP Han (`<U64DA>`, `<U8AEE>`, etc.)
  - Supplementary CJK (`<U0002....>`) for extension characters.
- Weight comments are long numeric sequences (for example `1512512512511234`), likely encoding multi-part collation keys.
- Coverage is broad: traditional, variant, and compatibility characters appear together, suggesting practical collation coverage rather than a minimal dictionary list.

### Dependencies
- Parsed by glibc locale tooling (`localedef`) as part of locale generation.
- Depends on:
  - Unicode code point notation support (`<U...>`).
  - glibc collation rule machinery in the full locale file (not shown in this chunk).
- Runtime consumers are libc APIs that use locale collation, such as `strcoll`, `strxfrm`, and tools relying on locale sort behavior.

### Integration role
- This chunk contributes to the **ordering behavior** of Traditional Chinese locale collation (`cmn_TW.UTF-8`).
- It integrates as part of a larger locale definition; this section is one dense segment of the mapping table used during locale compilation and then at runtime by collation-aware operations.

### Risks / maintenance concerns
- High fragility: small edit mistakes can silently alter many sort outcomes.
- Duplicate or inconsistent weights across near-variant characters can cause surprising ordering.
- Supplementary-plane entries (`U0002...`) increase risk of parser/encoding mishandling if tooling assumptions are outdated.
- Large table size raises review difficulty; regressions are hard to spot without targeted collation tests.

### Study notes
- Treat this as **generated/curated collation data**, not hand-optimized code.
- Best way to validate changes is behavioral:
  - regenerate locale,
  - run focused `strcoll`/`sort` comparisons on affected character sets.
- For deeper analysis, inspect adjacent (non-chunked) sections defining collation structure to confirm how these numeric weights are interpreted.
