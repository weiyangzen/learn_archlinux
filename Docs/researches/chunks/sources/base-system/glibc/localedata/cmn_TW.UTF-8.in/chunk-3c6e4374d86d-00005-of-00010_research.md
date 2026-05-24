## File: `sources/base-system/glibc/localedata/cmn_TW.UTF-8.in` (chunk `3c6e4374d86d-00005-of-00010`)

**Purpose**
- This chunk is part of a very large per-character mapping table used by the `cmn_TW.UTF-8` locale source.
- Entries map a literal character to its Unicode code point, with a numeric sequence in a trailing comment (e.g., `字 ; <U....> # 444251...`), which appears to encode stroke-based ordering metadata.

**Important symbols / format**
- Record pattern in this chunk is consistently: `CHAR ; <UXXXXXXXX> # DIGITS`.
- `<U...>` uses Unicode scalar notation (BMP and supplementary planes both present, e.g. `U0002xxxx`).
- `#` introduces the numeric sequence; parser-visible locale syntax is before `#`, while these digits are metadata/comment text.
- Chunk starts with an orphan numeric line (`3533344554`), indicating this chunk begins mid-stream (boundary artifact), not at a logical section start.

**Observed structure in this chunk**
- Strong clustering by shared numeric prefixes (`433...`, `444...`, `445...`, etc.), suggesting grouped ordering blocks.
- Mix of traditional/simplified and compatibility/extension ideographs is visible in the same region.
- The file is data-dense and mechanically structured; no procedural logic appears in this chunk.

**Dependencies**
- Integrated into glibc localedata build/test flow: `cmn_TW.UTF-8` is listed in localedata `Makefile` `test-input` and `LOCALES` sets.
- Depends on strict UTF-8 text integrity and exact locale-source line syntax.
- Consumed by locale generation tooling (glibc localedef pipeline), not by runtime code directly.

**Integration role**
- Acts as core collation/source data for generating the `cmn_TW.UTF-8` locale artifacts used in tests and locale installation outputs.
- This chunk contributes the mid-table character ordering/mapping coverage rather than headers or control blocks.

**Risks / review focus**
- Boundary truncation risk in chunked review: first token is incomplete context.
- Manual edits are high-risk due file size/regularity; small syntax errors can invalidate locale compilation.
- Ordering regressions are hard to spot in review because many entries differ only in long numeric tails.
- Supplementary-plane code points and compatibility forms increase chance of accidental duplicate/misordered entries.

**Study notes**
- For future analysis, treat this as declarative data and parse with a strict line regex.
- Validate any edits by rebuilding locale data and running localedata tests that include `cmn_TW.UTF-8`.
- If deeper semantics of the numeric sequences are needed, inspect earlier file sections (outside this chunk) for explanatory comments or generator provenance.
