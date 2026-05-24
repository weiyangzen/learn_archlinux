# Research: sources/base-system/glibc/localedata/locales/cns11643_stroke

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/locales/cns11643_stroke`
Chunk count: 18

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00001-of-00018_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00002-of-00018_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00003-of-00018_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00004-of-00018_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00005-of-00018_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00006-of-00018_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00007-of-00018_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00008-of-00018_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00009-of-00018_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00010-of-00018_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00011-of-00018_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00012-of-00018_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00013-of-00018_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00014-of-00018_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00015-of-00018_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00016-of-00018_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00017-of-00018_research.md` |
| 18 | 4456448-4523291 | `Docs/researches/chunks/sources/base-system/glibc/localedata/locales/cns11643_stroke/chunk-bc36a719c1bc-00018-of-00018_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bc36a719c1bc-00001-of-00018`

### CHUNK Notes: `chunk-bc36a719c1bc-00001-of-00018` ([cns11643_stroke](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/locales/cns11643_stroke))

**Purpose**
- Defines `LC_COLLATE` ordering for Han characters using CNS11643-derived component/stroke ordering.
- Provides a deterministic collation sequence for large CJK ranges (BMP + supplementary code points), not a small hand-tuned list.

**Important symbols/configuration**
- `LC_COLLATE` block starts the collation definition.
- `copy "iso14651_t1_common"` imports base ISO/IEC 14651 collation behavior.
- `reorder-after <BEFORE-LATIN>` places this tailored Han ordering after the `BEFORE-LATIN` anchor.
- Entry pattern is consistent:  
  `<UXXXX> <UXXXX>;IGNORE;IGNORE;IGNORE # <stroke-code>`
  - First weight uses the code point itself.
  - Secondary/tertiary/quaternary weights are ignored.
  - Trailing numeric comment appears to be the source stroke/component key used to group/sort entries.

**Dependencies**
- Depends on glibc locale source syntax and `localedef` compilation behavior.
- Depends on the referenced template `iso14651_t1_common`.
- Data provenance declared in header: CNS11643 open data + `chinese-opendesktop/cns11643-data` project.

**Integration role**
- Acts as a core collation data table that locale builds can reuse to get stroke-based Han sorting.
- Likely influences sort/search/comparison behavior for locales configured to use this collation definition.

**Risks / maintenance concerns**
- Extremely large static mapping: easy to introduce subtle ordering regressions with tiny edits.
- Chunk ends mid-table (partial view), so correctness must be assessed across full file.
- If upstream Unicode/CNS mappings evolve, stale ordering or missing code points becomes a long-term risk.
- Minimal per-entry metadata (only numeric comment) makes manual auditing difficult.

**Study notes**
- Treat this as generated/curated data, not algorithmic code; review strategy should be diff- and invariant-based.
- Useful validation checks for later chunks/full file:
  - duplicate code-point entries,
  - unexpected ordering inversions inside same stroke-key groups,
  - continuity/completeness for expected CNS/Unicode ranges,
  - stability against upstream source dataset revisions.

### Chunk 2: `chunk-bc36a719c1bc-00002-of-00018`

## File: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `00002/00018`)

**Purpose**
- This chunk is a large collation mapping table for CJK characters, almost certainly the stroke-based ordering payload used by the `cns11643_stroke` locale source.
- It enumerates Unicode code points (BMP + supplementary) in a specific sequence that encodes sort order.

**Important symbols / configuration**
- Record shape is consistently:  
  - `<U...> <U...>;IGNORE;IGNORE;IGNORE # <numeric-key>`
- `<Uxxxx>` / `<Uxxxxxxxx>`: collation element and weight symbol (same code point repeated).
- `;IGNORE;IGNORE;IGNORE`: secondary/tertiary/quaternary levels are ignored in these entries; ordering is primarily driven by the table sequence and primary weight token.
- `# <numeric-key>` comments look like stroke-structure indexes (not parser directives), e.g. `121...`, `122...`, `123...`, etc., and appear grouped by structural families.
- Chunk includes boundary artifacts: starts with stray `5353` and ends on a truncated line (`# 2513123`), so this is not a self-contained parseable unit.

