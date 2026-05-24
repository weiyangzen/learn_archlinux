# Research: sources/base-system/btrfs-progs/tests/fsck-tests/005-bad-item-offset/default_case.img

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/btrfs-progs/tests/fsck-tests/005-bad-item-offset/default_case.img`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/btrfs-progs/tests/fsck-tests/005-bad-item-offset/default_case.img/chunk-5f90ba6073fe-00001-of-00002_research.md` |
| 2 | 262144-398336 | `Docs/researches/chunks/sources/base-system/btrfs-progs/tests/fsck-tests/005-bad-item-offset/default_case.img/chunk-5f90ba6073fe-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5f90ba6073fe-00001-of-00002`

# Chunk Research Report

- Worker slot: 80
- Chunk id: `chunk-5f90ba6073fe-00001-of-00002`
- Source: `sources/base-system/btrfs-progs/tests/fsck-tests/005-bad-item-offset/default_case.img`
- Byte range analyzed: `0-262144` (inclusive start, exclusive end)
- Analysis method: local byte/hex inspection and structured field decoding only (no web use)

## Scope And Nature Of This Chunk

This chunk is binary test-fixture data (not source code). It appears to contain the beginning of a crafted Btrfs filesystem image used by `btrfs-progs` fsck tests. The image file size is `398336` bytes total, while this report covers only the first `262144` bytes.

## Visible Data Structures And APIs (On-Disk Format Surface)

Because this is a filesystem image, the "API" surface is effectively the Btrfs on-disk metadata format consumed by `btrfs check` / fsck logic.

### 1) Superblock-like structure at offset `0x400`

A valid Btrfs magic was found at `0x440` (`_BHRfS_M`), indicating a superblock candidate beginning at `0x400`.

Decoded fields (little-endian) from this chunk:

- `csum` @ `0x400`: `7f3ac633...` (32 bytes)
- `fsid` @ `0x420`: `f3c14d4b66234f798078a323161f616c`
- `bytenr` @ `0x430`: `65536` (`0x10000`)
- `flags` @ `0x438`: `1`
- `magic` @ `0x440`: `_BHRfS_M`
- `generation` @ `0x448`: `8`
- `root` @ `0x450`: `29392896`
- `chunk_root` @ `0x458`: `20971520`
- `log_root` @ `0x460`: `0`
- `total_bytes` @ `0x470`: `3000592982016`
- `bytes_used` @ `0x478`: `393216`
- `root_dir_objectid` @ `0x480`: `6`
- `num_devices` @ `0x488`: `1`
- `sectorsize` @ `0x490`: `4096`
- `nodesize` @ `0x494`: `16384`
- `leafsize` @ `0x498`: `16384`
- `stripesize` @ `0x49c`: `4096`
- `sys_chunk_array_size` @ `0x4a0`: `226`
- `chunk_root_generation` @ `0x4a4`: `4`
- `compat_flags` @ `0x4ac`: `0`
- `compat_ro_flags` @ `0x4b4`: `0`
- `incompat_flags` @ `0x4bc`: `97`

### 2) Tree block headers and leaf/item arrays

Using FSID hits and Btrfs-like header layout, multiple metadata blocks were decoded in-range.

Plausible leaf/header starts observed in this chunk:

- `0x1400` bytenr `0x1400000`, owner `3`, nritems `6`, level `0`
- `0x5400` bytenr `0x1c00000`, owner `5`, nritems `57`, level `0`
- `0x9400` bytenr `0x1c04000`, owner `2`, nritems `14`, level `0`
- `0xd400` bytenr `0x1c08000`, owner `1`, nritems `13`, level `0`
- `0x11400` bytenr `0x1c14000`, owner `18446744073709551607`, nritems `2`, level `0`
- `0x15400` bytenr `0x1c18000`, owner `9`, nritems `0`, level `0`
- `0x19400` bytenr `0x1c24000`, owner `4`, nritems `8`, level `0`
- `0x1d400` bytenr `0x1c44000`, owner `7`, nritems `0`, level `0`

Note: one FSID hit at `0x51b`/header `0x4fb` is likely incidental payload overlap, not a true header.

### 3) Directly visible strings / metadata payload clues

Strings in-range include:

- Btrfs magic string: `_BHRfS_M` at `0x440`
- Extended attribute/security labels repeated around `0x8605+`: `security.selinuxunconfined_u:object_r:file_t:s0`
- Directory name string `default` around `0x10e17`, `0x1108b`

These are consistent with a filesystem test image containing xattrs and directory entries.

## Control Flow Interpretation (Data-Driven)

No executable control flow exists in this blob itself. The relevant control flow is how test/runtime code will parse it:

1. Read superblock (`0x400`) and validate Btrfs magic/checksum/geometry.
2. Traverse root/chunk tree references.
3. Parse leaf headers (`nritems`, `level`) and item arrays.
4. Validate item descriptors (especially `itemoff`/`itemsize` bounds within `leafsize`).
5. Trigger fsck error handling for malformed entries.

This chunk contains enough metadata to reach step 4 and expose malformed item-offset behavior.

## Concrete Corruption Signal In This Chunk

A malformed leaf item descriptor is present in the tree block at `0x5400`:

