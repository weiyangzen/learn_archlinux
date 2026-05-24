# Research: sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/internal/disk/ftypes.go

Source group: `group-028855-b8e00785b6c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/internal/disk/ftypes.go`

**Purpose**
- Defines EROFS file type and mode bit constants and maps them into Go’s `io/fs.FileMode`.
- Provides helpers to interpret inode mode/device fields from on-disk metadata.

**Important Symbols / Configuration**
- File type enums: `FileTypeReg..FileTypeSymlink` (directory entry-level type IDs).
- POSIX mode masks/bits: `StatTypeMask`, `StatTypeReg/Dir/Chrdev/Blkdev/Fifo/Sock/Symlink`, and special bits `StatTypeIsUID/IsGID/IsVTX`.
- `EroFSFtypeToFileMode(ftype uint8) fs.FileMode`: maps dirent type to `fs.Mode*` flags.
- `EroFSModeToGoFileMode(mode uint16) fs.FileMode`: maps full inode mode (perm bits + type + suid/sgid/sticky).
- `RdevFromMode(mode uint16, inodeData uint32) uint32`: treats `inodeData` as device number for selected special-file types.

**Dependencies**
- Direct dependency: Go stdlib `io/fs`.
- Implicit dependency on EROFS on-disk mode/type encoding conventions.

**Integration Role**
- Low-level adapter between raw EROFS metadata and higher-level Go filesystem semantics.
- Likely used by inode/dir parsing paths to expose portable mode info and optional `rdev` values.

**Risks / Edge Cases**
- `EroFSFtypeToFileMode` returns `0` for regular/unknown types; callers must not assume explicit “regular” flag.
- Character-device mapping uses only `fs.ModeCharDevice`; it does not also set `fs.ModeDevice` (could matter for consumers expecting both bits).
- `RdevFromMode` returns `inodeData` for FIFO/socket too; comment says “for some file types,” so caller must know interpretation rules.
- Unknown mode type falls back to `fs.ModeIrregular`, which is safe but may hide format mismatches unless logged upstream.

**Study Notes**
- Compare returned `FileMode` flags with Go’s `os.FileMode` expectations in downstream code (especially special files).
- Verify how `inodeData` is consumed for chr/blk/fifo/sock in the reader path to ensure no over-interpretation.

---

### `sources/virtualization-containers/containerd/vendor/github.com/erofs/go-erofs/internal/disk/types.go`

**Purpose**
- Central on-disk schema/constants for EROFS: magic/layout/feature bits and binary struct definitions used for decoding filesystem metadata.

**Important Symbols / Configuration**
- Global format constants:
- `MagicNumber`, `SuperBlockOffset`.
- Incompat feature bits: `FeatureIncompat*` and aggregate `FeatureIncompatAll`.
- Fixed structure sizes: `SizeSuperBlock`, `SizeInodeCompact`, `SizeInodeExtended`, `SizeDirent`, `SizeXattr*`, `SizeDeviceSlot`, `SizeChunkIndex`.
- Data layout IDs: `LayoutFlatPlain`, `LayoutCompressedFull`, `LayoutFlatInline`, `LayoutCompressedCompact`, `LayoutChunkBased`.
- Chunk format flags: `LayoutChunkFormatBits`, `LayoutChunkFormatIndexes`, `LayoutChunkFormat48Bit`.
- On-disk structs:
- `SuperBlock`, `InodeCompact`, `InodeExtended`, `Dirent`.
- Xattr-related: `XattrHeader`, `XattrEntry`, `XattrLongPrefixitem`, `XattrLongPrefix`.
- Chunk/device mapping: `InodeChunkIndex`, `DeviceSlot`.

**Dependencies**
- No imports; pure type/constant declarations.
- Semantically depends on Linux EROFS on-disk spec and kernel header layouts.

**Integration Role**
- Acts as authoritative binary contract for parser/reader code in the same package/module.
- Ensures consistent field widths/order for decoding via binary reads and for feature gating logic.

**Risks / Edge Cases**
- Struct correctness is layout-critical; any field/order/size mismatch breaks decoding silently.
- Endianness assumptions are not expressed here; decoding code must enforce correct byte order.
- `FeatureIncompatAll` can become stale if upstream adds new incompat bits.
- `InodeChunkIndex.StartBlkHi` comment says 48-bit support not implemented; chunked files using high bits may be partially unsupported.
- Several `Reserved` fields exist; non-zero handling policy is not encoded here and must be validated elsewhere.

**Study Notes**
- Cross-check each struct against current kernel docs/headers during upgrades of vendored `go-erofs`.
- Track where each size constant is used; mismatches between constants and actual `binary.Size(...)` should be guarded by tests.
- Confirm parser behavior when encountering unknown incompat bits or unimplemented chunk flags.

