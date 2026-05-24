## Chunk Notes: `sources/base-system/glibc/localedata/locales/iso14651_t1_common` (bytes 262144–524288)

### Purpose
This chunk is a large collation symbol/ordering table segment. It maps symbolic tokens like `<S1F600>` to Unicode character names and places them in a strict sequence used by glibc locale collation data (ISO 14651 template style).

### Important symbols / configuration structure
- Entries use the form `<SHEXCODE> % UNICODE NAME`.
- Ordering is the key “configuration”: sequence position defines collation behavior.
- This chunk includes:
  - Extended symbol blocks (musical notation, Mahjong/domino/playing cards, emoji, arrows, alchemical signs, signwriting, ideographic description chars, currency signs, etc.).
  - Group boundary markers: `<BEFORE-LATIN>`, `<AFTER-LATIN>`, plus per-letter anchors like `<BEFORE-A> ... <AFTER-A>`.
  - Large script sections: Latin variants, Greek/Coptic/Cyrillic/Glagolitic/Georgian/Armenian/Hebrew/Phoenician/Samaritan/Arabic/Syriac/Mandaic/Thaana/N’Ko/Tifinagh/Ethiopic/Indic scripts/Tibetan and others.

### Dependencies
- Depends on Unicode codepoint repertoire and naming consistency.
- Consumed by glibc locale collation build pipeline (`localedef`/locale source processing).
- Semantically tied to neighboring chunks/files in the same collation template (this is only a partial view).

### Integration role
- Serves as a shared, language-agnostic collation backbone for many locale definitions.
- The `<BEFORE-*>` / `<AFTER-*>` anchors indicate where script-specific ordering interleaves with baseline Latin ordering.

### Risks
- Highly order-sensitive: a single misplaced line can change sort order across locales.
- Unicode-version drift risk: missing/new code points can make ordering stale or inconsistent.
- Partial-chunk review risk: cannot verify full-table continuity, duplicates, or cross-chunk anchor correctness from this slice alone.

### Study notes
- This segment transitions from symbol-heavy ranges into detailed alphabetic/script ordering.
- Latin section is not just ASCII letters; it explicitly includes IPA/phonetic/epigraphic/historic variants.
- Many non-Latin scripts are represented with both base letters and dependent vowel/virama/subjoined signs, implying collation handles orthographic components, not only standalone letters.