**Dependencies**
- Depends on glibc `localedef` collation syntax and parser behavior.
- Depends on Unicode code point coverage used by glibc locale data.
- Likely consumed via `copy`/include from higher-level locale definitions (inference based on glibc locale modular patterns).

**Integration role**
- Acts as a shared stroke-order collation backbone for locales that need CNS11643-style Chinese ordering.
- Provides deterministic ordering for many rare/extension ideographs, compatibility forms, and variant characters where default code-point order is not linguistically useful.

**Risks**
- Extremely high fragility: reordering one line can change collation outcomes globally.
- Duplicate/same comment keys across multiple characters imply tie behavior depends on physical line order.
- Coverage/version drift risk: Unicode additions may not be represented unless table is maintained.
- Mixed common/rare forms and variant mappings can introduce culturally unexpected sort behavior if not validated against locale expectations.
- Chunk-only view hides section headers (`LC_COLLATE` / `order_start`) and any macro context, so local edits here without full-file validation are unsafe.

**Study notes**
- Validate this chunk in full-file context before conclusions about final sort semantics.
- Check whether numeric comments are generated and whether monotonic grouping is intentional.
- If auditing behavior, test with `localedef` + `sort --locale` on representative character sets (common Han + extension blocks + variant forms).
- Prioritize diff discipline: treat this table as data, not hand-edited prose.

### Chunk 3: `chunk-bc36a719c1bc-00003-of-00018`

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

### Chunk 4: `chunk-bc36a719c1bc-00004-of-00018`

## CHUNK Notes: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (bytes 786432–1048576)

- **Purpose**
  - This chunk is part of a large glibc locale collation table for CJK characters using a **CNS11643 stroke-based ordering** scheme.
  - It maps many Unicode code points (BMP + supplementary planes) into a deterministic sort order.

- **Important symbols / configuration patterns**
  - Dominant entry form:  
    - ``<UXXXX> <UXXXX>;IGNORE;IGNORE;IGNORE # <numeric-key>``
  - Left token is the character being defined; first weight repeats the character token; secondary/tertiary/quaternary are `IGNORE`.
  - Trailing numeric comments (for example `# 2523411234`) appear to encode the stroke/radical ordering key used to maintain ordering.
  - Contains broad CJK coverage: common Han, extension blocks, compatibility ideographs (`<U2F...>`), and some PUA/compatibility code points (`<UF...>`).

- **Dependencies**
  - Parsed by glibc `localedef`/locale collation tooling (POSIX locale source syntax).
  - Depends on Unicode code point naming conventions (`<U...>` tokens) and glibc collation rule semantics for multi-level weights.

- **Integration role**
  - Acts as a reusable collation source fragment in locale generation, enabling stroke-order sorting behavior in locales that include/copy this table.
  - Provides stable ordering for dictionaries/indexing/search where stroke order is expected.

- **Risks / maintenance concerns**
  - Chunk begins/ends mid-content (starts with a truncated token and ends with a truncated line), so local reasoning must treat it as partial context.
  - Manual edits are high-risk: small ordering mistakes can silently alter sorting behavior across thousands of characters.
  - `IGNORE` on all non-primary levels reduces distinctions; behavior may differ from users expecting variant-sensitive collation.
  - Presence of compatibility/PUA code points can create interoperability edge cases across systems/fonts.

- **Study notes**
  - Validate meaning of the numeric comment key against other chunks or generator docs before changing ordering.
  - When auditing, check for:
    - duplicate keys with unintended tie behavior,
    - missing code points in expected ranges,
    - ordering continuity across chunk boundaries.
  - If changes are required, regenerate via upstream tooling (if available) rather than hand-editing rows.

### Chunk 5: `chunk-bc36a719c1bc-00005-of-00018`

## `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `bc36a719c1bc-00005-of-00018`)

