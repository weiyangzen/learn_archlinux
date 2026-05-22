# Chunk Research Report

- Worker slot: 16
- Chunk id: `chunk-fb48bf619e06-00004-of-00004`
- Source: `sources/base-system/glibc/iconvdata/ibm1390.h`
- Byte range analyzed: `786432-961515`
- Chunk size: `175,083` bytes
- Decoded line count in this slice: `2,383`

## Scope and Boundary Notes

- This chunk starts in the middle of an initializer token. First visible text is `x85", "\\x73\\x86", ...`, so declaration context begins in an earlier chunk.
- This chunk includes the end of the file (`#endif /* _IBM1390_H */`).
- The visible content has two major parts:
1. Tail of a large static 2-byte mapping table (name/type not visible in this chunk).
2. A complete `struct combine` definition and full `__ucs4_combined_to_ibm1390db` table.

## Visible APIs / Config / Data

## APIs and Types

- `struct combine` is fully visible (slice lines `2346-2351`):
  - `uint32_t res1;`
  - `uint16_t res2;`
  - `char ch[2];`
- Static table declaration is visible (slice line `2352`):
  - `static const struct combine __ucs4_combined_to_ibm1390db[] =`

No functions/macros are defined in this chunk.

## Configuration

- No compile-time configuration flags, feature toggles, or parameter macros are introduced in this slice.

## Data

### 1. Tail of preceding mapping table

- The chunk begins inside a long array of 2-byte C string literals (`"\\xNN\\xNN"`).
- Observed literal statistics in this chunk:
  - Total 2-byte literals: `14,082`
  - `"\\x00\\x00"` occurrences: `9,313`
  - Non-zero literals: `4,769`
- Near the end of this table, data becomes very sparse, with long `"\\x00\\x00"` runs and a few non-zero entries (for example `"\\xb7\\xc2"`, `"\\xb7\\xcf"`, `"\\xb7\\xd1"`).
- This table closes at slice line `2344` with `};`.

### 2. `__ucs4_combined_to_ibm1390db` composed mapping table

- Total entries: `26` including sentinel.
- Effective mapping entries: `25` plus one terminator entry.
- Entry format: `(res1, res2) -> ch[2]`.
- Sentinel row (slice line `2379`):
  - `{ .res1 = 0xffffffff, .res2 = 0xffff, .ch = "\\x00\\x00" }`
- `res2` distribution in visible rows:
  - `0x309a`: 14 rows (Kana + combining mark mappings)
  - `0x0300`: 5 rows
  - `0x0301`: 4 rows
  - `0x02e9`: 1 row
  - `0x02e5`: 1 row
  - `0xffff`: 1 row (sentinel)

## Control Flow

- No executable control flow exists in this chunk (`if`, loops, `switch`, etc. absent).
- Behavior is data-driven by static lookup tables; algorithmic logic is external to this slice.

## Dependencies

- `uint32_t` and `uint16_t` types imply prior type header availability (not shown in this chunk).
- The large table closed at slice line `2344` depends on declaration context outside this chunk:
  - missing symbol name,
  - missing declared type,
  - missing indexing contract.
- Runtime consumers are outside this slice (iconv conversion/search logic not present here).

## Risks and Maintenance Concerns

- High sentinel density (`"\\x00\\x00"`) in the tail table means caller behavior for unmapped entries is critical.
- `"\\x00\\x00"` has dual role:
  - sparse/unmapped-looking data in the large table,
  - `ch` value in the compose-table sentinel row.
  Consumers must disambiguate by table/protocol, not by `ch` alone.
- `__ucs4_combined_to_ibm1390db` appears sentinel-terminated rather than length-tracked; failure to stop at `(0xffffffff, 0xffff)` would risk over-read.
- Because this chunk starts mid-token, direct edits here without upstream context can easily break initializer syntax or table alignment.

## Unresolved Cross-Chunk References

- Exact declaration header (name/type/storage class) of the large mapping array closed at slice line `2344`.
- Semantic meaning of indices for that large array (input domain and lookup contract).
- Where and how `__ucs4_combined_to_ibm1390db` is traversed (linear scan vs indexed search) in converter logic outside this header.
- Include/guard opening lines and prerequisite includes for integer typedefs are in earlier chunks.

## Completion Status

- Completed analysis for assigned byte range only.
- No merged per-file report produced.
