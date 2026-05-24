# Research: sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/types/stat_vtproto.pb.go

Source group: `group-034039-62480326df43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/types/stat.go`
- **Purpose**: Hand-written convenience wrappers on top of vtprotobuf-generated methods for `Stat`.
- **Important symbols/config**:
  - `(*Stat).IsDir()` interprets `Mode` via `os.FileMode(...).IsDir()`.
  - `Marshal()` delegates to `MarshalVTStrict()`.
  - `Unmarshal()` delegates to `UnmarshalVT(...)`.
  - `Clone()` delegates to `CloneVT()`.
- **Dependencies**: Go `os` package; generated vtproto methods from `stat_vtproto.pb.go`.
- **Integration role**: Provides stable, ergonomic API expected by upstream fsutil callers while using high-performance generated code underneath.
- **Risks**:
  - `IsDir()` correctness depends on producer setting POSIX-style mode bits in `Mode`.
  - Wrapper behavior is tightly coupled to generated method names/signatures.
- **Study notes**: This is the compatibility shim layer; behavior mostly lives in generated vtproto files.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/types/stat.pb.go`
- **Purpose**: Canonical protobuf Go model/descriptor glue for `Stat` message.
- **Important symbols/config**:
  - Struct fields: `Path`, `Mode`, `Uid`, `Gid`, `Size`, `ModTime`, `Linkname`, `Devmajor`, `Devminor`, `Xattrs`.
  - Getter methods and protobuf reflection/runtime hooks (`ProtoReflect`, descriptor data, type builder).
- **Dependencies**: `google.golang.org/protobuf/runtime/protoimpl`, `protoreflect`; blank import of vtproto extension package.
- **Integration role**: Defines schema-backed in-memory type and reflection metadata used by both standard protobuf runtime and vtproto fast-path methods.
- **Risks**:
  - Generated file; manual edits are non-durable.
  - Unknown-field handling can preserve forward-compat data, but consumers must not assume strict schema-only payloads.
- **Study notes**: Field numbers and types here are the protocol contract; changing them is wire-breaking.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/types/stat.proto`
- **Purpose**: Source-of-truth wire schema for filesystem metadata (`Stat`).
- **Important symbols/config**:
  - `package fsutil.types`, `go_package = "github.com/tonistiigi/fsutil/types"`.
  - Fields map common tar/fs metadata plus `xattrs` map.
  - Commented `typeflag` indicates an intentionally unused/repurposed slot (`linkname` uses field 7).
- **Dependencies**: Imports vtproto extension file (`ext.proto`) for generation tooling compatibility.
- **Integration role**: Shared contract between producer/consumer sides of fsutil stream metadata packets.
- **Risks**:
  - Proto3 default-zero semantics can blur “unset vs zero”.
  - `xattrs` values are raw bytes; interpretation is platform-specific.
- **Study notes**: This file should drive regeneration of both `stat.pb.go` and `stat_vtproto.pb.go`.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/types/stat_vtproto.pb.go`
- **Purpose**: High-performance vtprotobuf implementation for `Stat` clone/equality/marshal/unmarshal/size.
- **Important symbols/config**:
  - `CloneVT`, `EqualVT`, `MarshalVT{,Strict}`, `UnmarshalVT`, `UnmarshalVTUnsafe`, `SizeVT`.
  - Handles map encoding for `Xattrs` and preserves `unknownFields`.
  - Unsafe decode path uses `unsafe.String` and zero-copy slices.
- **Dependencies**: `github.com/planetscale/vtprotobuf/protohelpers`, protobuf runtime, `unsafe`, `io`, `fmt`.
- **Integration role**: Performance-critical serialization path used by wrapper methods in `stat.go`.
- **Risks**:
  - Map iteration order is nondeterministic; serialized bytes can vary unless strict mode also enforces sorting elsewhere (not shown).
  - `UnmarshalVTUnsafe` aliases input buffer memory (lifetime/mutation hazards).
  - Equality compares byte slices via string conversion; correct but alloc/GC characteristics should be understood.
- **Study notes**: Distinguish safe vs unsafe unmarshal in call sites; unsafe is faster but requires buffer ownership discipline.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/types/wire.go`
- **Purpose**: Hand-written convenience layer for `Packet` plus exported packet-type aliases.
- **Important symbols/config**:
  - Constants: `PACKET_STAT`, `PACKET_REQ`, `PACKET_DATA`, `PACKET_FIN`, `PACKET_ERR` alias enum values.
  - Methods: `Marshal()` -> `MarshalVTStrict()`, `Unmarshal()` -> `UnmarshalVT(...)`, `Size()` -> `SizeVT()`.