- **Purpose (in this chunk):** Large collation mapping segment for CNS11643 stroke-based ordering in glibc locale data. Each entry binds a Unicode code point to a stroke-order key (in trailing `# ...` comment) and collation weight fields.
- **Observed record format:**  
  `<Uxxxx> <Uxxxx>;IGNORE;IGNORE;IGNORE # <numeric-stroke-key>`  
  with both BMP and supplementary code points (`<U0002....>` etc.). This chunk starts mid-stream (`GNORE # ...`), indicating byte-sliced extraction rather than a clean line boundary.
- **Important symbols/configuration:**
  - `"<U...>"` tokens: Unicode scalar references used by localedef syntax.
  - Repeated `;IGNORE;IGNORE;IGNORE`: secondary/tertiary/etc. levels suppressed for these entries; ordering is primarily driven by the lead weight + stroke key grouping in comments.
  - Trailing numeric keys: stroke-sequence codes (variable length), used as the stroke collation backbone.
  - High density of CJK ideographs, compatibility forms, extension planes, and variant-heavy clusters.
- **Dependencies:**
  - Parsed by glibc `localedef` as part of locale source compilation.
  - Depends on surrounding file context (section headers/rules not present in this chunk), likely `LC_COLLATE` scaffolding and related include/copy behavior elsewhere in the file.
  - Semantics rely on stable Unicode code point naming and glibc locale grammar.
- **Integration role:**
  - Acts as a data table segment within the full `cns11643_stroke` collation definition.
  - Supplies deterministic ordering for Traditional Chinese/CNS-oriented stroke sorting in libc-aware tools (`sort`, string collation APIs) once locale is generated.
- **Risks and maintenance concerns:**
  - **Boundary risk in chunked processing:** first token truncation (`GNORE`) shows why per-chunk validation can misread syntax unless reassembled.
  - **Data-entry fragility:** this is hand-maintained, high-volume mapping; single-digit/key mistakes can silently change sort order.
  - **Collision density:** many characters share similar stroke keys; correctness depends on consistent tie-breaking and full-table coherence.
  - **Coverage drift:** supplementary/rare ideographs are present; missing newer mappings elsewhere could create ordering gaps.
- **Study notes:**
  - Treat this as authoritative collation data, not algorithmic code.
  - For review, focus on pattern integrity (token grammar, key shape, monotonic grouping expectations) and compile-time validation (`localedef`) rather than manual semantic interpretation of individual ideographs.
  - Cross-check adjacent chunks for section boundaries and any non-`IGNORE` weight exceptions that alter comparison behavior.

### Chunk 6: `chunk-bc36a719c1bc-00006-of-00018`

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

### Chunk 7: `chunk-bc36a719c1bc-00007-of-00018`

## `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `chunk-bc36a719c1bc-00007-of-00018`)

- **Purpose**
  - This chunk is part of the `LC_COLLATE` tailoring table for Traditional Chinese Han characters, using CNS 11643 component/stroke ordering rather than Unicode code-point order.

- **Important symbols/configuration in scope**
  - Entry pattern is consistently: `<Uxxxx> <Uxxxx>;IGNORE;IGNORE;IGNORE # ...`.
  - The visible `#` suffixes are long numeric stroke/component codes (metadata for humans/source provenance), while collation fields keep only primary weight and ignore secondary/tertiary/quaternary levels.
  - The file (verified from header) is under:
    - `LC_COLLATE`
    - `copy "iso14651_t1_common"`
    - `reorder-after <BEFORE-LATIN>`
  - This chunk includes dense BMP + supplementary code points (`<U0002....>`), indicating broad Han coverage.

- **Dependencies**
  - Depends on `iso14651_t1_common` as base collation.
  - Data provenance in file header points to CNS 11643 open data/project.
  - Consumed by locale definitions that `copy "cns11643_stroke"`; verified usage in `locales/cmn_TW` (`LC_COLLATE`).

- **Integration role**
  - Feeds `localedef` locale compilation and determines sort/compare behavior for `cmn_TW` collation.
  - Acts as a large override layer on top of ISO 14651 ordering to enforce stroke-based Han ordering.

