# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/storage/wal/walpb/record.proto

Source group: `group-034109-57a8f88de403`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/storage/wal/walpb/record.go`
- **Purpose**: Hand-written validation helpers around WAL protobuf types (`Record`, `Snapshot`) to enforce runtime integrity checks not encoded in schema.
- **Important symbols/config**:
  - `ErrCRCMismatch`: sentinel error for checksum mismatch.
  - `(*Record).Validate(crc uint32)`: compares stored `rec.Crc` vs computed CRC and wraps mismatch with expected/computed hex values.
  - `ValidateSnapshotForWrite(e *Snapshot)`: rejects non-initial snapshots (`Index > 0`) missing `ConfState`; comment ties rule to etcd `>=3.5.0`.
- **Dependencies**: Go stdlib `errors`, `fmt`; relies on generated `Record`/`Snapshot` types from same package.
- **Integration role**: Acts as a guardrail at WAL write/validation boundaries so corrupted records or incomplete snapshot metadata are caught early.
- **Risks**:
  - Backward-compat tension: older WAL entries may lack `ConfState`; callers must apply this only for new writes (as function name indicates).
  - CRC correctness depends on caller providing CRC computed with the same algorithm/coverage.
- **Study notes**: This is the semantic policy layer; serialization logic lives in generated files. Error wrapping with `%w` enables `errors.Is(err, ErrCRCMismatch)`.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/storage/wal/walpb/record.pb.go`
- **Purpose**: `protoc-gen-gogo` generated Go implementation of wire-format encode/decode for WAL messages.
- **Important symbols/config**:
  - Types: `Record {Type int64, Crc uint32, Data []byte}` and `Snapshot {Index uint64, Term uint64, ConfState *raftpb.ConfState}`.
  - Generated methods: `Marshal*`, `Unmarshal`, `Size`, `XXX_*` compatibility shims, `skipRecord`, and parse errors (`ErrInvalidLengthRecord`, `ErrIntOverflowRecord`, `ErrUnexpectedEndOfGroupRecord`).
  - Registration/init: `proto.RegisterType`, `proto.RegisterFile`.
- **Dependencies**:
  - `github.com/golang/protobuf/proto` runtime.
  - `github.com/gogo/protobuf/gogoproto` (options import side effect).
  - `go.etcd.io/raft/v3/raftpb` for `ConfState`.
  - stdlib `fmt`, `io`, `math/bits`.
- **Integration role**: Core serialization contract for WAL persistence and replay; all on-disk compatibility of these messages depends on this schema-generated code.
- **Risks**:
  - Generated file is not for manual edits; drift must be done via `record.proto` + regeneration.
  - Legacy `github.com/golang/protobuf` API indicates older protobuf stack; upgrade/mixing with newer APIs can introduce subtle incompatibility.
  - Unknown fields are preserved in `XXX_unrecognized`, which helps forward compatibility but can mask schema drift if not monitored.
- **Study notes**: Focus review on `Unmarshal` bounds/overflow checks and `ConfState` optional handling; these are correctness-critical during WAL replay of possibly corrupted bytes.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/server/v3/storage/wal/walpb/record.proto`
- **Purpose**: Authoritative protobuf schema for WAL record envelope and snapshot metadata persisted by etcd WAL layer.
- **Important symbols/config**:
  - `syntax = "proto2"` with `package walpb`.
  - `go_package = "go.etcd.io/etcd/server/v3/storage/wal/walpb"`.
  - gogo options enabled globally: marshaler/sizer/unmarshaler generation; getters disabled.
  - `Record` fields: `type` (1), `crc` (2), `data` (3).
  - `Snapshot` fields: `index` (1), `term` (2), `conf_state` (3) with comment “populated since >=etcd-3.5.0”.
- **Dependencies**: Imports `gogoproto/gogo.proto` and `raftpb/raft.proto` (for `raftpb.ConfState`).
- **Integration role**: Single source of truth for wire compatibility; generated Go code and WAL on-disk bytes must remain in sync with this definition.
- **Risks**:
  - Field numbers/types are storage ABI; incompatible edits can break WAL replay across versions.
  - Proto2 optional semantics + `nullable=false` on scalars rely on zero-values in Go, which can blur “unset vs zero” intent.
  - Snapshot/raft metadata coupling (“Keep in sync with raftpb.SnapshotMetadata”) is a manual consistency requirement.
- **Study notes**: Any schema evolution should preserve tags and backward readability; add new fields with new numbers and keep old readers/writers behavior explicitly tested.

