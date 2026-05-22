# Chunk Research: `sources/base-system/glibc/iconvdata/euc-jp-ms.c` (`chunk-1a8feb261367-00001-of-00002`)

## Scope
- Analyzed byte range: `0-262144` only.
- Source file size observed locally: `332424` bytes.
- Chunk size: `262144` bytes.
- Chunk SHA-256: `ee78a68ec9a0299b6a7984a1a03a55fc02c6702b476a436f0c4bf66cbd0b345f`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This slice contains the start of glibc EUC-JP-MS mapping data.
- Content is declaration/data-heavy: static mapping tables from EUC-JP(-MS) codepoints and UCS-4 ranges.
- No conversion loop implementation or `gconv` skeleton wiring is visible in this chunk.

## Visible APIs / config / declarations

### Header dependencies
- `#include <dlfcn.h>`
- `#include <stdint.h>`
- `#include <gconv.h>`
- `#include <jis0201.h>`
- `#include <jis0208.h>`
- `#include <jis0212.h>`

These indicate integration with glibc gconv internals and JIS mapping headers, even though executable conversion code is not yet present in this chunk.

### Visible top-level data declarations
1. `static const uint16_t cjk_block1[752]` (starts line 26, closed line 122)
2. `static const uint16_t cjk_block2[94]` (starts line 124, closed line 138)
3. `static const uint16_t cjk_block_ibm[268]` (starts line 140, closed line 157)
4. `static const unsigned char from_ucs4_lat1[256][2]` (starts line 159, closed line 243)
5. `static const unsigned char from_ucs4_greek[864][2]` (starts line 245, closed line 350)
6. `static const unsigned char from_ucs4_cjk[32662][2]` (starts line 352, continues beyond this chunk; not closed here)

## Data content and structure

### `cjk_block1` / `cjk_block2` / `cjk_block_ibm`
- These are 16-bit Unicode lookup blocks for multibyte EUC-JP-MS regions.
- `cjk_block1` includes common punctuation, kana, Greek/Cyrillic, box drawing, etc., with explicit `0x0000` holes for unmapped positions.
- `cjk_block2` includes enclosed alphanumerics, SI/unit symbols, and assorted compatibility symbols, again with holes.
- `cjk_block_ibm` has an explicit range note `start = 0x8ff3f3, end = 0x8ff4fe` and includes IBM extension mappings (including compatibility ideographs such as `0xFAxx` / `0xF9xx`).

### `from_ucs4_lat1[256][2]`
- Reverse mapping table for UCS-4 range comment `start = 0x0000, end = 0x00ff`.
- Uses sparse designated initializers (`[index] = "\\xHH\\xHH"`); unassigned elements default to zero.
- Observed behavior in visible entries:
- ASCII and control codes are mostly direct 1-byte mappings (`"\\xNN\\x00"`).
- Some Latin-1 characters map to EUC-JP multibyte sequences (e.g., currency/symbol codepoints).
- Some values reflect encoding compatibility behavior (e.g., `U+00A5` mapped to `"\\x5c\\x00"`, i.e., backslash byte), which is historically common in Japanese encodings.

### `from_ucs4_greek[864][2]`
- Reverse mapping table for range comment `start = 0x0100, end = 0x045f`.
- Also sparse designated-initializer style.
- Encodes Greek/Cyrillic and related points into EUC-JP-MS two-byte sequences where available.

### `from_ucs4_cjk[32662][2]` (partial in this chunk)
- Very large reverse mapping table with range comment `start = 0x2010, end = 0x9fa5`.
- Dense long initializer with many sparse designated indices.
- Includes references to multiple byte planes/zones (`0xA1..`, `0xAD..`, `0xF3..`, etc.), indicating a merged map across standard and vendor-extension regions.
- This chunk ends mid-entry in this table.

## Control flow (within this chunk)
- No function bodies, loops, branches, or calls are visible in the analyzed byte range.
- Runtime control flow is deferred to later parts of the file (outside this chunk), likely where `gconv` loop macros and skeleton are defined.

## Dependencies and coupling
- Compile-time coupling to glibc iconv infrastructure via `gconv.h` and expected use of iconv loop/skeleton macros later.
- Compile-time coupling to JIS table headers (`jis0201.h`, `jis0208.h`, `jis0212.h`) for canonical character set mapping support.
- Data-format coupling: downstream conversion code must interpret `"\\xHH\\xHH"` payload entries consistently (`second byte == 0` meaning single-byte output vs. two-byte output).

## Risks and fragility
1. Sparse initializer semantics are easy to misread.
- Uninitialized slots are intentional zeros; accidental edits can silently alter fallback behavior.

2. Compatibility mappings can be surprising.
- Historical compatibility behavior (e.g., Yen/backslash style substitutions) may cause round-trip surprises for callers expecting strict Unicode fidelity.

3. Vendor extension complexity.
- IBM extension block and `0xFAxx`/`0xF9xx` compatibility ideographs introduce interoperability edge cases across different EUC-JP implementations.

4. Large static table maintenance burden.
- Very large generated/static mapping regions are difficult to audit manually and prone to unnoticed regressions if edited by hand.

## Unresolved cross-chunk references
The following must be resolved by inspecting `chunk-1a8feb261367-00002-of-00002`:
1. Completion and closure of `from_ucs4_cjk[32662][2]` (this chunk stops mid-literal).
2. Any additional mapping tables after `from_ucs4_cjk` (e.g., further extension tables).
3. Actual EUC-JP-MS conversion control logic/macros (`FROM_LOOP`, `TO_LOOP`, `iconv/loop.c`, `iconv/skeleton.c`) not visible here.
4. Error-handling behavior for unmapped/illegal sequences, which cannot be assessed from this chunk alone.

## Evidence notes
- Decoded line count within this byte slice: `3764` lines.
- Structural clue of truncation: brace counts in-slice are unbalanced (`{` = 6, `}` = 5), matching one open declaration (`from_ucs4_cjk`) without closure.
- Last visible line is truncated:
- `3764:   [28252] = "\\x`
- Confirms chunk boundary cuts through an initializer entry.
