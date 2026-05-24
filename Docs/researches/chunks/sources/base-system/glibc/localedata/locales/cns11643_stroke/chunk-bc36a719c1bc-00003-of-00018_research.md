## CHUNK Notes: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (bytes `524288-786432`)

- **Purpose**: This chunk is a dense slice of the locale collation mapping table, assigning sort entries for many CJK ideographs (BMP, Ext-B+ code points, compatibility forms, and some PUA like `UF92C`) in the `cns11643_stroke` locale.
- **Entry shape**: Repeated pattern is `"<U...> <U...>;IGNORE;IGNORE;IGNORE # <digits>"`. The left code point is the target character; the right `<U...>` appears to be its primary collation element; secondary/tertiary/quaternary are explicitly ignored.
- **Important symbols/configuration seen**:  
  - Extensive ranges: `<U0002....>`, `<U00024...>`, `<U00028...>`, etc.  
  - Dense Han blocks such as `U54xx`, `U57xx`, `U6Dxx`, `U7Dxx`, `U8Fxx`, etc.  
  - Numeric tail comments (e.g. `# 251321234`, `# 444121121`, `# 1234354251`) act as human-readable stroke/radical-like ordering annotations.
- **Dependencies**: This data depends on glibc locale parser semantics (`localedef`/LC_COLLATE grammar) and on neighboring parts of the same file for complete collation section structure and full ordering continuity.
- **Integration role**: It provides a large mid-table ordering segment used when generating locale data so stroke-based sorting for CNS-related Han characters is deterministic and reproducible.
- **Risks/quality concerns**:  
  - Chunk ends mid-entry (`<U0002F87B>;IG...`), so this excerpt alone is not parseable.  
  - Many characters share identical numeric comment groups; tie behavior relies on full collation rules outside this excerpt.  
  - Inclusion of very rare/extensional code points and PUA entries raises maintenance risk if Unicode/CNS mappings are revised upstream.
- **Study notes**:  
  - Treat the `#` numbers as metadata hints, not guaranteed parser-consumed weights.  
  - Verify interpretation against file header/LC_COLLATE prologue in earlier chunks.  
  - For tooling or audits, validate generated locale with `localedef` and compare sort order for representative same-group characters.
