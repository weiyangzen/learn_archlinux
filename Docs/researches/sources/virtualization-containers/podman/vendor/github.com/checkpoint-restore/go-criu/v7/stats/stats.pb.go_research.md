# Research: sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/stats/stats.pb.go

Source group: `group-035130-8a917429992a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/stats/stats.pb.go`

**Purpose**
- Generated Go bindings for `stats/stats.proto` (proto2), defining runtime message types and protobuf reflection metadata used to encode/decode CRIU stats payloads.

**Important symbols / configuration**
- Message types: `DumpStatsEntry`, `RestoreStatsEntry`, `StatsEntry`.
- Getter methods (`GetFreezingTime`, `GetDump`, etc.) safely handle nil pointers and return zero values.
- Proto2 `required`/`optional` fields are represented as pointer fields (`*uint32`, `*uint64`) to preserve presence semantics.
- Descriptor/build plumbing: `File_stats_stats_proto`, `file_stats_stats_proto_rawDescGZIP`, `protoimpl.TypeBuilder`.

**Dependencies**
- `google.golang.org/protobuf/reflect/protoreflect`
- `google.golang.org/protobuf/runtime/protoimpl`
- Standard `reflect`, `sync`.

**Integration role**
- Acts as the serialization contract for stats parsing in `utils.go` (`proto.Unmarshal` into `StatsEntry`).
- Vendored under Podman’s CRIU integration path, so upstream CRIU stats schema changes require regenerated bindings.

**Risks**
- Generated file: manual edits will be overwritten.
- Proto2 presence behavior can be misunderstood if callers treat zero as equivalent to “field set to zero.”
- Version coupling with protobuf runtime/protoc toolchain.

**Study notes**
- Treat this as schema runtime glue, not business logic.
- To understand field intent and compatibility, read `stats.proto` first, then map to these getters/pointers.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/stats/stats.proto`

**Purpose**
- Canonical wire schema for CRIU dump/restore statistics files.

**Important symbols / configuration**
- `syntax = "proto2"`: explicit field presence and `required`/`optional`.
- `dump_stats_entry`: freeze/memdump/memwrite timings and page counters (including shared-page and lazy-page metrics).
- `restore_stats_entry`: restore-side page comparison/COW skip/timing metrics.
- `stats_entry`: container message with optional `dump` and `restore` submessages.

**Dependencies**
- No imports; standalone protobuf schema.

**Integration role**
- Source of truth used by `protoc-gen-go` to generate `stats.pb.go`.
- Parsed from CRIU image stats files after custom binary header validation (`utils.go`).

**Risks**
- `required` fields are strict in proto2; malformed/incomplete payloads may fail unmarshal/validation.
- Schema evolution must preserve field numbers/types to maintain compatibility with existing CRIU images.

**Study notes**
- Field names and numeric tags are the stable compatibility surface.
- Distinguish operational timings (`*_time`) from page counters (`pages_*`) when analyzing performance data.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/stats/types.go`

**Purpose**
- Defines file names, magic constants, and byte offsets for CRIU stats image binary framing.

**Important symbols / configuration**
- Filenames: `StatsDump` (`"stats-dump"`), `StatsRestore` (`"stats-restore"`).
- Magic values: `ImgServiceMagic` (`0x55105940`), `StatsMagic` (`0x57093306`).
- Layout offsets: `PrimaryMagicOffset=0x0`, `SecondaryMagicOffset=0x4`, `SizeOffset=0x8`, `PayloadOffset=0xC`.

**Dependencies**
- None (pure constants).

**Integration role**
- Consumed by `utils.go` to validate headers and locate protobuf payload bytes in stats files.

**Risks**
- Hardcoded binary layout assumptions; incompatible CRIU format changes would break parsing.
- Magic/offset mismatch yields immediate read errors.

**Study notes**
- Offsets imply a 12-byte header: primary magic, secondary magic, payload size, then protobuf payload.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/checkpoint-restore/go-criu/v7/stats/utils.go`

**Purpose**
- Implements stats file loading/parsing and exposes convenience APIs for dump/restore stats retrieval.

**Important symbols / configuration**
- `readStatisticsFile(imgDir, fileName) (*StatsEntry, error)`:
  - Reads file from `filepath.Join(imgDir.Name(), fileName)`.
  - Validates two little-endian magic values.
  - Reads payload size from header and unmarshals protobuf payload into `StatsEntry`.
- Public helpers:
  - `CriuGetDumpStats(imgDir)` → `*DumpStatsEntry`
  - `CriuGetRestoreStats(imgDir)` → `*RestoreStatsEntry`

**Dependencies**
- Stdlib: `encoding/binary`, `errors`, `os`, `path/filepath`
- Protobuf runtime: `google.golang.org/protobuf/proto`
- Internal constants/types from same package (`types.go`, `stats.pb.go`).

**Integration role**
- Main adapter from CRIU on-disk stats artifacts to typed Go structs used by higher-level checkpoint/restore code.

**Risks**
- No explicit buffer length checks before slicing (`buf[a:b]` and payload range); short/corrupt files can panic instead of returning errors.
- No check that `payloadSize` is within remaining buffer bounds before `proto.Unmarshal`.
- `CriuGetDumpStats`/`CriuGetRestoreStats` can return nil message pointers with nil error if submessage absent.

**Study notes**
- Highest-value hardening target is defensive bounds validation before all slice operations.
- Error strings currently distinguish magic failures only; additional context (file name/size) could improve diagnosability.

