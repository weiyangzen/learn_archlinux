# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/ext4/dmverity/dmverity.go

Source group: `group-028653-a1170af370ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/ext4/dmverity/dmverity.go`

### Purpose
Implements dm-verity metadata generation and parsing for ext4-backed images:
- Builds a Merkle tree from block data (`MerkleTree`)
- Computes/verifies root digest derivation (`RootHash`, `ReadDMVerityInfoReader`)
- Creates and writes a dm-verity hash device layout (superblock + tree) (`ComputeAndWriteHashDevice`)
- Reads dm-verity info from a file/reader (`ReadDMVerityInfo`, `ReadDMVerityInfoReader`)

### Important symbols and configuration
- Constants:
  - `blockSize` (from `compactext4.BlockSize`)
  - `MerkleTreeBufioSize = 1 MiB`
  - `RecommendedVHDSizeGB = 128 GiB` (advisory)
  - `VeritySignature = "verity"`
- Globals:
  - `salt` is fixed to 32 zero bytes
  - `sbSize` computed from `dmveritySuperblock` binary size
- Errors:
  - `ErrSuperBlockReadFailure`, `ErrSuperBlockParseFailure`, `ErrRootHashReadFailure`, `ErrNotVeritySuperBlock`
- Data types:
  - `dmveritySuperblock` mirrors on-disk v1 superblock fields
  - `VerityInfo` exports minimal consumable metadata (root digest, salt, block sizes, block count, version, hash offset)

### Dependencies
- Standard libs: `bufio`, `bytes`, `crypto/rand`, `crypto/sha256`, `encoding/binary`, `fmt`, `io`, `os`
- External:
  - `github.com/pkg/errors` for wrapped errors
  - `compactext4.BlockSize` for shared block sizing
  - `memory` constants for buffer/size constants

### Integration role
- Produces hash-device bytes to be appended/stored alongside ext4 data for dm-verity-enabled mounts.
- `ReadDMVerityInfo*` lets downstream code inspect a VHD/stream at a known offset and reconstruct verity parameters (`RootDigest`, block sizes, algorithm, salt, data block count).

### Risks / edge cases
- `MerkleTree` requires input readable in full `blockSize` chunks; trailing partial block returns error (`io.ErrUnexpectedEOF` path).
- `ReadDMVerityInfoReader` uses `r.Read` (not `io.ReadFull`), so short reads from some readers can fail even if more data is available later.
- `RootHash(tree)` assumes `len(tree) >= blockSize`; otherwise panic from slicing.
- Security posture: fixed zero salt and fixed `sha256` are hardcoded; no per-image salt variability from caller.
- Memory behavior: `MerkleTree` accumulates all levels in memory before serialization; large inputs can be expensive.

### Study notes
- On-disk write layout here is: block 0 superblock (padded to full block), then Merkle tree bytes.
- Root digest derivation in reader path is `sha256(salt || first_tree_block_after_superblock)`.
- `HashOffsetInBlocks` is set to `DataBlocks`, indicating hash data logically starts after data region in block-address terms.

