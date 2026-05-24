# Research: sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/storage/getter.go

Source group: `group-034054-7e636f5614cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/storage/doc.go`
- **Purpose:** Package-level contract: `storage` models tar stream metadata as a sequence of entries split into raw stream segments and file payload markers.
- **Important symbols/config:** Conceptual types are `SegmentType` (raw header/padding bytes) and `FileType` (file metadata + CRC64 integrity marker).
- **Dependencies:** None in code; this is documentation glue.
- **Integration role:** Defines expectations consumed by the rest of the package (`Entry`, pack/unpack, getter/putter) and callers reconstructing tar streams.
- **Risks:** CRC64 is explicitly “basic integrity,” not cryptographic verification.
- **Study notes:** Treat this as the schema intent: exact raw byte preservation for segments is a core invariant.

## `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/storage/entry.go`
- **Purpose:** Defines the core entry model and name-handling helpers for serialization/deserialization workflows.
- **Important symbols/config:** `Entry` fields (`Type`, `Name`, `NameRaw`, `Size`, `Payload`, `Position`), `Type` enum (`FileType`, `SegmentType`), sortable `Entries`, UTF-8 helpers `SetName`, `SetNameBytes`, `GetName`, `GetNameBytes`.
- **Dependencies:** `unicode/utf8` for dual-path name storage; JSON tags on struct fields drive wire format.
- **Integration role:** Shared data contract between packers/unpackers and payload storage backends. `Payload` is overloaded: raw bytes for segments vs CRC64 bytes for files.
- **Risks:** `GetName()` converts invalid raw bytes to Go string (byte-preserving but possibly non-printable); consumers must not assume normalized UTF-8. Overloaded `Payload` can be misused if type checks are skipped.
- **Study notes:** `NameRaw` is the compatibility path for non-UTF8 tar names; always branch logic by `Type` before interpreting `Payload`.

## `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/storage/getter.go`
- **Purpose:** Defines file payload IO abstraction and concrete implementations (filesystem, in-memory, discard sink) with CRC64 calculation during `Put`.
- **Important symbols/config:** Interfaces `FileGetter`, `FilePutter`, `FileGetPutter`; constructors `NewPathFileGetter`, `NewBufferFileGetPutter`, `NewDiscardFilePutter`; `CRCTable = crc64.MakeTable(crc64.ISO)`.
- **Dependencies:** `os`/`filepath` for filesystem access, `bytes` and maps for in-memory backend, `hash/crc64`, `io`.
- **Integration role:** Supplies payload bytes referenced by `FileType` entries and computes checksums that are stored into entry payload metadata.
- **Risks:** `pathFileGetter.Get` uses `filepath.Join(root, filename)` without explicit traversal guard; safe use depends on trusted/validated filenames upstream. In-memory backend is unbounded and intentionally memory-heavy. `readCloserWrapper` no-op close is fine for buffers but can hide close expectations in generic code.
- **Study notes:** `bitBucketFilePutter` is useful when only checksum/size matter; it avoids storing payload while still hashing with the same table as other backends.

## `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/storage/packer.go`
- **Purpose:** JSON line-delimited pack/unpack implementation for `Entry` streams, including duplicate file-path detection and entry ordering.
- **Important symbols/config:** Interfaces `Packer`/`Unpacker`; error `ErrDuplicatePath`; implementations `jsonPacker`, `jsonUnpacker`; duplicate tracking via `seenNames`; canonicalization via `filepath.Clean`; position assignment via `jp.pos`.
- **Dependencies:** `encoding/json`, `io`, `errors`, `path/filepath`, `unicode/utf8`.
- **Integration role:** Central serializer/deserializer connecting tar metadata extraction to persistent/intermediate storage; enforces “no duplicate file paths” policy for `FileType`.
- **Risks:** Duplicate detection only applies to `FileType` entries, not segments. `filepath.Clean` behavior is OS/path-separator dependent, which can affect cross-platform normalization semantics. Strict duplicate rejection may fail on tar inputs that legally contain repeated paths.
- **Study notes:** Packer pre-normalizes invalid UTF-8 names into `NameRaw` before encoding; unpacker mirrors duplicate checks at read time, so validation exists on both write/read paths.

