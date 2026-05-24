### CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/JOHAB` (chunk `...00003-of-00003`)

- **Purpose**
  - Final portion of the glibc `JOHAB` charmap table: maps Unicode code points (`<U....>`) to JOHAB 2-byte code units (`/xHH/xHH`) for conversion/localization tooling.

- **Important symbols / configuration**
  - Continues Hangul syllable mappings (e.g., `UD73F`..`UD7A3`) and then large non-Hangul blocks.
  - Includes explicit mappings for:
    - East Asian punctuation/symbols (`U3000` block, math symbols, arrows, fullwidth ASCII forms),
    - Hangul Jamo compatibility letters (`U3164`..`U318E`),
    - Roman numerals, Greek, box drawing, unit symbols, Hiragana/Katakana, Cyrillic,
    - Extensive CJK ideograph mappings (many labeled `<CJK>`),
    - CJK compatibility ideographs (`UF900`..`UFA0B` etc.).
  - Terminates mapping with `END CHARMAP`.
  - Width config at end:
    - `WIDTH`
    - `<U3133>...<U8A70> 2`
    - `END WIDTH`

- **Dependencies**
  - Consumed by glibc locale toolchain (`localedef`/charmap parser) and charset conversion paths that rely on charmap definitions.
  - Depends on strict POSIX/glibc charmap syntax correctness (`<U...>`, byte escapes, section delimiters).

- **Integration role**
  - Provides the concrete Unicode↔JOHAB mapping data that locale generation and text conversion use for Korean legacy encoding support.
  - `WIDTH` section informs character display width decisions (here, a broad range forced to width 2).

- **Risks / correctness concerns**
  - Data-file risk is primarily **mapping accuracy**: any wrong codepoint/byte pair silently corrupts conversion.
  - The broad width range may diverge from other width policies in mixed environments.
  - Many entries use generic `<CJK>` labels, so semantic verification must rely on codepoint/byte correctness, not names.
  - From this chunk alone, full-file coverage/uniqueness cannot be proven.

- **Study notes**
  - This chunk is the file tail; structural anchors are `END CHARMAP` and the final `WIDTH` block.
  - For auditing, focus on:
    - compatibility ideograph mappings (`UF9xx`/`UFA0x`),
    - transition points between script blocks,
    - consistency of lead-byte regions (`/xd9`..`/xf9`) and gaps in trail-byte slots.
