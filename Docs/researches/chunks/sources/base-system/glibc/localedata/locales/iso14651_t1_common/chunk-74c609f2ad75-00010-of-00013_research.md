## `sources/base-system/glibc/localedata/locales/iso14651_t1_common` (chunk `00010/00013`)

### Purpose
This chunk is a large `LC_COLLATE` rule table segment for non-Latin scripts in glibc’s ISO 14651 collation source. It maps Unicode code points (and multi-code-point sequences) to collation elements so sorting/search comparisons behave consistently across many writing systems.

### Important symbols / configuration observed
- Entry form:  
  `"<codepoint-or-sequence> <sort-symbols>;<primary>;<secondary>;<normalized-form> % comment"`
- Frequent collation markers:
  - `<BASE>`: base collation level.
  - `<MIN>`: lowercase/minimal form level.
  - `<CAP>`: uppercase/capital relation (seen in Cherokee/Osage pairs).
  - `<COMPAT>`: compatibility mapping/equivalence.
  - `<AFIN>`: final-form distinctions.
  - `<VRNT1>`, `<VRNT2>`: variant glyph/form ordering.
- Script-scoped blocks with explicit boundaries:
  - `order_end` / `order_start <TIBETAN> ...`
  - later `order_start <MYANMAR> ...`
- Many multi-code-point contractions/expansions:
  - Canonicalized vowel constructions (e.g., Thai/Lao preposed vowels).
  - Compatibility decomposition/composition entries.
  - Script-specific complex signs (virama/medial/final/tone combinations).

### Dependencies and integration role
- Consumed by glibc locale generation (`localedef`) as part of the shared collation backbone for locales.
- Depends on stable Unicode naming/code point assignments and script behavior conventions.
- Integrates with surrounding chunks to form the full cross-script collation table; this chunk is not standalone logic.

### Risks / maintenance concerns
- High risk of silent regressions from tiny edits due to dense, repetitive mappings.
- Multi-code-point rules are order-sensitive; misordering can break expected collation for Thai/Lao/Tibetan/Myanmar-family scripts.
- Mixing `<MIN>`, `<CAP>`, and `<COMPAT>` levels can unintentionally change case/compatibility equivalence behavior.
- Script boundary markers (`order_start`/`order_end`) are structural; misplacement can corrupt downstream parse/ordering.

### Study notes
- Validate understanding of the collation grammar first (`<Sxxxx>`, level fields, contractions).
- For this chunk, focus review on:
  1. Thai/Lao preposed vowel reordering entries.
  2. Tibetan/Myanmar block transitions around `order_start`.
  3. Case-pair mappings in Cherokee/Osage (`<MIN>` ↔ `<CAP>` relationships).
  4. Compatibility-only mappings (`<COMPAT>`) vs canonical/base mappings.
