## `sources/base-system/glibc/localedata/charmaps/GB18030` (chunk `00006/00016`)

- **Purpose:** This chunk is part of glibc’s GB18030 charmap table, mapping Unicode code points (`<Uxxxx>`) to encoded GB18030 byte sequences (shown as `/xHH/...`) for CJK text conversion.
- **What this chunk covers:** It spans mostly CJK mappings from roughly `U762E` through `U936E` (mid-file), including ideographs/radicals and many Chinese-script ranges (for example parts of `U7Exx`, `U8Bxx`, `U8Dxx`, `U8Fxx`, `U90xx`, `U91xx`).
- **Important symbols/configuration:**
  - `<Uxxxx>`: Unicode scalar key.
  - `/xHH` tokens: output bytes in GB18030 code space (2-byte entries are dominant in this chunk).
  - `<CJK>`: classification tag for these mappings.
- **Pattern notes:** Large contiguous byte blocks (`/xb0/...`, `/xb1/...`, etc.) are interleaved with special mapped values (`/xf1/...`, `/xed/...`, `/xe7/...`, etc.), indicating mixed primary table rows plus extension/supplement entries.
- **Dependency surface:** Consumed by glibc locale/charmap tooling (`localedef`/iconv generation paths). Correctness depends on strict compatibility with GB18030 mapping rules and Unicode codepoint identity.
- **Integration role:** This is data, not logic, but it is critical infrastructure for runtime encoding/decoding, collation inputs, and locale correctness in Chinese environments.
- **Risks in this region:**
  - Duplicate or conflicting mappings can cause round-trip conversion failures.
  - Off-by-one edits in dense contiguous ranges are easy and high impact.
  - Format sensitivity (angle-bracket codepoint token + byte escape syntax + tag) means minor text corruption can break parsers.
  - Chunk starts mid-line (`2D> ...`), so boundary artifacts should not be mistaken for file errors without full-file validation.
- **Study notes:** When reviewing, verify bijection/round-trip behavior for representative points in each visible block (especially around transitions like `U89C1`, `U8BA0`, `U8D1D`, `U8F66`) and confirm no accidental drift in contiguous byte runs.
