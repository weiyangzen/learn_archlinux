# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-a907fb98c3de-00001-of-00002`
- Source: `sources/base-system/glibc/iconvdata/ibm939.h`
- Byte range analyzed: `0-262144`
- Scope note: this report covers only content visible in this byte range; file continues beyond this chunk.

## 1) High-level role of this chunk

This chunk is the first part of the glibc IBM939 conversion table header. It defines data tables and supporting structure used by iconv/gconv conversion logic for mapping between IBM939 encoded bytes and UCS-4 code points.

There are no functions in this chunk; it is data-definition heavy.

## 2) Visible APIs / declarations

Visible top-level declarations in this chunk:

1. Include guard and includes:
- `#ifndef _IBM939_H`
- `#define _IBM939_H 1`
- `#include <gconv.h>`
- `#include <stdint.h>`

2. Structure type:
- `struct gap { uint16_t start; uint16_t end; int32_t idx; };`

3. Static conversion tables (all `static const`):
- `__ibm939sb_to_ucs4[256]` (single-byte IBM939 -> UCS4)
- `__ibm939db_to_ucs4_idx[]` (index ranges for double-byte IBM939 lookup)
- `__ibm939db_to_ucs4[]` (double-byte IBM939 -> UCS4 payload)
- `__ucs4_to_ibm939sb_idx[]` (reverse mapping index ranges for single-byte targets)
- `__ucs4_to_ibm939sb[]` (UCS4 -> IBM939 single-byte payload)
- `__ucs4_to_ibm939db_idx[]` (reverse mapping index ranges for double-byte targets) **starts in this chunk but is truncated by chunk boundary**

From line-position sampling in this chunk, declaration starts are:
- line 33: `__ibm939sb_to_ucs4`
- line 69: `__ibm939db_to_ucs4_idx`
- line 173: `__ibm939db_to_ucs4`
- line 1470: `__ucs4_to_ibm939sb_idx`
- line 1501: `__ucs4_to_ibm939sb`
- line 1543: `__ucs4_to_ibm939db_idx`

## 3) Data/config content observed

### 3.1 `__ibm939sb_to_ucs4[256]`

- Fixed-size 256-entry table covering all single-byte values `0x00..0xFF`.
- Contains EBCDIC control mappings, ASCII-like punctuation/letters/digits, and halfwidth katakana (`U+FF61..U+FF9F`) entries.
- Contains unmapped slots represented as `0x0000` in some positions.

### 3.2 `__ibm939db_to_ucs4_idx[]` + `__ibm939db_to_ucs4[]`

- `__ibm939db_to_ucs4_idx[]` uses `struct gap` range descriptors (`start`, `end`, `idx`) to compress sparse lead/trail-byte space.
- `__ibm939db_to_ucs4[]` is the value array indexed through the gap math from the idx table.
- Together they form a classic sparse table scheme for double-byte forward conversion.

### 3.3 Reverse mapping tables

- `__ucs4_to_ibm939sb_idx[]` + `__ucs4_to_ibm939sb[]` provide UCS4->single-byte reverse mappings using the same compressed range strategy.
- `__ucs4_to_ibm939db_idx[]` begins in this chunk and contains many `struct gap` entries with increasing ranges and negative `idx` offsets.
- This last table is incomplete within this chunk; no closing `};` is visible before byte cutoff.

## 4) Control flow / algorithmic behavior (within chunk)

There is no executable control flow in this header chunk (no functions, branches, loops, or macros implementing logic).

Behavior is data-driven and expected to be consumed by converter code elsewhere (likely corresponding iconvdata source files) that performs:
- direct index for dense single-byte map;
- range search / arithmetic index transformation via `struct gap` for sparse tables.

## 5) Dependencies

Direct dependencies in this chunk:
- `<stdint.h>` for fixed-width integer types (`uint16_t`, `int32_t`).
- `<gconv.h>` for glibc conversion subsystem integration context (types/macros used by consumers).

Implicit dependency:
- External conversion logic (outside this header) must interpret `struct gap` and associated arrays correctly.

## 6) Boundary and chunk integrity notes

- Full file size observed: `477715` bytes (larger than this chunk).
- This chunk size: `262144` bytes.
- Approximate line count inside chunk: `4436` lines.
- Chunk ends without a trailing newline and in the middle of the `__ucs4_to_ibm939db_idx[]` initializer.

Last visible entries show `__ucs4_to_ibm939db_idx[]` still ongoing (e.g., ranges around `0x82ab..0x82b9`), then abrupt termination.

## 7) Risks and quality concerns visible from this chunk

1. Sentinel/placeholder ambiguity risk:
- Some mapping arrays use `0x0000` entries; consumers must distinguish valid U+0000 mapping vs unmapped slot semantics correctly.

2. Sparse-index arithmetic fragility:
- `struct gap` with negative `idx` values is compact but sensitive to off-by-one errors in consuming code.

3. Partial-data hazard across chunks:
- Because `__ucs4_to_ibm939db_idx[]` is truncated here, any analysis or tooling that assumes table completeness from this chunk alone would be wrong.

4. Maintenance readability risk:
- Large hand-maintained/static generated tables are difficult to audit manually; silent corruption in a range can be hard to detect without dedicated tests.

## 8) Unresolved cross-chunk references

The following items are unresolved in this chunk and must be confirmed in `chunk-a907fb98c3de-00002-of-00002`:

1. Completion of `__ucs4_to_ibm939db_idx[]`:
- Remaining entries
- Closing `};`
- Any terminal/sentinel range entry conventions

2. Subsequent declarations expected after line 1543+:
- likely payload table paired with `__ucs4_to_ibm939db_idx[]` (e.g., multibyte output table)
- final include-guard terminator `#endif`

3. Any additional metadata/macros at end of file that influence table interpretation.

## 9) Practical interpretation summary

This chunk contains the core forward and partial reverse data for IBM939 in glibc’s iconvdata format, with one major reverse double-byte index table cut mid-stream at the chunk boundary. Accurate end-to-end understanding requires the second chunk to resolve table completion and any trailing paired tables.
