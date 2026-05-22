# Chunk Research: `sources/base-system/glibc/iconvdata/cns11643.c` (chunk-df89cbfc9464-00007-of-00010)

## Scope
- Byte range analyzed: `1572864..1835008` (262,144 bytes).
- Local chunk line count: 4,695 lines.
- Global file line span covered by this byte window: approximately `G22795..G27489`.
- Boundary condition: this chunk starts and ends mid-line/mid-entry.

## High-level Summary
This chunk is almost entirely static mapping data expressed as C designated initializers of the form:

- `[0xNNNN] = "\\xAA\\xBB\\xCC",`

Within this window:
- One large preceding mapping table is **continued** and then **closed** at `G24794`.
- A comment block documents generation of the next table from `CNS11643.TXT` using `grep|awk|sort|perl`.
- A new table is declared and started:
  - `const char __cns11643_from_ucs4p2_tab[][3] =` at `G24818`
  - opening `{` at `G24819`
  - initial entries follow immediately.
- The chunk ends during this second table (not closed in this chunk).

## Visible APIs / Symbols
### Declared symbol in this chunk
- `const char __cns11643_from_ucs4p2_tab[][3]` (`G24818`)
  - Public/extern-usable symbol (not `static` in visible line).
  - Element type is fixed 3-byte tuples.
  - Indexing uses designated indices like `[0x0000]`, `[0x0002]`, etc.

### Closed symbol (name not visible in this chunk)
- The first ~2,000 chunk lines belong to a prior table that terminates at:
  - `};` (`G24794`)
- Table declaration/name is outside this byte window (previous chunk).

## Data Layout and Semantics
### Entry structure
Each mapping entry is a 3-byte escaped string literal:
- Example format: `[0x5a30] = "\x02\x5a\x72"`
- The first byte varies widely (`0x01..0x07`, `0x0f` observed), strongly indicating a packed CNS plane/page selector + row/cell payload in bytes 2-3.

### Quantitative observations inside this chunk
Parsed entry-like initializers in window: **9,335**.
- First parsed key in window: `0x577f` (because chunk starts mid-table)
- Last parsed key in window: `0x1fdd` (chunk ends mid-table)
- One monotonic key reset detected:
  - from `0x6ba5` to `0x0000`
  - aligns with table boundary (`};`) and start of `__cns11643_from_ucs4p2_tab`.

Observed first-byte frequency across parsed entries (in this chunk only):
- `0x01`: 1037
- `0x02`: 1839
- `0x03`: 849
- `0x04`: 747
- `0x05`: 1266
- `0x06`: 1586
- `0x07`: 583
- `0x0f`: 1428

### Sparse indexing
Indices are sparse; many code points are omitted (no initializer), implying unmapped entries default to zero-initialized bytes.

## Control Flow
No runtime C control flow for conversion is present in this chunk.

What appears as control flow is inside a comment showing the generator Perl script:
- `while (<>) { ... }` (`G24806..G24814` in comment context)
- This is documentation for table generation, not compiled logic.

## Build/Generation Hints (from comment)
Comment block (`G24796..G24817`) states the plane-2 table can be generated from `CNS11643.TXT` using:
- `grep -E '^0x' CNS11643.TXT`
- `awk '{ print $2, $1 }' | sort | grep -E '^0x2[0-9A]... ' | perl tab.pl`
- `tab.pl` prints designated initializers with key transform `UCS4 - 0x20000` and 3 output bytes.

Implications:
- `__cns11643_from_ucs4p2_tab` key space is offset-based for UCS plane 2 (`U+20000..U+2A6D6` per comment).
- Data likely regenerated from upstream mapping files rather than hand-maintained.

## Dependencies
### Direct (visible)
- C compiler support for designated initializers and string-literal byte escapes.
- This file depends conceptually on external mapping source `CNS11643.TXT` for regeneration (tooling comment).

### Indirect / cross-file (not visible here but implied)
- Lookup routines elsewhere in `iconvdata/cns11643.c` likely index these tables during UCS4->CNS conversion.
- Error handling for unmapped entries likely depends on zero-entry checks in those routines.

## Risks and Maintenance Concerns
1. Boundary truncation risk in chunk-local review
- Chunk starts with partial token (`6e\x25",`) and ends with partial entry (`[0x1fdd] = "\x05\x79\x27", [0x1fd...`).
- Any mechanical edit in this range without full-file context could break syntax.

2. Sparse table interpretation risk
- Zero-initialized holes represent unmapped code points; consumers must treat `\x00\x00\x00` as “no mapping,” not a valid mapping.

3. Encoded-byte semantic opacity
- The first byte appears to encode plane/group metadata (`0x01..0x07`, `0x0f`), but this encoding contract is not documented in this window.
- Misinterpretation in consuming code could cause wrong CNS plane output.

4. Regeneration reproducibility
- Generator pipeline in comment is informative but not an enforced build step.
- Divergence risk exists if `CNS11643.TXT` version/tool behavior differs from the table committed here.

## Unresolved Cross-Chunk References
1. Name/type of the first table being closed at `G24794`
- Declaration lies in previous chunk; required to fully document symbol scope and intended Unicode range.

2. Completion of `__cns11643_from_ucs4p2_tab`
- This chunk only contains early-to-mid portion; closing brace and any adjacent metadata are in later chunks.

3. Runtime consumers
- Functions performing lookups and interpreting 3-byte tuples are outside this byte range; needed to confirm:
  - exact meaning of first byte,
  - unmapped-entry handling,
  - bounds checks.

4. Any compile-time constants/macros tying table lengths to Unicode limits
- Not visible in this chunk; should be resolved in neighboring chunks.

## Concrete Anchors (global lines)
- End of preceding table: `G24794` (`};`)
- Plane-2 generation comment starts: `G24796`
- `awk|sort|perl` command line: `G24800`
- Perl loop line: `G24806`
- New table declaration: `G24818`
- New table opening brace: `G24819`
- First visible entry in new table: `G24820` (`[0x0000] = "\x05\x21\x25"`)

## Worker Notes
- Only this chunk was analyzed.
- No reconciliation/merge across other chunk reports was performed.
