## Chunk Notes: `sources/input/fcitx5/src/modules/unicode/charselectdata` (bytes `3670016-3932160`)

- **Purpose (inferred):** This chunk is opaque binary table data for Fcitx5 Unicode character selection (`unicode` module), likely part of a precomputed lookup/index structure rather than source logic.
- **Observed structure:** The region is dominated by fixed-looking numeric patterns, frequent `0x00` separators, and repeated tuple-like runs. There are no readable identifiers, comments, or plain-text labels in this slice.
- **Important symbols/configuration:** No explicit symbols, constants, or config keys are recoverable from this chunk alone. The only actionable “structure hints” are recurring record boundaries and monotonic/clustered numeric values.
- **Dependencies:** Usable only with the corresponding parser/loader in Fcitx5’s Unicode module. Data format is tightly coupled to the code that generated and reads `charselectdata`.
- **Integration role:** Likely a runtime lookup backend (e.g., index pages/offset tables) used to power fast Unicode character search/navigation in the char selector UI.
- **Risks:**
  - Format coupling risk: parser/generator mismatch can silently break lookups.
  - Portability risk: potential endianness/word-size assumptions in binary decoding.
  - Maintainability risk: binary diffs are non-reviewable; regressions are hard to inspect manually.
  - Integrity risk: any byte corruption in this dense table can misalign downstream records.
- **Study notes / next steps:**
  - Locate the reader/parser implementation for `charselectdata` to confirm record layout and header/magic expectations.
  - Locate the data-generation script/tool in the Fcitx5 build pipeline to map this offset range to logical sections.
  - Validate whether this range is index-only vs payload by checking for referenced string pool offsets in adjacent chunks.
