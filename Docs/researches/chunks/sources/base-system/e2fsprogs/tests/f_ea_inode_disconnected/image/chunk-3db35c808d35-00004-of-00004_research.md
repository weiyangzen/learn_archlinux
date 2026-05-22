# Chunk Research Report

- Worker slot: 16
- Chunk id: `chunk-3db35c808d35-00004-of-00004`
- Source file: `sources/base-system/e2fsprogs/tests/f_ea_inode_disconnected/image`
- Byte range: `786432-1048576` (`0xC0000-0x100000`)
- Chunk size: `262144` bytes (`256 KiB`)

## Method

Inspected only the assigned byte range using local byte-slice reads:
- UTF-8 decode probe (`replace` for non-text bytes)
- byte distribution/statistics (zero/non-zero, unique byte count)
- printable ASCII scan and run detection
- boundary hex check (first/last 64 bytes)

## Observed Data

This chunk is fully zero-filled.

Evidence:
- `chunk_len`: `262144`
- `all_zero`: `True`
- `nonzero_bytes`: `0`
- `unique_bytes`: `1` (only `0x00`)
- `printable_ascii`: `0`
- printable runs (`len >= 4`): `0`
- first 64 bytes: all `00`
- last 64 bytes: all `00`

## Visible APIs / Config / Data

No visible APIs, symbols, text config, headers, magic values, or parseable filesystem structures appear in this range.

What is visible is only a zeroed region, likely representing free/unallocated/padded space in the image tail.

## Control Flow

No executable or script control flow is present (raw filesystem image bytes).

Behavioral interpretation for this chunk alone:
- does not contain direct test logic or trigger data
- contributes only as inert storage area within the image

## Dependencies

In-chunk dependencies: none observable.

External dependencies required for interpretation:
- ext* metadata locations and object relationships in earlier byte ranges
- test harness files (`expect.*`, etc.) outside this image slice
- cross-chunk parsing to map this zero range to block-group/free-space semantics

## Risks

- High confidence that this byte range contains no non-zero artifacts.
- Medium confidence on semantic intent (free space vs intentionally crafted empty tail) without integrating earlier chunks.
- Any disconnected EA inode evidence is not present in this final chunk.

## Unresolved Cross-Chunk References

This chunk cannot resolve:
- where the disconnected EA inode is encoded in the image
- which inode/block/xattr structures define the corruption scenario
- whether this zero tail aligns with a specific block-group boundary from prior chunks

Needed follow-up from chunks `00001`-`00003`:
- superblock/group descriptor placement
- inode/xattr table offsets and values
- explicit markers of the `f_ea_inode_disconnected` condition

## Conclusion

For byte range `786432-1048576`, content is entirely `0x00` with no directly analyzable structures, strings, or signatures. This chunk provides only a negative finding; scenario-specific semantics must come from earlier chunks.
