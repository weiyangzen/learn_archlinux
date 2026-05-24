## CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/GB18030` (chunk-be0ecfa6bdaa-00013-of-00016)

- **Purpose in this chunk:** maps high-plane Unicode code points to GB18030 multibyte sequences, mainly 4-byte forms (`/x.. /x.. /x.. /x..`).
- **What this slice mainly contains:**
- Emoji/symbol mappings around `U+1F30E` onward (weather, food, people, transport, UI symbols, etc.).
- Alchemical symbols `U+1F700..U+1F773`.
- Very large contiguous CJK Extension ranges using range syntax like `<U00020000>..<U0002A6D6> ... <CJK>`.
- CJK compatibility ideographs starting at `U+2F800` mapped one-by-one.
- **Important syntax/symbols:**
- `<UXXXXXXXX>` and `<UXXXXXXXX>..<UYYYYYYYY>` = Unicode scalar or range.
- `/xNN/xNN/xNN/xNN` = GB18030 byte sequence.
- `<CJK>` label marks bulk Han-range entries rather than named characters.
- **Configuration/data pattern:** this part is primarily data-table driven; no logic, but ordering and exact byte alignment are critical.
- **Dependencies/integration role:**
- Consumed by glibc locale/charmap tooling (e.g., `localedef`/iconv table generation path).
- Feeds runtime conversions for GB18030 locales and `iconv` transformations (Unicode ↔ GB18030).
- **Notable observations in this chunk:**
- Repeated block appears for alchemical entries (`U+1F737..U+1F74C`) in this excerpt; may be intentional in full file context or a duplication artifact to verify.
- Chunk ends mid-entry at `U+2F936`, so completeness can’t be judged from this slice alone.
- **Risks:**
- Off-by-one/range-boundary mistakes in massive `<CJK>` ranges can silently break conversion correctness.
- Duplicate/conflicting mappings can cause ambiguous reverse conversion behavior.
- Manual edits are high-risk due to sheer table size and dense sequential structure.
- **Study notes:**
- Validate this region with round-trip tests (`UTF-8 -> GB18030 -> UTF-8`) for sampled emoji, Extension B code points, and `U+2F8xx` compatibility ideographs.
- Diff neighboring chunks to confirm whether repeated alchemical lines are true duplicates or chunk-overlap artifacts.