- **Risks**
  - Extremely large hand-maintained list: high risk of accidental omission, duplication, or misordering during edits.
  - Syntax is fragile; one malformed line can break locale compilation.
  - Chunk boundaries show truncation (`ORE;...` at start, incomplete trailing line at end), so partial-chunk review cannot validate local continuity alone.
  - Since non-primary levels are `IGNORE`, subtle tie behavior depends on primary ordering defined here; mistakes can silently change user-visible sort order.

- **Study notes**
  - Treat this as generated/source-driven data, not a good target for manual edits.
  - For auditing, focus on: line validity, ordering continuity across chunk boundaries, and whether new Unicode/CNS additions are present.
  - If behavior changes are suspected, diff by codepoint sequence and test with `cmn_TW` collation output rather than relying on comments alone.

### Chunk 8: `chunk-bc36a719c1bc-00008-of-00018`

### `sources/base-system/glibc/localedata/locales/cns11643_stroke` (CHUNK `chunk-bc36a719c1bc-00008-of-00018`)

**Purpose**
- This chunk is part of a large `LC_COLLATE`-style mapping table for CNS 11643 stroke-based ordering in glibc locale data.
- It assigns collation entries to many CJK code points (BMP + supplementary planes), including rare/extension ideographs.

**Important symbols/configuration in this chunk**
- Entry pattern is consistently:
  - ``<UXXXXXXXX> <UXXXXXXXX>;IGNORE;IGNORE;IGNORE # <numeric-code>``
- `IGNORE` in later collation levels indicates only the primary key is relevant here (secondary/tertiary/quaternary distinctions suppressed in this table section).
- The trailing numeric comment looks like a stroke-sequence/index key (inference from repeated digit patterns and radical clustering).
- The chunk is heavily grouped by shared numeric prefixes, suggesting ordering by radical/stroke pattern families.

**Dependencies and integration role**
- Parsed by glibc `localedef` as part of locale compilation.
- Likely referenced by one or more zh/collation locale sources via `copy`/include-style composition (exact caller not visible in this chunk).
- Acts as a foundational ordering table so user-visible sort order for Traditional-Chinese/CNS-related locales is deterministic.

**Risks / maintenance concerns**
- Any malformed line, bad code point token, or delimiter break can fail locale compilation.
- Duplicate or inconsistent stroke keys can produce unstable or linguistically incorrect sort order.
- Because many entries collapse non-primary levels to `IGNORE`, subtle distinctions depend entirely on primary weight correctness.
- Large surface area and dense numeric annotations make manual edits error-prone.

**Study notes**
- This segment contains many semantic clusters (e.g., speech, water, grass, wood, stone, vehicle-related components), consistent with stroke/radical-driven ordering.
- Includes many supplementary-plane code points (`<U0002....>`), so Unicode coverage is broad, not limited to common BMP Han.
- For deeper validation, next useful step is to inspect how this table is included by concrete locale definitions and whether tests compare expected sort order for representative CNS characters.

### Chunk 9: `chunk-bc36a719c1bc-00009-of-00018`

## CHUNK Notes: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (bytes `2097152-2359296`)

### Purpose
This chunk is a large collation table segment for CNS 11643 stroke-based ordering in glibc locale data.  
It enumerates Unicode code points (`<U....>`) with stroke-sequence metadata (in comments) used to define sort order for CJK characters.

### Important symbols / configuration patterns
- Entry shape is consistently:
  - `<Uxxxx> <Uxxxx>;IGNORE;IGNORE;IGNORE # <digit-sequence>`
- `IGNORE;IGNORE;IGNORE` indicates higher collation levels are suppressed here; ordering signal is effectively carried by the primary token sequence/position.
- Comment suffixes are long digit strings (mostly `1..5`), likely encoded stroke-shape sequences.
- There is a leading scalar `55215` at chunk start; likely a table marker/count/checkpoint in this source context.
- Character coverage in this chunk includes:
  - BMP CJK, Extension code points (`U+2xxxx` etc.),
  - compatibility forms (`U+F9xx`, `U+FAxx`),
  - many rare/variant Han forms.

### Dependencies
- Depends on glibc localedef/locale parser semantics for collation definitions.
- Depends on Unicode code point stability and CNS 11643 stroke classification conventions.
- Practically tied to other locale definition files that import/copy/use this collation data.

