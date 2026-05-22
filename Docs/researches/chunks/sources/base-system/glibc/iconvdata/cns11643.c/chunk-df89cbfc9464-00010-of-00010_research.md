# Chunk Research: `sources/base-system/glibc/iconvdata/cns11643.c` (chunk-df89cbfc9464-00010-of-00010)

## Scope
- Byte range analyzed: `2359296..2546235`.
- Local chunk line count: 3,354 lines.
- Approximate global file line span for this window: `G36851..G40204`.
- Boundary condition: chunk starts mid-token (`6a",`) and immediately continues a pre-existing designated initializer list.

## High-level Summary
This chunk is data-centric and contains two major parts:
1. Tail of a large UCS4-to-CNS mapping table (name declared in an earlier chunk), covering visible keys `0x859e..0xa6d6`, then closed with `};` at `G39909`.
2. A fully visible, separately declared table for CJK Compatibility Ideographs in Unicode Plane 2:
   - Commented generation recipe at `G39911..G39932`.
   - Declaration `const char __cns11643_from_ucs4p2c_tab[][3] =` at `G39933`.
   - Table body `{ ... }` at `G39934..G40203`.

No executable conversion logic appears in this chunk; it is static mapping data plus generation documentation.

## Visible APIs / Config / Data

### 1) Completed prior mapping table (declaration out of range)
- The chunk begins inside an already-open mapping array and ends that array at:
  - `};` at `G39909`.
- Visible designated indices in this tail segment run from:
  - first visible key: `0x859e`
  - last visible key before close: `0xa6d6`
- Entry encoding is consistently 3 escaped bytes per mapped code point:
  - `[0xNNNN] = "\xAA\xBB\xCC",`

### 2) `__cns11643_from_ucs4p2c_tab` (fully visible in this chunk)
- Declaration:
  - `const char __cns11643_from_ucs4p2c_tab[][3] =` (`G39933`)
- Purpose (from comment): maps CJK Compatibility Ideographs in range `U+2F800..U+2FA1D`.
- Index transform (from documented Perl generator):
  - key = `ucs4 - 0x2f800`
- Data payload per entry:
  - 3 bytes where byte 1 appears to encode CNS plane/group and bytes 2-3 encode row/cell-like position.
- Table is sparse by design:
  - index domain size for `U+2F800..U+2FA1D`: `0x21E` entries (542)
  - explicitly initialized entries in this table: 536
  - implicit holes (zero-initialized): 6 indexes: `0x0040, 0x0094, 0x00cd, 0x0194, 0x01b2, 0x01d4`

## Control Flow (within this chunk)
- Compiled C control flow: none.
- Non-compiled procedural logic exists only in comments (`G39916..G39930`) as a Perl script used to generate table rows:
  - reads sorted `(ucs4, cns)` pairs
  - emits designated initializers
  - packs CNS code into three bytes via integer extraction:
    - high byte: `int($c/0x10000)`
    - middle byte: `int(($c&0xff00)/256)`
    - low byte: `$c&255`

## Dependencies

### Direct dependencies visible in this range
- C99 designated initializer support.
- Compiler handling of string-literal escaped bytes (3-byte tuples).

### Documented generation-time dependencies
- External mapping source file: `CNS11643.TXT`.
- Toolchain shown in comment:
  - `grep`, `awk`, `sort`, `perl`
- The recipe in-comment implies reproducible regeneration if the same source data/version is used.

### Implied runtime dependencies (outside this chunk)
- Converter functions elsewhere in `cns11643.c` must:
  - compute valid index offsets,
  - bounds-check before table access,
  - treat `\x00\x00\x00` entries as unmapped.

## Risks and Maintenance Concerns
1. Chunk boundary truncation at the start
- The first line is partial text, confirming this slice starts mid-entry.
- Any manual edit at the head of this chunk without broader context risks syntax corruption.

2. Sparse-table semantics
- Uninitialized indexes in `__cns11643_from_ucs4p2c_tab` default to zero bytes.
- Consumers must not interpret zero tuple as a valid CNS code.

3. Encoding contract opacity
- Byte-level meaning of the first tuple byte (`0x03..0x07`, `0x0f` seen in this table) is not explained in compiled code here.
- Misinterpretation in lookup/output logic would yield wrong CNS plane selection.

4. Regeneration drift
- Generator commands are comments only, not an enforced build step.
- If upstream `CNS11643.TXT` revision differs, table content can drift from expected behavior.

## Unresolved Cross-Chunk References
1. Declaration/name of the large table closed at `G39909`
- Needed for full API inventory and exact Unicode range assignment.

2. Runtime lookup functions using these arrays
- Not visible in this byte range; required to confirm bounds/error handling and zero-entry semantics.

3. Any companion constants/macros for table lengths/ranges
- Not visible here; likely defined in earlier/later file sections.

## Concrete Anchors
- Prior table tail starts (first visible entry in this chunk): `G36852` (`[0x859e] = ...`).
- Prior table closes: `G39909`.
- Compatibility-ideograph comment starts: `G39911`.
- `__cns11643_from_ucs4p2c_tab` declaration: `G39933`.
- `__cns11643_from_ucs4p2c_tab` closes: `G40203`.

## Worker Notes
- Research restricted to the requested byte range only.
- No per-file merged report was produced.