- **Dependencies**: Generated `Packet` enum/type and vtproto methods.
- **Integration role**: Small API normalization surface for users of wire packets.
- **Risks**: Same coupling risk to generated method names/signatures as `stat.go`.
- **Study notes**: Prefer these wrappers at call sites to avoid direct dependency on generated method variants.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/types/wire.pb.go`
- **Purpose**: Canonical protobuf model and descriptors for stream `Packet` and `PacketType` enum.
- **Important symbols/config**:
  - Enum values define protocol operation classes (`STAT/REQ/DATA/FIN/ERR`).
  - `Packet` fields: `type`, nested `stat`, `ID`, `data`.
  - Imports `stat.proto` dependency in descriptor graph.
- **Dependencies**: protobuf runtime/reflect; generated dependency on `Stat` type.
- **Integration role**: Defines the transport envelope used by fsutil wire protocol.
- **Risks**:
  - Enum zero default is `PACKET_STAT`; unset type may be misinterpreted if validation is absent.
  - `ID` is `uint32`; wraparound/collision management must be handled by higher-level protocol logic.
- **Study notes**: This file captures protocol framing semantics; inspect packet handling code elsewhere for state machine behavior.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/types/wire.proto`
- **Purpose**: Source schema for wire-level `Packet` messages carrying control/data/stat payloads.
- **Important symbols/config**:
  - `option (vtproto.mempool) = true` enables generated object pooling.
  - Nested `PacketType` enum and `Packet` fields (`type`, `stat`, `ID`, `data`).
  - Imports both vtproto extension and `stat.proto`.
- **Dependencies**: vtproto extensions + shared `Stat` schema.
- **Integration role**: Central protocol contract for fsutil stream messaging between endpoints.
- **Risks**:
  - Combining multiple semantic payloads in one message requires strict type-based validation by consumers.
  - Proto3 defaults again make explicit validation important (`type`, `ID`, empty `data`).
- **Study notes**: The mempool option directly explains pooling methods present in `wire_vtproto.pb.go`.

## `sources/virtualization-containers/moby/vendor/github.com/tonistiigi/fsutil/types/wire_vtproto.pb.go`
- **Purpose**: vtprotobuf fast-path implementation for `Packet`, including pooling-aware helpers.
- **Important symbols/config**:
  - `CloneVT`, `EqualVT`, `MarshalVT{,Strict}`, `UnmarshalVT`, `UnmarshalVTUnsafe`, `SizeVT`.
  - Pooling API: `PacketFromVTPool()`, `ReturnToVTPool()`, `ResetVT()`, backed by `sync.Pool`.
  - Nested `Stat` marshaling/unmarshaling via corresponding vt methods.
- **Dependencies**: vtproto helpers, protobuf runtime, `sync`, `io`, `fmt`.
- **Integration role**: Performance-sensitive packet encode/decode and allocation reduction in high-throughput fs sync streams.
- **Risks**:
  - Pool reuse requires strict ownership; use-after-return bugs are possible.
  - `UnmarshalVTUnsafe` aliases input `Data` slice and delegated unsafe decode in nested `Stat`.
  - `ResetVT` retains underlying `Data` capacity, which is good for reuse but can retain large buffers.
- **Study notes**: Validate lifecycle conventions in callers (especially around pool return and input buffer mutability) before enabling unsafe paths broadly.