### Integration role
- Feeds generated locale collation data used by libc string collation APIs (e.g., locale-aware compare/transform) for Traditional Chinese stroke ordering variants.
- Acts as a canonical data table rather than algorithmic logic; correctness is data-quality driven.

### Risks
- High-volume hand-maintained table risk: silent ordering regressions from single-line edits.
- Duplicate/near-duplicate mappings and rare compatibility characters can cause hard-to-detect sort anomalies.
- `IGNORE` for multiple levels may collapse distinctions some consumers expect.
- Partial-chunk review cannot confirm global monotonicity/completeness or cross-chunk dedup consistency.

### Study notes
- Treat as declarative collation data, not executable logic.
- For deeper validation, script checks for:
  - duplicate code points,
  - ordering monotonicity by stroke-code comment,
  - unexpected gaps in related radical/stroke families,
  - consistency between base and compatibility ideographs.
- If modifying, use generated diffs plus locale collation regression tests (round-trip `strxfrm/strcoll` comparisons on representative CJK sets).

### Chunk 10: `chunk-bc36a719c1bc-00010-of-00018`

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

### Chunk 11: `chunk-bc36a719c1bc-00011-of-00018`

### File: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `00011/00018`)

**Purpose**
- This chunk is pure locale collation data for CNS 11643 stroke-based ordering, not executable logic.
- It enumerates many Han code points (BMP + supplementary planes) with collation elements in a repeated pattern:
  - ``<Uxxxx> <Uxxxx>;IGNORE;IGNORE;IGNORE # <numeric-sequence>``

**Important symbols / configuration in this chunk**
- **Code-point tokens**: `<U....>` entries identify Unicode characters being assigned an order slot.
- **Collation fields**: `;IGNORE;IGNORE;IGNORE` indicates higher collation levels are suppressed for these entries in this table segment.
- **Commented numeric sequences**: long digit strings after `#` appear to encode stroke-form/order metadata used to maintain stroke sorting order in source maintenance (comment-side annotation).
- Heavy coverage of CJK extension ranges (`U0002....`, `U0003....`) alongside BMP ideographs, showing this is a broad Traditional Chinese ordering table.

**Dependencies**
- Parsed by glibc locale tooling (`localedef`) as part of locale compilation.
- Depends on glibc locale source grammar and Unicode code-point notation conventions.
- Functionally tied to locales that select/include this collation definition (not inferable from this chunk alone which specific locale files do).

**Integration role**
- Provides deterministic sort/compare behavior for `strcoll`/`wcscoll`-style locale-aware ordering where CNS stroke collation is selected.
- Acts as a large static mapping table feeding generated locale archives; runtime behavior comes from compiled locale data, not this text file directly.

**Risks / maintenance concerns**
- **Data integrity risk**: any wrong code point, weight placement, or accidental edit changes lexical order globally.
- **Silent regressions**: `IGNORE`-heavy entries can hide subtle ordering mistakes until specific CJK sort cases are tested.
- **Duplication/conflict risk**: very large table size makes duplicate or inconsistent entries hard to spot manually.
- **Chunk boundary artifact**: this excerpt ends mid-line (`...;<U00024CD0> ...;IGN`), so full-file validation is required before judging syntax completeness.

**Study notes**
- Treat this as generated/curated collation corpus; edits should be minimal and tool-assisted.
- When reviewing, focus on:
  - local syntax validity per line,
  - duplicate code-point detection,
  - monotonic consistency of intended stroke-order comments,
  - downstream locale regression tests for CJK sorting behavior.

### Chunk 12: `chunk-bc36a719c1bc-00012-of-00018`

## Chunk Notes: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk 12/18)

### Purpose
This chunk is part of a very large locale collation table for **CNS 11643 stroke-based ordering** in glibc localedata.  
It maps many CJK code points (BMP + extensions/compatibility ideographs) into a deterministic sort order.

### Important symbols / configuration patterns
- Record shape is consistently like:  
  ``<UXXXX> <UXXXX>;IGNORE;IGNORE;IGNORE # <numeric-key>``