- Item index: `21`
- Key tuple decoded: `(objectid=256, type=96, offset=10)`
- `itemoff=755944791`
- `itemsize=31`
- `leafsize=16384`

This `itemoff` is wildly out of bounds for any valid leaf payload region and is a direct match for the test theme `005-bad-item-offset`.

Neighboring items (`18,19,20,22,23`) have `itemoff` values around `15427-15583`, reinforcing that index `21` is the intentional anomaly.

## Dependencies

Within repository context, this chunk is a fixture dependency for Btrfs fsck test execution (under `btrfs-progs/tests/fsck-tests`).

Implied consumers:

- Btrfs metadata parsers/checkers in `btrfs-progs`
- Test harness invoking fsck/check against this image

No external network/runtime dependencies are encoded here.

## Risks And Failure Modes

- Parser robustness risk: out-of-range `itemoff` can trigger out-of-bounds access if bounds checks are incomplete.
- Validation ordering risk: if item payload is dereferenced before offset validation, crash/UB is possible.
- False-header parsing risk: repeated FSID bytes in payload regions can look header-like if parser anchoring is weak.
- Test fragility risk: handcrafted metadata may rely on exact struct layout assumptions (field size/endianness).

## Unresolved Cross-Chunk References

Items needing chunk 2 (`262144+`) or full-image context for closure:

- Confirmation whether additional corrupted items exist outside this byte range.
- Full mapping of all tree blocks and any parent/internal nodes beyond this slice.
- Validation of checksum relationships and whether other deliberate inconsistencies are present later.
- Determination of how this malformed item interacts with later metadata blocks during fsck traversal.

## Non-Zero Region Map (High-Level)

This slice is mostly sparse/zero with concentrated metadata islands. Major non-zero merged regions include:

- `0x00000000-0x00000068`
- `0x00000400-0x0000052b`
- `0x0000072c-0x0000080d`
- `0x00000f2c-0x000010ec`
- `0x00001400-0x000014f8`
- `0x000051d1-0x000059f3`
- `0x00008605-0x000095c0`
- `0x0000d1bb-0x0000d5a8`
- `0x000107d6-0x0001157f` (with gaps)
- `0x0001535c-0x00015459`
- `0x00019400-0x0001952a`
- `0x0001d288-0x0001d459`
- `0x00021400-0x0002157f`

This pattern is consistent with packed metadata structures interspersed with zeroed space.

### Chunk 2: `chunk-5f90ba6073fe-00002-of-00002`

# Chunk Research Report

- Worker slot: 44
- Chunk id: `chunk-5f90ba6073fe-00002-of-00002`
- Source path: `sources/base-system/btrfs-progs/tests/fsck-tests/005-bad-item-offset/default_case.img`
- Byte range analyzed: `262144-398336`
- Slice length: `136192` bytes

## Scope

This report is limited to the specified byte range only. Analysis was performed locally from the exact slice without using web resources.

## Visible APIs / Config / Data

### APIs

- No callable API surface is present in this chunk.
- The chunk is raw binary image payload from a Btrfs fsck test fixture (`.img`), not source code.

### Configuration

- No textual configuration structures are present.
- No key/value directives, filesystem labels, mount options, or script-like content are visible in-range.

### Data characteristics

- Entire slice is zero-filled (`0x00`) across all `136192` bytes.
- `nonzero = 0`
- `printable = 0`
- First 64 bytes: all zero
- Last 64 bytes: all zero

This indicates this chunk is a sparse/empty region of the image (padding, unallocated area, or intentionally blank block region in a crafted corruption test image).

## Control Flow

- No executable control flow exists in this chunk.
- Inferred consumer flow is external:
  1. Test harness opens `default_case.img`.
  2. Btrfs/fsck tooling reads metadata/data structures from meaningful offsets.
  3. This specific range contributes no active structure by itself because bytes are all zero.

## Dependencies

- Direct dependencies are outside this chunk:
  - Btrfs on-disk structure parsers in `btrfs-progs` tests/check tools.
  - Test-case scripts/expectations that decide which offsets are semantically relevant.
- This chunk has no standalone format markers or internal references requiring local decoding.

## Risks

- Interpretation risk: assuming zero region is irrelevant could be wrong if test logic expects exact sparse layout or checksum interaction at broader-image scope.
- Mutation risk: changing any zeros here could alter the crafted fixture behavior (even if no direct structures are visible in this slice).
- Review risk: semantic meaning cannot be fully derived from this chunk alone because test corruption likely resides in other offsets.

## Unresolved Cross-Chunk References

Because this is `00002-of-00002` (final chunk), unresolved context points backward to chunk `00001-of-00002` and surrounding test files:

- Location of Btrfs superblocks/tree blocks and the intentionally malformed item-offset structure.
- Any non-zero metadata defining the actual fsck failure condition.
- Mapping between this image and test driver assertions in neighboring `fsck-tests/005-bad-item-offset` artifacts.

## Conclusion

For byte range `262144-398336`, the content is entirely zero bytes and contains no directly visible APIs/config/data structures beyond empty binary space. This chunk is structurally inert in isolation, with behavioral meaning dependent on earlier offsets and test harness logic.
