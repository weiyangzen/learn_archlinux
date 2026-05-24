# Research: sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/storage/getter.go

Source group: `group-027855-4019becee590`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/storage/doc.go`
- **Purpose**: Package-level contract for `storage`: represent tar stream metadata as a sequence of typed `Entry` records.
- **Important model points**:
  - Two stream components are tracked: raw tar bytes (headers/padding) and file payload markers.
  - File payload markers carry filename, size, and CRC64 checksum for integrity.
- **Integration role**: Establishes the serialization intent used by packer/unpacker and payload getter/putter abstractions.
- **Risks/constraints**:
  - Integrity is checksum-based, not cryptographic authenticity.
  - Correct reconstruction depends on preserving exact raw segments.
- **Study notes**:
  - Read this as the design boundary: metadata stream + externalized payload retrieval/storage.

### `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/storage/entry.go`
- **Purpose**: Core data model for tar-split metadata entries plus ordering and filename encoding helpers.
- **Important symbols/configuration**:
  - `type Entries []Entry` with `Len/Swap/Less` sorted by `Position`.
  - `Type` enum:
    - `FileType`: file payload marker.
    - `SegmentType`: raw tar bytes segment.
  - `Entry` fields:
    - `Type`, `Size`, `Position`.
    - `Payload`: overloaded (`SegmentType` raw bytes; `FileType` CRC64 bytes).
    - `Name` (UTF-8) and `NameRaw` (non-UTF-8-safe fallback).
  - `SetName`, `SetNameBytes`, `GetName`, `GetNameBytes` normalize UTF-8 handling.
- **Dependencies**: `unicode/utf8`.
- **Integration role**:
  - Shared schema used by JSON packer/unpacker and file payload storage interfaces.
  - `Position` is reconstruction ordering key.
- **Risks/constraints**:
  - `Payload` dual meaning can be misused if caller does not branch on `Type`.
  - `GetName()` may return lossy string view for raw bytes in non-UTF-8 cases.
- **Study notes**:
  - Track invariants by type: for `FileType`, checksum-in-payload + name/size matter; for `SegmentType`, payload bytes are canonical.

### `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/storage/getter.go`
- **Purpose**: Abstract and concrete backends for reading/writing file payload streams, including checksum computation.
- **Important symbols/configuration**:
  - Interfaces:
    - `FileGetter.Get(string) (io.ReadCloser, error)`
    - `FilePutter.Put(string, io.Reader) (size int64, checksum []byte, err error)`
    - `FileGetPutter` combines both.
  - Implementations:
    - `NewPathFileGetter(relpath)` -> filesystem-backed getter via `os.Open(filepath.Join(root, filename))`.
    - `NewBufferFileGetPutter()` -> in-memory map backend.
    - `NewDiscardFilePutter()` -> sink backend computing CRC64 without storing bytes.
  - `CRCTable = crc64.MakeTable(crc64.ISO)` is package default checksum table.
- **Dependencies**: `bytes`, `errors`, `hash/crc64`, `io`, `os`, `path/filepath`.
- **Integration role**:
  - Decouples tar metadata stream from actual payload byte storage medium.
  - Supports production (filesystem), testing/lightweight (memory), and checksum-only flows (discard).
- **Risks/constraints**:
  - `NewBufferFileGetPutter` is memory-intensive for large archives.
  - `pathFileGetter.Get` uses `filepath.Join` only; no explicit path traversal guard in this layer.
  - `bufferFileGetPutter.Get` returns generic `"no such file"` error (limited diagnostics).
- **Study notes**:
  - `Put` always computes CRC64 concurrently with streaming (`io.MultiWriter` or `io.CopyBuffer`), aligning checksum with stored/consumed bytes.

### `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/storage/packer.go`
- **Purpose**: JSON-line pack/unpack of `Entry` records with duplicate file path detection.
- **Important symbols/configuration**:
  - Errors/interfaces:
    - `ErrDuplicatePath`
    - `Packer.AddEntry(e Entry) (int, error)`
    - `Unpacker.Next() (*Entry, error)`
  - `jsonPacker`:
    - Assigns sequential `Position`.
    - Encodes each entry with `json.Encoder` (newline-delimited).
    - Validates `Name` UTF-8; migrates invalid text into `NameRaw`.
    - Rejects duplicate cleaned file paths for `FileType`.
  - `jsonUnpacker`:
    - Decodes with `json.Decoder`.
    - Re-checks duplicate cleaned file paths for `FileType`.
  - Path normalization uses `filepath.Clean`; seen set is `map[string]struct{}`.
- **Dependencies**: `encoding/json`, `errors`, `io`, `path/filepath`, `unicode/utf8`.
- **Integration role**:
  - Canonical serialization/deserialization boundary for metadata stream consumed by tar-split workflows.
  - Enforces path uniqueness invariant at both write and read time.
- **Risks/constraints**:
  - Duplicate policy forbids archives with repeated file paths (including some legitimate tar behaviors like overwrite semantics).
  - `filepath.Clean` normalization is platform-dependent (`path separator` differences).
  - `NewJSONPacker` keeps `w` field but only encoder is used operationally.
- **Study notes**:
  - Design intentionally fails fast on duplicates to avoid ambiguous reconstruction.
  - Newline-delimited JSON makes stream processing simple and append-friendly.

