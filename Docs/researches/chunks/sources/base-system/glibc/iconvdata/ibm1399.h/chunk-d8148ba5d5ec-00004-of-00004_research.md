# Chunk Research: `ibm1399.h` (chunk-d8148ba5d5ec-00004-of-00004)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm1399.h`
- Byte range analyzed: `786432-961516`
- Approximate line span in full file: `13225-15606`
- This is the final chunk of the file and contains:
  - the tail of a large reverse mapping table,
  - a combined-sequence reverse mapping structure/table,
  - and the closing include guard.

## High-level summary
This slice is the end of IBM-1399 reverse-encoding data. It closes the large `UCS4 -> IBM1399 double-byte` lookup payload (declaration begins earlier), then defines `struct combine` and a compact table `__ucs4_combined_to_ibm1399db[]` for encoding Unicode two-scalar combinations into one IBM1399 double-byte code. The chunk ends with `#endif /* _IBM1399_H */`.

## Visible APIs / config / data structures

### 1) Tail of `__ucs4_to_ibm1399db[][2]` data payload (declaration not in this chunk)
- At chunk start, content is in the middle of a large `"\\xHH\\xHH"` initializer list.
- Early visible segment shows long contiguous runs such as `"\x73\x85" ... "\x77\x5c"` (line region starts at ~13225), suggesting dense mapping for that subrange.
- Later segment contains many `"\x00\x00"` holes mixed with sparse nonzero entries like `"\xb7\xb2"`, `"\xb7\xb3"`, `"\xb7\xd1"` near table end.
- The table closes at line ~15567 with `};`.

Observations from this slice only:
- Visible 2-byte literals before `struct combine`: `14056`
- Nonzero 2-byte entries among those visibles: `4744`
- Zero entries are heavily used as unmapped placeholders in this layout.

### 2) `struct combine`
- Defined at lines ~15570-15575:
  - `uint32_t res1;`
  - `uint16_t res2;`
  - `char ch[2];`
- Represents a composed key `(res1,res2)` mapping to one 2-byte IBM1399 code.

### 3) `__ucs4_combined_to_ibm1399db[]`
- Declaration at line ~15576:
  - `static const struct combine __ucs4_combined_to_ibm1399db[] = { ... }`
- Contains `25` non-sentinel mapping rows + sentinel terminator.
- Sentinel row:
  - `{ .res1 = 0xffffffff, .res2 = 0xffff, .ch = "\x00\x00" }`
- Example row groups visible:
  - IPA/diacritic combinations (e.g., `0x0254 + 0x0300/0x0301`, `0x028c + 0x0300/0x0301`)
  - Pair-swapped tonal symbols (`0x02e5 + 0x02e9`, `0x02e9 + 0x02e5`)
  - Katakana + combining mark sequences using `0x309a` (e.g., `0x304b/0x304d/...`, `0x31f7`)
- Encoded outputs are `"\xec\xb5"` through `"\xec\xcd"` family values, consistent with combined-code region seen in earlier chunks.

### 4) Include guard close
- Final line in file:
  - `#endif /* _IBM1399_H */` (line ~15606)

## Implied control flow / lookup mechanics
No executable functions are present in this chunk; behavior is implied by data contracts:

1. For regular UCS4->IBM1399 DB encoding
- Caller computes lookup index using gap/index metadata declared in earlier chunks.
- This chunk contributes the tail values of that lookup payload.
- `"\x00\x00"` likely means no mapping at that compressed slot (caller policy decides failure/substitution).

2. For combined Unicode sequences
- Caller likely attempts an additional combined mapping path (when enabled by earlier-chunk config).
- Expected algorithm: search `__ucs4_combined_to_ibm1399db` for matching `(res1,res2)` and emit `ch[2]`.
- Sentinel row implies a linear scan termination pattern.

## Dependencies
- Type dependency on `<stdint.h>` (included earlier in file) for `uint32_t`/`uint16_t`.
- Semantic dependency on earlier-chunk symbols:
  - declaration header and range/index machinery for `__ucs4_to_ibm1399db[][2]`,
  - combined-feature switch/macros from prior chunks,
  - gconv/iconv runtime code that interprets `"\x00\x00"` and consumes these tables.

## Risks / quality notes
1. Sparse-table placeholder ambiguity
- Heavy use of `"\x00\x00"` requires strict caller-side unmapped checks; accidental treatment as valid output would corrupt encoding.

2. Sentinel-based combined lookup fragility
- Combined table correctness depends on consumers honoring the explicit sentinel row; incorrect bounds logic can cause overrun.

3. Linear-search cost for combined mappings
- Table is small (`25` rows) so impact is minor, but behavior is O(n) unless caller builds a faster index.

4. Raw byte-pair semantics
- `ch[2]` stores encoding bytes directly; consumers must preserve byte order and avoid C-string assumptions (binary payload, no terminator).

## Unresolved cross-chunk references
1. The declaration start and full semantic context of the closing table (`__ucs4_to_ibm1399db[][2]`) are outside this chunk (earlier chunks, especially `00003`).
2. Runtime code path selecting between normal DB mapping and combined mapping is not present here.
3. Forward mapping counterpart (`IBM1399 DB -> UCS4 combined`) and related constants were introduced in earlier chunks and must be cross-checked there for bidirectional consistency.
4. Exact interpretation policy for `"\x00\x00"` placeholders is outside this header (iconv framework code).

## Worker constraints compliance
- No web browsing used.
- Analysis limited to the specified byte range/chunk.
- Only chunk report output under `Docs/researches/chunks/...` was modified.
- No per-file merged report was generated.
