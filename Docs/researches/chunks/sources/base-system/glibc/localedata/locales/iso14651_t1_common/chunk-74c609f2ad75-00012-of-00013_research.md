## `sources/base-system/glibc/localedata/locales/iso14651_t1_common` (chunk `00012/00013`)

- **Purpose**: This chunk is a large collation-weight table segment for many non-Latin scripts, defining deterministic sort behavior in glibc locale collation (ISO/IEC 14651 template style).
- **What this chunk covers**: It starts in the Yi block (`U+A304...`) and then spans Lisu, Miao, Warang Citi, Pau Cin Hau, Pahawh Hmong, many historic scripts (Lycian, Carian, Lydian, Old Italic, Gothic, etc.), large Cuneiform ranges, and into Egyptian Hieroglyphs (`U+13000...`), ending mid-entry.
- **Entry structure**: Repeated pattern like  
  `<Uxxxx> <Sxxxx>;<BASE>;<MIN>;<Uxxxx> % NAME`  
  where:
  - `<U...>` is the Unicode code point token.
  - `<S...>` is the primary collation symbol/weight anchor.
  - `<BASE>` indicates base collation level.
  - `<MIN>`, `<CAP>`, `<AFIN>`, `<COMPAT>` encode secondary distinctions (small/capital/final/compatibility).
  - `% ...` is a human-readable Unicode character name comment.
- **Important symbol behavior seen here**:
  - Case pairing via shared `<S...>` with `<MIN>` vs `<CAP>` (example: Warang Citi, Deseret).
  - Final-form pairing via `<AFIN>` (example: Nabataean/Palmyrene finals).
  - Compatibility/archaic variants mapped to base symbols with `<COMPAT>` and sometimes variant selectors like `"<BASE><VRNT1>"`.
- **Configuration-like semantics in this data**:
  - The second-to-fourth semicolon-separated fields define collation dimensions, not glyph rendering.
  - Reuse of one `<S...>` across multiple `<U...>` entries expresses equivalence-with-distinction (same base order, different variant class).
- **Dependencies**:
  - Depends on symbol classes/macros (`<BASE>`, `<MIN>`, `<CAP>`, `<AFIN>`, `<COMPAT>`, `<VRNT*>`) defined elsewhere in the same collation source stack.
  - Depends on glibc `localedef` collation parser and Unicode code point support for supplementary planes.
- **Integration role**:
  - Acts as shared collation backbone consumed by locale definitions that include/derive from `iso14651_t1_common`.
  - Changes here propagate broadly across many locales and can alter `strcoll`/`strxfrm` behavior system-wide.
- **Risks**:
  - High blast radius: single-line mistakes can silently change ordering for entire scripts.
  - Misusing `<COMPAT>`/`<AFIN>`/`<CAP>` can break expected equivalence or case/final-form grouping.
  - Non-obvious intentional orderings (not always strict code-point order) risk accidental “cleanup” regressions.
  - Chunk is partial (starts/ends mid-record area), so local interpretation without adjacent chunks can miss ordering context.
- **Study notes**:
  - Verify macro/class semantics in earlier file sections before editing this zone.
  - Cross-check suspicious non-monotonic code-point runs against Unicode/ISO14651 intent rather than normalizing by numeric order.
  - If modifying, regenerate collation output and run locale collation regression tests focused on affected scripts.
