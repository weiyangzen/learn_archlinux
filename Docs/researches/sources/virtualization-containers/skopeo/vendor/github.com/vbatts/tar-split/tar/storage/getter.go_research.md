# Research: sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/storage/getter.go

Source group: `group-037430-59c391ebdf62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/storage/doc.go`
- Purpose: Package-level contract for tar metadata storage in `tar-split`: represent archive stream as `Entry` records of either raw archive segments or file payload markers.
- Important symbols/config: Conceptual split is `SegmentType` (raw bytes: headers/padding) vs file payload markers (name, size, CRC64).
- Dependencies: None in code; this is documentation that defines expected semantics for the rest of the package.
- Integration role: Establishes why metadata can reconstruct tar streams while payload bytes are externalized.
- Risks: CRC64 is explicitly “basic integrity,” not cryptographic authenticity.
- Study notes: Use this as the semantic baseline when reading `entry.go`, `getter.go`, and `packer.go`; behavior in those files is implementing this doc.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/storage/entry.go`
- Purpose: Core data model for serialized tar metadata entries plus helpers for filename encoding edge cases.
- Important symbols/config:
- `Entries` implements sort interface by `Position`.
- `Type` enum: `FileType`, `SegmentType`.
- `Entry` fields: `Type`, `Name`, `NameRaw`, `Size`, `Payload`, `Position` with JSON tags.
- `SetName`/`SetNameBytes` route invalid UTF-8 into `NameRaw`; `GetName`/`GetNameBytes` abstract over storage field.
- Dependencies: `unicode/utf8`.
- Integration role: Shared schema used by packers/unpackers and by payload storage APIs; `Payload` meaning is type-dependent (raw segment bytes vs CRC64 checksum).
- Risks:
- `GetName()` returns `string(NameRaw)` for non-UTF8 bytes, which may propagate ill-formed text if downstream assumes UTF-8.
- Dual-use `Payload` field requires careful type checks; misuse can confuse segment bytes with checksum bytes.
- Study notes: Track where `Position` is consumed to confirm ordering guarantees matter beyond serialization.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/storage/getter.go`
- Purpose: Defines file payload IO abstraction and provides concrete implementations for filesystem, in-memory, and discard sinks.
- Important symbols/config:
- Interfaces: `FileGetter`, `FilePutter`, `FileGetPutter`.
- `NewPathFileGetter(relpath)` uses `os.Open(filepath.Join(root, filename))`.
- `NewBufferFileGetPutter()` stores file bytes in map, computes CRC64 on `Put`.
- `NewDiscardFilePutter()` computes CRC64 while discarding data (`io.CopyBuffer` with 32KiB buffer).
- Global `CRCTable = crc64.MakeTable(crc64.ISO)` standardizes checksum algorithm.
- Dependencies: `bytes`, `errors`, `hash/crc64`, `io`, `os`, `path/filepath`.
- Integration role: Decouples tar metadata reconstruction logic from actual payload backing store; enables tests and lightweight pipelines.
- Risks:
- Path getter does no explicit traversal guard beyond `Join`; caller must constrain `filename` inputs.
- In-memory putter is unbounded and can be memory-heavy.
- `bufferFileGetPutter` map is unsynchronized; not safe for concurrent writes without external locking.
- Study notes: Verify where checksum returned by `Put` is validated against `Entry.Payload` to confirm end-to-end integrity behavior.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/storage/packer.go`
- Purpose: JSON line-delimited pack/unpack of `Entry` records with duplicate file-path protection.
- Important symbols/config:
- Interfaces: `Packer` (`AddEntry`), `Unpacker` (`Next`).
- Error: `ErrDuplicatePath` for repeated cleaned file paths (`filepath.Clean`) on `FileType`.
- `jsonPacker`: validates `Name` UTF-8, migrates invalid names to `NameRaw`, assigns monotonically increasing `Position`.
- `jsonUnpacker`: decodes entries and enforces duplicate-path check during read.
- `NewJSONPacker`/`NewJSONUnpacker` are stream-oriented wrappers over `json.Encoder`/`json.Decoder`.
- Dependencies: `encoding/json`, `errors`, `io`, `path/filepath`, `unicode/utf8`.
- Integration role: Persistence format bridge for metadata streams used by tar-split workflows; maintains ordering and basic path uniqueness constraints.
- Risks:
- Duplicate detection only for `FileType`; raw segments can repeat by design.
- `filepath.Clean` canonicalization may collapse distinct textual paths into same key; intended safety but can reject some archives.
- State (`seen`, `pos`) is mutable and not concurrency-safe.
- Study notes: Confirm upstream expectations around tar archives that legally contain multiple entries for same path (overwrite semantics) since this package intentionally rejects them.

