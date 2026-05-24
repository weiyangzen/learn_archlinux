# Research: sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/storage/packer.go

Source group: `group-035516-50967588b812`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/storage/doc.go`

**Purpose**
- Package-level contract: `storage` models tar metadata as a stream of `Entry` records.
- Defines the two conceptual stream elements:
  - raw tar byte segments (headers/padding),
  - file payload markers (name/size/checksum).

**Important symbols/configuration**
- No code symbols here beyond package doc, but it establishes that file payload integrity uses `crc64` (basic integrity, not cryptographic).

**Dependencies**
- None in this file (documentation only).

**Integration role**
- Serves as the semantic spec for the rest of `storage`: packers/unpackers and file payload backends are expected to preserve exact raw segments and file metadata markers.

**Risks**
- The doc can be read as “integrity” support; consumers might over-trust CRC64 as security.

**Study notes**
- Treat this file as the authoritative intent statement for `Entry.Type` behavior in other files.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/storage/entry.go`

**Purpose**
- Defines core metadata unit (`Entry`) and helpers for name encoding/decoding.
- Provides sortable collection type (`Entries`) ordered by `Position`.

**Important symbols/configuration**
- `type Type int` with:
  - `FileType`: file payload marker.
  - `SegmentType`: raw archive bytes.
- `Entry` fields:
  - `Type`, `Size`, `Position`.
  - `Payload`: overloaded:
    - raw bytes for `SegmentType`,
    - CRC64 checksum bytes for `FileType`.
  - `Name` (UTF-8 string) vs `NameRaw` (non-UTF-8 bytes), JSON-tagged with `omitempty`.
- Name helpers:
  - `SetName`, `SetNameBytes` route into `Name` or `NameRaw` based on UTF-8 validity.
  - `GetName`, `GetNameBytes` normalize read access regardless of storage field.
- `Entries` implements sort interface via `Position`.

**Dependencies**
- `unicode/utf8` only.

**Integration role**
- This is the schema shared by packer/unpacker and payload getters/putters.
- `Position` is assigned by packer; sortability enables reordering or deterministic replay.
- Name dual-representation supports tar entries that are not valid UTF-8.

**Risks**
- `Payload` dual meaning is easy to misuse if caller does not branch on `Type`.
- `GetName()` converting raw bytes to `string` may preserve invalid UTF-8 bytes, which can be awkward for downstream path logic.
- `Name` and `NameRaw` coexistence requires strict conventions to avoid ambiguity.

**Study notes**
- When reasoning about behavior, always interpret `Payload` through `Type`.
- Follow `SetName*`/`GetName*` helpers instead of accessing `Name` directly in boundary code.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/storage/getter.go`

**Purpose**
- Defines payload storage abstraction and concrete backends for reading/writing file payload streams.
- Centralizes CRC64 computation used during payload ingestion.

**Important symbols/configuration**
- Interfaces:
  - `FileGetter.Get(filename)`.
  - `FilePutter.Put(filename, input)` returns `(size, checksum, err)`.
  - `FileGetPutter` combines both.
- Implementations:
  - `NewPathFileGetter(relpath)` / `pathFileGetter`: filesystem-backed getter via `os.Open(filepath.Join(root, filename))`.
  - `NewBufferFileGetPutter()`: in-memory map-backed get/put (testing/light use).
  - `NewDiscardFilePutter()`: sink backend computing checksum while discarding bytes.
- CRC config:
  - `CRCTable = crc64.MakeTable(crc64.ISO)` used by putters.
- Utility:
  - `readCloserWrapper` wraps reader with no-op `Close()`.

**Dependencies**
- `bytes`, `errors`, `hash/crc64`, `io`, `os`, `path/filepath`.

**Integration role**
- Bridges metadata (`FileType` entries) with actual payload data source/sink.
- Enables different runtime strategies:
  - real filesystem reads,
  - fully in-memory roundtrips,
  - checksum-only ingestion.

**Risks**
- `pathFileGetter.Get` uses `filepath.Join(root, filename)` without explicit traversal guard; safety depends on trusted/validated `filename`.
- In-memory backend can grow unbounded (`map[string][]byte`), high memory risk on large archives.
- `Get` returns generic `"no such file"` error string, not `os.ErrNotExist`, which may complicate error handling consistency.

**Study notes**
- `NewDiscardFilePutter` is useful for integrity verification workflows where payload persistence is unnecessary.
- CRC is consistently computed during `Put`, so checksum provenance is tied to streamed bytes, not metadata.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/storage/packer.go`

**Purpose**
- Implements JSON-line-style pack/unpack of `Entry` streams.
- Enforces duplicate file-path detection for `FileType` entries.

**Important symbols/configuration**
- Public interfaces:
  - `Packer.AddEntry(e Entry) (position, error)`.
  - `Unpacker.Next() (*Entry, error)` until `io.EOF`.
- Error contract:
  - `ErrDuplicatePath` for repeated file paths.
- `jsonPacker` behavior:
  - Validates `e.Name` UTF-8; if invalid, migrates bytes to `NameRaw`.
  - Cleans file path with `filepath.Clean(e.GetName())` and rejects duplicates for `FileType`.
  - Assigns sequential `Position` via internal `pos`.
  - Encodes via `json.Encoder` (newline-delimited entries).
- `jsonUnpacker` behavior:
  - Decodes one JSON entry at a time.
  - Applies same duplicate check using cleaned file path.
- Constructors:
  - `NewJSONPacker(w io.Writer)`.
  - `NewJSONUnpacker(r io.Reader)`.

**Dependencies**
- `encoding/json`, `errors`, `io`, `path/filepath`, `unicode/utf8`.

**Integration role**
- Canonical serializer/deserializer between tar-split metadata stream and persisted representation.
- Duplicate-path guard preserves an invariant required by this storage model.

**Risks**
- Duplicate detection uses `filepath.Clean`, which is platform/path-semantics dependent.
- Rejecting duplicate file paths can fail on tar archives that intentionally contain repeated paths (valid in some tar workflows).
- Unpacker trusts JSON schema shape; malformed or semantically inconsistent entries fail only as decode/runtime checks permit.

**Study notes**
- `Position` is write-time generated, not trusted from caller input.
- Newline-delimited JSON is implied by `json.Encoder.Encode`; useful when inspecting metadata streams manually.

