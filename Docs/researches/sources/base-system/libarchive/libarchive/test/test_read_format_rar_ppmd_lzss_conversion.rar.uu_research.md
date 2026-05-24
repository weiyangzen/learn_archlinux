# Research: sources/base-system/libarchive/libarchive/test/test_read_format_rar_ppmd_lzss_conversion.rar.uu

Source group: `group-003665-cc8324442953`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/test/test_read_format_rar_ppmd_lzss_conversion.rar.uu`

- **Purpose:** ASCII `uuencode` wrapper for a large crafted RAR fixture used by libarchive tests targeting the **PPMd/LZSS conversion path** (from filename).
- **Important symbols/configuration:**
  - `begin 644 ...` / `end` => uuencoded file container.
  - Output filename inside header: `test_read_format_rar_ppmd_lzss_conversion.rar`.
  - Payload starts with bytes consistent with RAR signature (`Rar!\x1A\x07`), then very large binary corpus.
- **Dependencies:** Consumed by test harness code that decodes `.uu` fixtures and feeds the resulting `.rar` into RAR reader tests.
- **Integration role:** Regression corpus file; no executable logic, but critical for deterministic parser coverage.
- **Risks:** Easy to accidentally re-encode/line-wrap/corrupt during edits; any byte drift can invalidate the regression scenario.
- **Study notes:** Treat as immutable binary fixture. If behavior changes, diff decoded bytes and verify uu line-length/terminator correctness before debugging parser logic.

## `sources/base-system/libarchive/libarchive/test/test_read_format_rar_ppmd_use_after_free.rar.uu`

- **Purpose:** Minimal crafted RAR `.uu` fixture aimed at a **PPMd use-after-free** test case (from filename).
- **Important symbols/configuration:**
  - `begin 644 ...` / `end`.
  - Output filename: `test_read_format_rar_ppmd_use_after_free.rar`.
  - Short payload with repeated header-like chunks; appears intentionally malformed/truncated.
- **Dependencies:** Same decode-and-run path as other libarchive test fixtures.
- **Integration role:** Negative/security regression input for memory-lifetime handling in RAR PPMd code paths.
- **Risks:** Extremely fragile corpus; tiny byte edits can stop reproducing the bug or change failure mode.
- **Study notes:** Keep fixture byte-exact; pair investigation with sanitizer/ASan-enabled test runs to confirm UAF protection remains effective.

## `sources/base-system/libarchive/libarchive/test/test_read_format_rar_ppmd_use_after_free2.rar.uu`

- **Purpose:** Second variant of crafted RAR fixture for **PPMd use-after-free** behavior (`use_after_free2`), likely covering a distinct parser state.
- **Important symbols/configuration:**
  - `begin 664 ...` / `end` (different mode than nearby fixtures).
  - Output filename: `test_read_format_rar_ppmd_use_after_free2.rar`.
  - Contains conspicuous repeated/patterned bytes (`#`, spaces, `\xff`-like runs), consistent with fuzz-style structured corruption.
- **Dependencies:** Decoded by test tooling and passed into RAR reader regression tests.
- **Integration role:** Companion security corpus to ensure multiple UAF-trigger variants are blocked.
- **Risks:** File-mode and content changes may silently alter fixture identity in tooling and test reproducibility.
- **Study notes:** Validate both decoded output and metadata (name/mode) when porting/updating test assets; keep as binary test data, not hand-edited text.

