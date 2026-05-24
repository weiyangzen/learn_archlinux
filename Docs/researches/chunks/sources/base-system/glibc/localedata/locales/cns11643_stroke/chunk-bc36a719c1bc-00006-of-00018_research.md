### CHUNK Notes — `chunk-bc36a719c1bc-00006-of-00018`
File: [sources/base-system/glibc/localedata/locales/cns11643_stroke](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/locales/cns11643_stroke)

- **Purpose**: This chunk is part of a very large collation mapping table for CNS11643 stroke-based ordering in glibc locale data, listing many CJK code points (BMP + supplementary planes) with explicit sort entries.
- **Important symbols/configuration**: The dominant record form is `"<U...> <U...>;IGNORE;IGNORE;IGNORE # <digits>"`.  
  The `<U...>` tokens are Unicode code-point identifiers used by locale collation syntax.  
  The repeated `IGNORE` fields indicate ignorable collation levels for these entries in this table segment.  
  The trailing numeric comment (for example `# 122135431234`) appears to encode a stroke/shape key used to organize ordering.
- **Observed content pattern**: Entries are grouped in long runs that look radical/stroke-clustered (for example frequent blocks around 言/訁, 水/氵, 火, 疒, 犬, 糸-like families), with many rare/extension characters (`U0002...`).
- **Dependencies**: Parsed by glibc locale tooling (`localedef`/locale source parser) and depends on strict locale grammar validity plus consistent Unicode code-point references.
- **Integration role**: Serves as a core data source for generating locale collation behavior where CNS11643 stroke order is needed; this is data, not executable logic, but directly affects runtime string sort/comparison in affected locales.
- **Risks**: High risk of silent semantic regressions from manual edits (mis-keyed code points, duplicated lines, wrong stroke-comment keys, accidental reordering). Chunk starts mid-stream, so local edits without full-file context can break collation continuity.
- **Study notes**: Treat as generated/authoritative table data. For review or changes, verify with whole-file diff + deterministic locale build/test, and avoid interpreting comment stroke keys as optional metadata unless upstream generation rules confirm that.