- `;IGNORE;IGNORE;IGNORE` indicates only the primary collation element is effectively used here, with later levels suppressed.
- The `#` numeric suffix appears to encode stroke/shape ordering metadata (likely maintainers’ key), and ordering in this file follows those keys.
- This chunk begins and ends mid-record (`ORE;...` at start, truncated `<U0002922E...` at end), confirming it is a partial view.

### Dependencies
- Parsed by glibc locale tooling (`localedef`/locale source parser).
- Depends on Unicode code point coverage (many Extension code points like `U+2xxxx` and compatibility forms).
- Consumed at runtime by locale-aware collation APIs (`strcoll`, `strxfrm`, wide-char equivalents) when this locale is active.

### Integration role
- Acts as raw collation data, not executable logic.
- Provides the stroke-order sort behavior for Traditional Chinese-related locale workflows in libc.
- Must remain globally consistent with adjacent chunks because ordering correctness is cross-file and sequential.

### Risks / maintenance concerns
- Chunk boundary truncation means local edits here can easily introduce malformed lines if not validated on full file.
- High density of near-duplicate forms and variant code points increases risk of accidental omission/duplication.
- If numeric comment keys are used as human-maintained ordering aids, silent drift between keys and actual line order is possible.
- Large inclusion of rare/extension ideographs makes regression hard to detect without automated checks.

### Study notes
- Treat this as data-model maintenance: validate with full-file parsing and collation tests, not spot edits.
- Useful checks: format linting, duplicate code point detection, monotonic key/order validation, and locale compile smoke test.
- This section heavily clusters by repeated numeric-key prefixes, which likely correspond to shared radicals/stroke families.

### Chunk 13: `chunk-bc36a719c1bc-00013-of-00018`

### CHUNK Notes: `cns11643_stroke` (partial view)

**Source file:** [sources/base-system/glibc/localedata/locales/cns11643_stroke](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/locales/cns11643_stroke)

- **Purpose**
  - This is a large `LC_COLLATE` dataset for Han ideograph sorting by component/stroke order (per file header), used to define deterministic collation order for CJK characters, including many Extension-plane code points.

- **What this chunk contains**
  - A dense run of collation entries in the form:
    - `<U...> <U...>;IGNORE;IGNORE;IGNORE # <numeric-sequence>`
  - The numeric comment suffixes are structured stroke/component keys (e.g., long digit strings), and this chunk is clearly deep in the table where many rare/complex ideographs are listed.
  - The chunk starts/ends mid-stream (first line is truncated), so it is not standalone-parseable by itself.

- **Important symbols/configuration (file-level context confirmed)**
  - `LC_COLLATE ... END LC_COLLATE`
  - `copy "iso14651_t1_common"`
  - `reorder-after <BEFORE-LATIN>`
  - Per-entry pattern uses `IGNORE` for later weight levels, with ordering effectively driven by the explicit sequence of entries and primary element.

- **Dependencies and integration role**
  - Base collation behavior is inherited from `iso14651_t1_common`.
  - In this repo, [sources/base-system/glibc/localedata/locales/cmn_TW:61](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/locales/cmn_TW:61) does `copy "cns11643_stroke"`, so this table is a direct collation provider for that locale.
  - Consumed by glibc locale build tooling (`localedef`) during locale generation.

- **Risks**
  - High-maintenance data file: manual edits are error-prone due to strict syntax and very large scale.
  - Chunk boundaries can obscure syntax issues (as seen by truncated boundary lines); full-file validation is required after edits.
  - Any reordering/regeneration can cause broad user-visible sort-order changes for Traditional Chinese text.

- **Study notes**
  - Treat this as generated/curated data rather than hand-authored logic.
  - When auditing behavior, verify via `cmn_TW` sort tests (sample lexicographic comparisons) instead of spot-reading table rows.
  - For change tracking, compare against upstream CNS11643 data source and glibc locale updates rather than ad hoc local edits.

### Chunk 14: `chunk-bc36a719c1bc-00014-of-00018`

