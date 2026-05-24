## CHUNK Notes: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (bytes `3932160-4194304`)

### Purpose
This chunk is a dense portion of a locale collation table for CNS11643 stroke ordering in glibc. It maps many CJK code points to collation entries used for locale-aware sorting/comparison.

### Important symbols/configuration
- Record shape is consistent:  
  ``<UXXXXXXXX> <UXXXXXXXX>;IGNORE;IGNORE;IGNORE # <numeric-key>``
- The left token is the Unicode code point being defined; the first weight repeats the same code point symbol.
- `;IGNORE;IGNORE;IGNORE` indicates only one effective collation level is being used here in this table entry, with later levels suppressed.
- Trailing numeric comments appear to be stroke/decomposition sort keys (data annotation for maintainers/generation workflow, not LC parser semantics).
- Many entries are in supplementary planes (`U+20000+`), with mixed BMP ideographs and compatibility/extension forms.

### Dependencies
- Depends on glibc locale source grammar (LC_COLLATE syntax) and `localedef` processing.
- Runtime impact is through libc collation APIs (`strcoll`, `wcscoll`, locale-aware sort behavior in userland tools).

### Integration role
- This chunk is one segment of a very large generated-like collation dataset.
- It provides deterministic ordering among thousands of Han characters under the CNS11643 stroke locale, especially for rare/extension ideographs.

### Risks
- High risk of silent data errors (wrong code point, misplaced line, typo in key comment) due to table size and repetitiveness.
- Duplicate or near-duplicate numeric comment keys exist; tie behavior depends on file order/primary weight rules elsewhere.
- Because this is a partial chunk, global ordering guarantees cannot be validated here.
- The chunk ends mid-record (`<U00028BBF>...`), confirming this is not a complete logical block.

### Study notes
- Treat this as data, not algorithmic code; correctness comes from completeness/ordering, not control flow.
- For auditing, script checks are essential: uniqueness, monotonicity expectations, duplicate key clusters, and malformed lines.
- To fully understand behavior, review file header/context (collation rules, `order_start`, copied sections) in earlier chunks.
