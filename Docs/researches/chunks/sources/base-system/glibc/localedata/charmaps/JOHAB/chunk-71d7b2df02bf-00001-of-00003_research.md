## CHUNK Notes: `sources/base-system/glibc/localedata/charmaps/JOHAB` (chunk 1/3)

**Purpose**
- Defines the GNU libc charmap for the `JOHAB` encoding (Korean), mapping Unicode code points (`<UXXXX>`) to encoded byte sequences (`/xHH` or `/xHH/xHH`).
- Serves as input data for locale/charset tooling, not executable logic.

**Important symbols / configuration**
- Header directives:
  - `<code_set_name> JOHAB`
  - `<comment_char> %`
  - `<escape_char> /`
  - `<mb_cur_min> 1`, `<mb_cur_max> 2` (mixed single-byte and double-byte encoding)
- Provenance note: generated from `mappings/eastasia/johab.txt` (Unicode CDROM source), indicating machine-generated mapping tables.
- `CHARMAP` block content in this chunk:
  - ASCII/control region (`U+0000..U+007F`) mostly 1-byte passthrough.
  - Notable compatibility mapping: `U+20A9 WON SIGN` at `/x5c` (instead of ASCII backslash).
  - Large contiguous Hangul Jamo/syllable mappings, starting with compatibility Jamo and then many precomposed Hangul syllables (`U+AC00` onward), continuing through this partial chunk.

**Dependencies / format coupling**
- Depends on glibc localedata charmap grammar and tools that parse it (e.g., locale build pipeline).
- Depends conceptually on Unicode↔JOHAB mapping source consistency.
- Data is tightly coupled to iconv/locale behavior for JOHAB conversions.

**Integration role**
- Used by libc locale/encoding infrastructure to compile or provide charset conversion tables.
- Critical for correct Korean text round-trip behavior in legacy JOHAB environments.

**Risks**
- High regression risk from manual edits: this is dense generated data where one byte change can silently corrupt conversions.
- The `0x5C` Won-sign mapping can break assumptions in software expecting backslash semantics.
- Because this is chunk 1/3 and ends mid-entry, completeness/uniqueness of mappings cannot be validated from this chunk alone.

**Study notes**
- Treat as generated artifact; prefer regenerating from authoritative mapping sources over hand-editing.
- For validation, later compare all chunks for:
  - duplicate byte sequences,
  - unmapped gaps for expected JOHAB ranges,
  - round-trip tests (`Unicode -> JOHAB -> Unicode`) on Hangul and ASCII edge cases.
