### Chunk Notes: `sources/base-system/glibc/localedata/charmaps/GB18030` (bytes 0–262144)

**Purpose**
- Defines the GB18030 charmap used by glibc localedata: Unicode code points (`<Uxxxx>`) mapped to encoded byte sequences (`/x..`), plus character names/comments.
- Establishes encoding properties at top of file:
  - `<code_set_name> GB18030`
  - `<mb_cur_min> 1`
  - `<mb_cur_max> 4`
  - `%` as comment char, `/` as escape char.

**Important symbols/configuration seen in this chunk**
- `CHARMAP` section is a flat mapping table.
- ASCII range (`U0000`–`U007F`) maps to single-byte values `0x00`–`0x7f`.
- Many non-ASCII mappings use:
  - 2-byte forms (e.g. `/xa1/...`, `/xa6/...`, `/xa7/...`, `/xa8/...`)
  - 4-byte forms (e.g. `/x81/x30/.../...`) heavily used for extended coverage.
- `<UNASSIGNED>` entries are explicitly represented for code points without assigned characters at the snapshot used by this file.
- This chunk spans large script coverage: Latin extensions, combining marks, Greek/Coptic, Cyrillic, Armenian, Hebrew, Arabic, Indic scripts, Thai/Lao, Tibetan, Myanmar, Georgian, Hangul Jamo, Ethiopic, etc.

**Dependencies**
- Depends on glibc charmap syntax and parser expectations (localedata format).
- Semantically depends on Unicode code point identity and GB18030 byte mapping rules/tables.
- By path/context, likely consumed by locale generation tooling (`localedef`) and conversion/runtime components that use compiled charmaps.

**Integration role**
- Serves as a foundational mapping source for GB18030-based locale and charset conversion behavior.
- Locale definitions that reference this charmap inherit these exact byte/code-point correspondences.
- Critical for round-trip conversion correctness between Unicode and GB18030 in libc-driven workflows.

**Risks / correctness concerns**
- High fragility: a single wrong byte sequence can cause silent mojibake or failed round-trips.
- Mixed-width encoding (1/2/4 bytes) increases parser/validator complexity.
- `<UNASSIGNED>` handling must be consistent with conversion policy (reject/substitute).
- Chunk is partial and ends mid-entry (`<U1353> ... /x81/x33/xd9/x`), so full-table validation is not possible from this slice alone.

**Study notes**
- Validate later chunks for:
  - completion of truncated entries and `END CHARMAP`,
  - duplicate/conflicting mappings,
  - monotonic/expected progression in 4-byte sequences,
  - consistency of legacy 2-byte mappings vs 4-byte fallback coverage.
- Useful targeted checks: round-trip tests for representative scripts (CJK, Arabic, Indic, Hangul Jamo, Ethiopic) and boundary points around `<UNASSIGNED>` gaps.