## CHUNK Notes: `sources/base-system/glibc/localedata/locales/cns11643_stroke` (bytes `3407872-3670016`)

- **Purpose:** This chunk is a dense collation data table for CNS11643-related CJK characters in glibc locale data. It maps many Unicode code points (`<U...>`) into a stroke-based ordering table.

- **Important symbols/configuration:** Entries follow a repeated schema like  
  ``<UXXXX> <UXXXX>;IGNORE;IGNORE;IGNORE # <numeric-stroke-key>``.  
  Key parts visible here:
  - `<U...>` tokens: Unicode code points (BMP and many supplementary-plane ideographs).
  - `;IGNORE;IGNORE;IGNORE`: secondary/tertiary/etc. collation levels are suppressed in this dataset segment.
  - `# ...` numeric suffix: stroke-sequence key used for ordering (human-readable/maintainer-facing metadata; ordering appears driven by this dataset layout).

- **Dependencies:** By location/format, this file is part of glibc `localedata` and is consumed by locale compilation tooling (`localedef`) via locale definitions. The exact include/copy chain is not shown in this chunk.

- **Integration role:** Acts as foundational collation source data for locales that need CNS11643 stroke ordering. This is not executable logic; it is canonical static lookup/order content used at locale build/runtime for sort behavior.

- **Risks:**  
  - Manual edits can silently corrupt sort order.  
  - Duplicate/near-duplicate stroke keys across different code points can be intentional; accidental dedup/removal is dangerous.  
  - Very large surface area and rare code points make regression detection hard without collation tests.  
  - Commented stroke keys and actual locale behavior can drift if tooling or format expectations change.

- **Study notes:**  
  - Treat this as a data-driven collation table, not a transliteration map.  
  - Verify localedef grammar expectations before changing delimiters/fields.  
  - If auditing quality, focus on: ordering stability, duplicate handling, supplementary-plane coverage, and round-trip collation tests against known Chinese stroke-order cases.

### Chunk 15: `chunk-bc36a719c1bc-00015-of-00018`

### `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `00015/00018`)

- **Purpose (in this chunk):** Dense `LC_COLLATE` mapping data for CJK ideographs, assigning stroke-based collation keys to many Unicode code points (including BMP, Extension blocks, and compatibility forms).
- **Observed record shape:** Lines mostly follow  
  ``<Uxxxx> <Uxxxx>;IGNORE;IGNORE;IGNORE # <numeric-stroke-key>``  
  where the trailing numeric sequence appears to encode primary stroke/radical ordering.
- **Important symbols/configuration:**
  - `IGNORE;IGNORE;IGNORE` is consistent in this slice, implying secondary/tertiary/quaternary differences are suppressed here.
  - Repeated/parallel mappings exist for related forms (e.g., compatibility ideographs like `U2F9xx` alongside base forms).
  - Numeric keys vary in length and prefix, indicating broad ordering buckets.
- **Dependencies:** Consumed by glibc locale tooling (`localedef`) and runtime collation APIs (`strcoll`, `wcscoll`, sort behavior under matching locale). Also implicitly tied to Unicode code point inventory and locale source conventions.
- **Integration role:** Provides the bulk collation table entries used by the CNS11643 stroke-order locale definition; this directly affects system/userland sorting for Traditional Chinese text under that locale.
- **Risks / quality concerns:**
  - Chunk starts/ends mid-stream (first line appears truncated), so local validation must be done on full file.
  - High-volume manual table: typo risk in code points or stroke keys.
  - Duplicate or near-duplicate stroke keys can create unintuitive ties unless resolved elsewhere in file.
  - Unicode evolution risk: newly added ideographs may be missing or inconsistently weighted.
- **Study notes:**
  - Verify where this slice sits relative to `LC_COLLATE` headers, `order_start/order_end`, and any tie-break rules.
  - Cross-check representative pairs (base vs compatibility forms) to confirm intended equivalence behavior.
  - Run `localedef`/collation regression tests on full file after edits; chunk-only inspection is insufficient for semantic correctness.

