### `sources/base-system/glibc/localedata/locales/iso14651_t1_common` (CHUNK `chunk-74c609f2ad75-00008-of-00013`)

- **Purpose**
  - This chunk is part of glibc collation data (ISO/IEC 14651-style tailoring), mapping Unicode code points and sequences to sortable collation elements.
  - It defines how letters/variants compare for locale-aware operations (indirectly used by `strcoll`, `strxfrm`, and locale generation).

- **Important symbols/configuration in this chunk**
  - Entry pattern: code point/sequence + symbolic base + weight classes + canonical target/comment, e.g. `;<BASE>;<MIN>/<CAP>/<COMPAT>/...`.
  - Frequent weight tags: `<BASE>`, `<MIN>`, `<CAP>`, `<COMPAT>`, `<FONT>`, `<CIRCLE>`, `<SQUARED>`, `<MNN>`, `<MNS>`, `<AFIN>`.
  - Diacritic/composition markers: `<AIGUT>`, `<GRAVE>`, `<CARON>`, `<TREMA>`, `<MACRO>`, `<POINS>`, etc.
  - Script section boundaries appear via `order_end` / `order_start` (here transition from Latin to Greek, then Cyrillic, then Glagolitic/Coptic ranges).
  - Contains many decomposition-style mappings (`"<S....><S....>"`) for ligatures/digraphs and compatibility forms.

- **What this chunk specifically covers**
  - Large Latin block: small and capital letters (`l` onward through `z`, then `A` onward), including accented forms, historic letters, phonetic/IPA variants, and compatibility forms (circled/squared/math alphabets).
  - Greek block starts (`<GREC>`): alpha through omega families, including tonos/oxia/varia/perispomeni, psili/dasia, ypogegrammeni/prosgegrammeni, symbol variants (theta/phi/pi/etc.), and math styled Greek.
  - Cyrillic block starts (`<CYRIL>`): extensive base and historical/extended letters plus combining Cyrillic forms.
  - Glagolitic/Coptic-related entries begin near the end of visible chunk.

- **Dependencies and integration role**
  - Depends on symbolic collation atoms (`Sxxxx`, weight tokens, accent tokens) defined elsewhere in the same collation source set.
  - Consumed by glibc locale build tooling (`localedef`) to produce binary locale collation tables.
  - Acts as a shared foundational collation mapping used by locale definitions that import ISO 14651 common ordering.

- **Risks / maintenance concerns**
  - High risk of regression from small edits: changing one mapping can alter sort order across many locales.
  - Compatibility/variant mappings (ligatures, math alphabets, circled/squared forms) are easy to misweight and can create unexpected equalities/order shifts.
  - Sequence-based entries must stay consistent with normalization/decomposition expectations.
  - This is a partial chunk and ends mid-entry (`<U2C55> <`), so conclusions are limited to visible lines.

- **Study notes**
  - Track collation semantics by reading columns as: **primary base letter** -> **secondary/tertiary modifiers** -> **case/compat/font class**.
  - Verify changes around `order_start` boundaries carefully; cross-script ordering is explicitly staged.
  - For review/testing, focus on representative pairs: base vs accented, small vs capital, compatibility forms vs canonical forms, and script boundary behavior.
