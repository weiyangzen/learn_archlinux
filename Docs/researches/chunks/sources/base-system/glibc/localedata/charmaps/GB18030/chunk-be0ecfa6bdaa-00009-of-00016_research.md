### CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/GB18030` (bytes `2097152-2359296`)

**Purpose**
- This chunk is a table segment of the GB18030 charmap mapping Unicode Hangul syllables to GB18030 4-byte sequences.
- It is data-only (no logic), used for encoding/decoding between Unicode and GB18030 in glibc locale tooling.

**Important symbols / configuration patterns**
- Entry format is consistent:  
  - `<Uxxxx>` = Unicode code point symbol  
  - `/xNN/xNN/xNN/xNN` = GB18030 byte sequence  
  - trailing name = character name (e.g., `HANGUL SYLLABLE ...`)
- The mappings are largely monotonic in both Unicode codepoint order and byte-sequence order.
- This span covers a large Hangul range (starts near `UC052` and runs through `UD494` in this partial view), including many romanized syllable series (`BB...`, `S...`, `J...`, `K...`, `T...`, `P...` etc.).
- Chunk ends mid-line (`HANGUL SYLLABL`), confirming this is an incomplete slice of a larger contiguous table.

**Dependencies**
- Consumed by glibc `localedef`/locale infrastructure when building charmaps.
- Indirectly affects iconv/gconv conversion behavior for GB18030 locales.
- Depends on strict charmap syntax and complete file context (headers/metadata are outside this chunk).

**Integration role**
- Acts as authoritative lookup data for Hangul codepoints in GB18030.
- Integrates with the rest of the same file to provide full Unicode coverage expected by GB18030 mappings.

**Risks**
- Any single-byte typo, missing line, or duplicate codepoint can silently corrupt round-trip conversion.
- Ordering mistakes can break expected table consistency and tooling assumptions.
- Because this is a partial chunk, validation must occur against the full file (not this slice alone).

**Study notes**
- Treat this as generated/curated canonical mapping data; avoid manual edits unless absolutely necessary.
- If auditing, use automated checks for:
  - duplicate `<Uxxxx>` keys
  - duplicate byte sequences
  - monotonic progression gaps
  - parse validity at chunk boundaries.