### Chunk 16: `chunk-bc36a719c1bc-00016-of-00018`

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

### Chunk 17: `chunk-bc36a719c1bc-00017-of-00018`

## `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `00017/00018`)

### Purpose
This chunk is a **data-heavy collation table segment** for CNS 11643 stroke-based ordering in glibc locale data.  
It enumerates many CJK code points (BMP + supplementary planes) in a specific sequence that encodes sort order.

### Important Symbols / Configuration
- Entry pattern is consistently:
  - ``<UXXXXXXXX> <UXXXXXXXX>;IGNORE;IGNORE;IGNORE # <numeric stroke code>``
- `IGNORE;IGNORE;IGNORE` indicates non-primary collation levels are suppressed here; ordering is effectively driven by table position / primary mapping context.
- Trailing numeric comments (e.g. `# 352512...`) appear to be **stroke-sequence annotations** used for maintainability/verification, not executable logic.
- Includes many compatibility/extension code points (`U2xxxx`, `UFAxx`, etc.), showing broad Han coverage.

### Dependencies
- Consumed by glibc locale tooling (`localedef` + locale source parser) as part of `LC_COLLATE` construction.
- Depends on surrounding locale file structure (outside this chunk) for collation directives and section boundaries.

### Integration Role
- Serves as a **canonical sort-order dataset** for stroke-based Han collation in the glibc locale pipeline.
- Affects string sorting/comparison behavior for locale-aware operations (e.g., libc collation APIs and software relying on them).

### Risks
- High fragility: a single misplaced line changes effective collation order.
- Very large manual table raises risk of silent ordering regressions.
- Duplicate/near-duplicate ideograph variants can introduce subtle user-visible sort anomalies.
- This chunk ends mid-entry (`...;IGN`), which is expected for a chunked extract but must not be mistaken for file corruption.

### Study Notes
- Treat as **ordered data**, not algorithmic code.
- Validate changes with deterministic collation tests rather than visual inspection.
- If researching behavior differences, diff by line position and code point, then map to affected Han ranges/variants.

### Chunk 18: `chunk-bc36a719c1bc-00018-of-00018`

### `sources/base-system/glibc/localedata/locales/cns11643_stroke` (chunk `...00018-of-00018`)

**Purpose**
- Final segment of the locale collation table for CNS 11643 stroke-based ordering in glibc localedata.
- Enumerates many CJK code points (BMP + supplementary planes) with explicit collation entries, then terminates the collation block.

**Important symbols / configuration in this chunk**
- Repeated entry form: ``<UXXXXXXXX> <UXXXXXXXX>;IGNORE;IGNORE;IGNORE``.
- Trailing `# ...` numeric strings appear to be stroke-sequence metadata/comments (not active syntax in collation evaluation).
- Control terminators: `reorder-end` and `END LC_COLLATE` indicate closure of the reorder list and the full LC_COLLATE section.
- Chunk begins mid-line (`ORE;IGNORE;IGNORE ...`), indicating this is a partial view boundary, not necessarily file corruption.

**Dependencies**
- Parsed by glibc `localedef` locale grammar for `LC_COLLATE`.
- Depends on Unicode code point repertoire support (including non-BMP scalar values like `<U0002....>`).
- Semantically tied to CNS11643 stroke-order conventions encoded in this table.

**Integration role**
- Acts as data (not executable logic) feeding locale collation generation.
- This tail section finalizes ordering definitions; without `reorder-end`/`END LC_COLLATE`, locale build/parse would be incomplete.

**Risks**
- High maintenance risk: massive manual table, easy to introduce ordering mistakes or duplicates.
- `IGNORE` at multiple levels reduces tie-break channels; ordering correctness relies heavily on primary sequence correctness.
- Dense supplementary-character coverage increases risk of subtle omissions when updating Unicode/CNS mappings.

**Study notes**
- Validate with `localedef` parse tests after any edits, especially around end markers.
- If auditing sort behavior, focus on comment stroke codes versus actual entry order to ensure the declared sequence matches intended stroke collation.
- This chunk is mainly a terminal data block; structural correctness is concentrated in the last two control lines.
