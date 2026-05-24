## CHUNK: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (`chunk-bc36a719c1bc-00010-of-00018`)

**Purpose**
- This chunk is a large segment of a stroke-based collation table for CNS 11643-related Han characters in glibc locale data.
- It maps Unicode code points to collation entries, with stroke-order metadata in comments to enforce Traditional Chinese stroke sorting behavior.

**Important symbols / configuration**
- Repeating record form: ``<UXXXX> <UXXXX>;IGNORE;IGNORE;IGNORE # <digits>``.
- `<UXXXX>` / `<U000XXXXX>`: Unicode scalar values (BMP + supplementary planes).
- `;IGNORE;IGNORE;IGNORE`: secondary/tertiary/quaternary weights are ignored here; primary ordering is carried by the first element and table position.
- `# <digits>`: stroke-sequence/stroke-code annotation (human-maintained metadata; likely the intended stroke key).
- This chunk includes many grouped sequences with shared/similar numeric tails, indicating same-radical or same-structure clusters.

**Dependencies**
- Consumed by glibc `localedef` locale compilation pipeline.
- Depends on glibc locale source syntax for `LC_COLLATE`-style entries.
- Depends on stable Unicode code point mapping (including CJK extensions and compatibility ideographs).

**Integration role**
- Serves as a data-only ordering backbone for stroke collation in locales that reference/use this file.
- Affects `strcoll`, `strxfrm`, sorted output, database/application locale ordering, and UI lists under matching locale settings.

**Risks**
- Single-digit errors in the stroke code comments or line ordering can produce subtle but real collation regressions.
- Multiple characters share identical apparent keys; tie behavior then relies on collation fallback/order position, which can be hard to reason about.
- Very high maintenance surface (thousands of entries, many non-BMP code points).
- Chunk ends mid-token (`...;<IGNOR`), confirming this is a partial view; full-file validation is required before judging syntactic correctness globally.

**Study notes**
- Treat this as curated lexical data, not algorithmic logic.
- For verification: run format checks (`^<U[0-9A-F]+> <U[0-9A-F]+>;IGNORE;IGNORE;IGNORE`) and duplicate-key audits.
- If behavior bugs arise, diff by codepoint neighborhood and radical/stroke groups rather than line-by-line random inspection.
