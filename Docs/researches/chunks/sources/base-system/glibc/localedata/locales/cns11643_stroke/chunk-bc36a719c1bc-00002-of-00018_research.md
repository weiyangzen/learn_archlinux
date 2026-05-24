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
