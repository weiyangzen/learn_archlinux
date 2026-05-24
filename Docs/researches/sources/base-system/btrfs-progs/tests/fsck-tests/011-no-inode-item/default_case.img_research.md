# Research: sources/base-system/btrfs-progs/tests/fsck-tests/011-no-inode-item/default_case.img

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/btrfs-progs/tests/fsck-tests/011-no-inode-item/default_case.img`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/btrfs-progs/tests/fsck-tests/011-no-inode-item/default_case.img/chunk-95aad0e1ed1b-00001-of-00002_research.md` |
| 2 | 262144-398336 | `Docs/researches/chunks/sources/base-system/btrfs-progs/tests/fsck-tests/011-no-inode-item/default_case.img/chunk-95aad0e1ed1b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-95aad0e1ed1b-00001-of-00002`

# Chunk Research Report

- Worker slot: 72
- Chunk id: `chunk-95aad0e1ed1b-00001-of-00002`
- Source: `sources/base-system/btrfs-progs/tests/fsck-tests/011-no-inode-item/default_case.img`
- Byte range analyzed: `0-262144` (262,144 bytes)
- File size (for context): `398,336` bytes (so this is chunk 1 of 2)
- Analysis method: local byte/hex/string inspection only (no web)

## 1. What this chunk is

This chunk is the first 256 KiB of a binary Btrfs test image (`default_case.img`) used under fsck tests. It is data, not source code. There are no callable APIs in the code sense; instead, it encodes on-disk filesystem metadata and payload structures consumed by btrfs-progs test/check tooling.

## 2. Visible data structures and markers

## Superblock-like signature and header region

At/near offset `0x400` (decimal 1024), this chunk contains a recognizable Btrfs magic string:

- Offset `1088` (`0x440`): `_BHRfS_M`

Nearby bytes also look like structured filesystem metadata (fixed-width fields, many little-endian integers), e.g. from `0x400` onward:

- `db d4 fc 89 ...` (leading checksum-like bytes)
- `5f 42 48 52 66 53 5f 4d` (`_BHRfS_M`)
- Several non-zero 64-bit/32-bit fields around offsets `0x450-0x4f0`

Interpretation (bounded to observed bytes): this is consistent with a Btrfs superblock/header area and related static metadata fields.

## XATTR / SELinux label text

One long printable token appears around offset `37589`:

- `security.selinuxunconfined_u:object_r:file_t:s0`

Hex view near `0x92c8` confirms this text embedded among binary records. Additional nearby printable fragments include `foo` and `..`, likely directory/name-related strings in metadata items.

## Directory-name related strings

Visible printable entries include:

- Offset `69143`: `default`
- Offset `69771`: `default`
- Offset `68482`: `)/4&` (short opaque string, likely incidental binary-to-text artifact)

The `default` name appears in contexts with nearby `..` and structured record bytes, indicating directory item/index-like records rather than plain file content.

## Sparse/non-zero distribution in this chunk

Non-zero data is concentrated in discrete 4 KiB pages. Pages with non-zero bytes:

- page 0 (`off 0`), 1 (`4096`), 5 (`20480`), 9 (`36864`), 13 (`53248`), 16 (`65536`), 17 (`69632`), 21 (`86016`), 25 (`102400`), 29 (`118784`), 33 (`135168`)

Many in-between pages are all-zero. This sparse pattern is typical of metadata-focused test images.

## 3. Visible config/data semantics

Because this is a raw disk image chunk, "config" is implicit in on-disk values. From this range we can assert:

- The image carries Btrfs metadata (magic `_BHRfS_M`).
- SELinux xattr-style label text is present in metadata payloads.
- Directory-name metadata includes `default` and `..` entries.
- No direct plain-text test script logic is present in this chunk.

## 4. Control flow (data-driven)

No executable control flow exists in this binary chunk. Operational control flow is external:

- Test harness / `btrfs check` reads this image.
- Parser traverses superblock, trees, and items encoded here.
- Fsck test expectation (`011-no-inode-item`) likely depends on structural inconsistencies partly encoded in these bytes.

Within this chunk alone, we can observe data that would be traversed by Btrfs tree/item iterators, but cannot fully reconstruct logical traversal order without decoding full Btrfs structures and/or reading the remainder chunk.

## 5. Dependencies

Direct dependencies inferred for this data chunk:

- `btrfs-progs` on-disk structure decoders (superblock/tree/item parsing).
- Fsck test framework under `tests/fsck-tests` that mounts/validates behavior against this image.
- Environment features related to xattrs/SELinux label representation may affect output messages in checks, but label bytes are simply part of stored metadata.

No source-level library imports are visible in this data chunk itself.

## 6. Risks and edge cases in this chunk

- Binary parsing risk: naive string extraction can mislead; many printable fragments are incidental.
- Partial visibility risk: this is only first 262,144 bytes of a 398,336-byte image; key inconsistency for "no inode item" may be in later structures.
- Endianness/field-map ambiguity: values are visible but not authoritatively mapped to named Btrfs struct members in this report.
- Test-intent ambiguity: presence of `default`/xattr text does not itself prove where the missing inode item is.

## 7. Unresolved cross-chunk references

Items requiring chunk `00002-of-00002` (`bytes 262144-398336`) for completion:

- Full metadata-tree continuity: whether referenced blocks/records in chunk 1 point into chunk 2.
- Definitive location of the corruption/inconsistency matching test name `011-no-inode-item`.
- Any trailing structures (additional roots/items/backrefs/checksums) absent from this range.
- Confirmation that all critical superblock copies / tree nodes needed for precise diagnosis are fully contained or partially outside this chunk.

## 8. Evidence excerpts (offset-oriented)

- `offset 1088`: `_BHRfS_M`
- `offset 37589`: `security.selinuxunconfined_u:object_r:file_t:s0`
- `offset 69143`: `default`
- `offset 69771`: `default`
- Hex block around `0x400` shows magic and structured header-like fields.
- Hex blocks around `0x92c8` and `0x10e10-0x110c8` show name/xattr-bearing metadata records.

## 9. Chunk-only conclusion

This chunk clearly contains Btrfs filesystem metadata and directory/xattr-related records for the fsck test image. It provides strong evidence of superblock/header presence and item payload strings, but does not by itself allow a complete, authoritative identification of the exact "missing inode item" fault without integrating chunk 2.

### Chunk 2: `chunk-95aad0e1ed1b-00002-of-00002`

# Chunk Research Report

- Source file: `sources/base-system/btrfs-progs/tests/fsck-tests/011-no-inode-item/default_case.img`
- Chunk id: `chunk-95aad0e1ed1b-00002-of-00002`
- Byte range (absolute): `262144-398336`
- Chunk length: `136192` bytes
- Research scope: strict analysis of this byte range only

## Executive Summary
This chunk is entirely zero-filled (`0x00`) across the full assigned range. No non-zero bytes, printable strings, magic values, or recognizable Btrfs metadata records are visible in this slice.

## Visible APIs / Config / Data
- No API-like symbols or call signatures are present.
- No config keys/values are present.
- Raw data characteristics in this chunk:
  - `len = 136192`
  - `unique byte values = 1`
  - byte histogram top entry: `(0x00, 136192)`
  - `nonzero_count = 0`
- Printable/ASCII scan result:
  - `printable_runs (len >= 4) = 0`

## Control Flow / Behavioral Semantics
- No executable/script control flow exists in this chunk.
- At filesystem-image level, this region behaves as inert padding/unallocated-like storage within this isolated range.
- Any behavioral meaning (for fsck test expectations) must come from metadata outside this chunk.

## Dependencies
- Interpretation depends on metadata-bearing regions in other chunk(s), especially earlier offsets likely containing superblock/tree blocks.
- The test scenario `011-no-inode-item` can only be understood via cross-chunk inode/tree item structures not present here.

## Risks
- Direct interpretation risk for this slice is low (uniform zero bytes are unambiguous).
- Contextual risk remains high if this chunk is analyzed alone:
  - cannot determine allocation/reference status,
  - cannot prove whether zeros are expected free space vs referenced sparse extent,
  - cannot validate corruption semantics for this test without earlier metadata.

## Unresolved Cross-Chunk References
- Required from other chunk(s):
  - superblock and tree root pointers,
  - inode item/table structures,
  - any objectid/key relationships that encode the “no inode item” fault model.
- This chunk itself contains no direct references (no UUIDs, object IDs, keys, offsets, or textual markers).

## Notes for Merge Phase
- This report is for `00002-of-00002` only.
- Do not derive test intent from this chunk alone; merge with chunk `00001-of-00002` research to recover the actual failure construction.
