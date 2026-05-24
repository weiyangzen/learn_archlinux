# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/raftpb/confchange.go

Source group: `group-034113-f910f4664051`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/raftpb/confchange.go`

- **Purpose**: Utility layer over Raft membership-change protobuf types, unifying legacy `ConfChange` (v1) and `ConfChangeV2`, plus parsing/format helpers for human-readable change lists.
- **Important symbols/configuration**:
  - `ConfChangeI` interface (`AsV2()`, `AsV1()`) enables polymorphic handling.
  - `MarshalConfChange(c ConfChangeI)` chooses `EntryType` (`EntryConfChange` vs `EntryConfChangeV2`) and marshals payload.
  - `ConfChange.AsV2()` maps single v1 change into one-element `ConfChangeV2.Changes`.
  - `ConfChangeV2.EnterJoint()` determines whether joint consensus is used and whether it auto-leaves.
  - `ConfChangeV2.LeaveJoint()` treats zero-value `ConfChangeV2` (ignoring `Context`) as “leave joint”.
  - `ConfChangesFromString` / `ConfChangesToString` map tokens (`v/l/r/u + nodeID`) to/from `[]ConfChangeSingle`.
- **Dependencies**: standard library `fmt`, `strconv`, `strings`; `github.com/gogo/protobuf/proto` for structural equality in `LeaveJoint`.
- **Integration role**: Bridge between higher-level Raft config-change proposals and log entry encoding; provides stable textual representation used by tests/debug tooling.
- **Risks**:
  - `EnterJoint()` panics on unknown transition enum values.
  - String parser is strict and space-delimited; malformed tokens fail fast.
  - `MarshalConfChange(nil)` intentionally emits zero-length V2 payload, which callers must interpret correctly.
- **Study notes**: This file encodes key semantics around joint-consensus entry/exit decisions; read alongside `ConfState` handling and proposal/apply paths in the Raft core.

---

### `sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/raftpb/confstate.go`

- **Purpose**: Equivalence checker for `ConfState` values that ignores ordering differences in repeated membership lists.
- **Important symbols/configuration**:
  - `ConfState.Equivalent(cs2 ConfState) error`:
    - Copies both states.
    - Sorts `Voters`, `Learners`, `VotersOutgoing`, `LearnersNext`.
    - Uses `reflect.DeepEqual` after normalization.
    - Returns descriptive diff including normalized and original inputs.
- **Dependencies**: `slices.Sort` (Go stdlib), `reflect.DeepEqual`, `fmt.Errorf`.
- **Integration role**: Validation helper for snapshot/config-state comparison where member order is not semantically meaningful.
- **Risks**:
  - Uses full deep equality after sorting; any future fields with different equivalence semantics could cause false mismatches.
  - Allocation/copy overhead is small but non-zero.
- **Study notes**: This is a semantic guardrail for config comparisons; useful when asserting state-machine correctness across serialization boundaries.

---

### `sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/raftpb/raft.pb.go`

- **Purpose**: Generated Go bindings and codec implementation for `raft.proto` messages/enums (`protoc-gen-gogo` output).
- **Important symbols/configuration**:
  - Enums: `EntryType`, `MessageType`, `ConfChangeTransition`, `ConfChangeType` with name/value maps and JSON enum unmarshaling.
  - Core message structs: `Entry`, `SnapshotMetadata`, `Snapshot`, `Message`, `HardState`, `ConfState`, `ConfChange`, `ConfChangeSingle`, `ConfChangeV2`.
  - Generated serialization API: `Marshal`, `MarshalToSizedBuffer`, `Unmarshal`, `Size`, plus legacy `XXX_*` compatibility methods.
  - Runtime registration in `init()` via `proto.RegisterEnum`, `proto.RegisterType`, `proto.RegisterFile`.
  - Low-level codec helpers: `encodeVarintRaft`, `skipRaft`, error sentinels (`ErrInvalidLengthRaft`, `ErrIntOverflowRaft`, `ErrUnexpectedEndOfGroupRaft`).
- **Dependencies**: `github.com/golang/protobuf/proto` runtime, blank import of `github.com/gogo/protobuf/gogoproto`, stdlib `fmt/io/math/math/bits`.
- **Integration role**: Wire-format contract for all Raft persistence/network/state-transfer paths; other raft packages rely on these exact field numbers/types.
- **Risks**:
  - Generated file: manual edits are fragile and will be overwritten.
  - Schema/enum changes require synchronized updates in non-proto logic (noted in comments for `MessageType` local/response classifications).
  - Compatibility constraints with protobuf runtime version (`ProtoPackageIsVersion3` assertion).
- **Study notes**: Treat this as authoritative encoding behavior; for semantic meaning, pair with `raft.proto` comments and raft core message-handling code.

---

### `sources/virtualization-containers/moby/vendor/go.etcd.io/raft/v3/raftpb/raft.proto`

- **Purpose**: Source schema for Raft wire/storage protobuf definitions and membership-change semantics.
- **Important symbols/configuration**:
  - `proto2` schema in package `raftpb`.
  - Gogo options enable generated marshal/size/unmarshal methods and disable getter/unrecognized/sizecache extras.
  - Enums define protocol constants: `EntryType`, `MessageType`, `ConfChangeTransition`, `ConfChangeType`.
  - Messages define persisted/transmitted state: `Entry`, `Message`, `Snapshot`, `HardState`, `ConfState`, `ConfChange`, `ConfChangeSingle`, `ConfChangeV2`.
  - Field-level comments capture operational semantics (log matching fields, snapshot expectations, storage-response coupling, joint consensus behavior).
- **Dependencies**: imports `gogoproto/gogo.proto` for generation annotations.
- **Integration role**: Single schema source used to generate `raft.pb.go`; governs compatibility across raft nodes/components.
- **Risks**:
  - Changing field numbers/types breaks backward compatibility.
  - Adding `MessageType` requires follow-up updates in raft utility classification logic/tests (explicitly documented).
  - Dual config-change APIs (`ConfChange` vs `ConfChangeV2`) require careful interoperability handling.
- **Study notes**: This file is the best entry point for protocol intent; comments are unusually rich and map directly to safety properties in Raft membership transitions.

