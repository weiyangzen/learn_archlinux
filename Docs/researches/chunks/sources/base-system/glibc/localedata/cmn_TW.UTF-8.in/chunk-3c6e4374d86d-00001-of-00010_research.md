### `sources/base-system/glibc/localedata/cmn_TW.UTF-8.in` (chunk `00001/00010`)

**Purpose**
- This chunk is a large lexical table of Han characters and related symbols for the `cmn_TW.UTF-8` locale.
- Each entry maps a displayed character to a Unicode scalar (`<U...>`) plus a numeric key in a comment (for example `# 1`, `# 11234`, etc.).
- The numeric key pattern strongly suggests a stroke-shape/stroke-order collation key (not simple code-point order).

**Important symbols / configuration visible in this chunk**
- Entry format: `字形 ; <Uxxxx> # key`
- Unicode notation includes:
  - BMP code points (`<U4E00>`)
  - Supplementary-plane code points (`<U0002....>`)
  - Compatibility ideographs and variants (`<UFA..>`, `<U2F8..>`, etc.)
- The table includes radicals, common Hanzi, variants, simplified/traditional forms, and many rare characters.

**Dependencies**
- Depends on glibc locale tooling/parsers that read locale source files (`localedef` path in build/install workflows).
- Depends on UTF-8/Unicode handling end-to-end (input encoding must preserve all characters and non-BMP entries).
- Depends on the rest of the locale definition (other sections/chunks not shown) where this table is referenced.

**Integration role**
- Provides collation/sort ordering data for Chinese (`cmn_TW`) behavior in libc locale operations.
- Likely impacts `strcoll`, `wcscoll`, locale-aware sorting/grouping, and any app relying on system collation under this locale.

**Risks**
- High maintenance risk: huge manual table is easy to corrupt (wrong code point, wrong key, duplicate/missing items).
- Encoding risk: non-BMP or compatibility characters can be mangled by editors/tools not Unicode-safe.
- Behavioral risk: small key changes can cause broad, user-visible ordering regressions.
- Consistency risk across chunks: ordering/key scheme must remain globally coherent.

**Study notes**
- Confirm exact semantic of the numeric key in later sections (likely stroke-based collation weight).
- Validate whether table is authoritative or generated from an upstream dataset/script.
- If auditing changes, use strict diff tooling and automated collation regression checks on representative Chinese wordlists.
