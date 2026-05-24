# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/api/v3/etcdserverpb/rpc.pb.go

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/api/v3/etcdserverpb/rpc.pb.go`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/api/v3/etcdserverpb/rpc.pb.go/chunk-d44517978847-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/api/v3/etcdserverpb/rpc.pb.go/chunk-d44517978847-00002-of-00003_research.md` |
| 3 | 524288-682912 | `Docs/researches/chunks/sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/api/v3/etcdserverpb/rpc.pb.go/chunk-d44517978847-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d44517978847-00001-of-00003`

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/api/v3/etcdserverpb/rpc.pb.go` (chunk `00001/00003`)

**Purpose**
- Generated Go bindings (`protoc-gen-gogo`) for etcd v3 `rpc.proto`.
- Defines wire-format message structs, enums, oneof wrappers, marshal/unmarshal helpers, and gRPC client/server stubs.
- This chunk covers most core API domains: KV, Txn, Watch, Lease, Cluster membership, alarms, downgrade/status, and auth request/response models.

**Important symbols and configuration**
- Compatibility guards:
  - `const _ = proto.ProtoPackageIsVersion3`
  - `const _ = grpc.SupportPackageIsVersion4`
- Shared response metadata:
  - `ResponseHeader` (`cluster_id`, `member_id`, `revision`, `raft_term`) appears across almost all responses.
- Core enums:
  - `AlarmType`, `RangeRequest_SortOrder`, `RangeRequest_SortTarget`,
  - `Compare_CompareResult`, `Compare_CompareTarget`,
  - `WatchCreateRequest_FilterType`,
  - `AlarmRequest_AlarmAction`, `DowngradeRequest_DowngradeAction`.
- Transaction composition:
  - `RequestOp`/`ResponseOp` oneofs for nested KV ops in `TxnRequest`/`TxnResponse`.
  - `Compare` oneof target union (`version`, `create_revision`, `mod_revision`, `value`, `lease`).
- gRPC service APIs (in this chunk):
  - Full KV service client/server stubs (`Range`, `Put`, `DeleteRange`, `Txn`, `Compact`).
  - Full Watch service bidi streaming stubs.
  - Full Lease service unary + bidi keepalive stubs.
  - Cluster service stubs begin and are truncated at end of chunk.
- Proto runtime registration:
  - Large `init()` block with `RegisterEnum`, `RegisterType`, and `RegisterFile`.

**Dependencies**
- Protobuf/runtime:
  - `github.com/gogo/protobuf/gogoproto` (annotations),
  - `github.com/golang/protobuf/proto` (legacy runtime).
- gRPC:
  - `google.golang.org/grpc`, `codes`, `status`.
- Etcd API subpackages:
  - `go.etcd.io/etcd/api/v3/mvccpb` (KV/event payloads),
  - `go.etcd.io/etcd/api/v3/authpb` (auth permissions/options).
- Also imports OpenAPI/annotations packages for proto options side effects.

**Integration role**
- Serves as the vendored contract layer between Go code and etcd gRPC API.
- Any etcd client/server interaction in this repo relies on these exact message/service definitions and method paths (e.g. `"/etcdserverpb.KV/Range"`).

**Risks**
- Generated file: manual edits are fragile and overwritten on regeneration.
- Vendor drift risk: this file uses older protobuf runtime (`github.com/golang/protobuf`) and grpc compatibility constant `SupportPackageIsVersion4`; upstream/runtime mismatch can break builds.
- API misuse risk:
  - oneof misuse (`RequestOp`, `ResponseOp`, `Compare`, `WatchRequest`) can silently produce wrong request shape.
  - semantics-sensitive flags (`serializable`, `linearizable`, `physical`, watch `start_revision`) can cause stale reads/canceled watches/compaction errors.
- Security-sensitive payload fields exist in auth messages (`password`, `hashedPassword`, auth token response); logging these structs can leak credentials.

**Study notes**
- Treat comments on request fields as authoritative behavior docs (especially Range, Txn, Watch, Lease).
- For call flow tracing, map service methods to full gRPC method strings in client `Invoke/NewStream`.
- This is chunk 1/3 and ends mid-Cluster service descriptor; remaining services/helpers are likely in next chunks.

### Chunk 2: `chunk-d44517978847-00002-of-00003`

## `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/api/v3/etcdserverpb/rpc.pb.go` (chunk `d44517978847-00002-of-00003`)

### Purpose
This chunk is generated protobuf/grpc glue for etcd v3 RPCs. It defines:
- gRPC client/server contracts and handlers for **Maintenance** and **Auth** services.
- protobuf wire encode/decode (`Marshal*`, `Unmarshal`, `Size`) for core etcd request/response messages (KV, Txn, Watch, Lease, Cluster membership, Status, Alarm, Auth, Downgrade, Snapshot, Hash).

### Important symbols and configuration
- Service APIs:
  - `MaintenanceClient` / `MaintenanceServer`, `_Maintenance_serviceDesc`
  - `AuthClient` / `AuthServer`, `_Auth_serviceDesc`
- RPC method paths are hardcoded (for example `"/etcdserverpb.Maintenance/HashKV"`), so wire compatibility depends on these exact names.
- Stream shape:
  - `Maintenance/Snapshot` is **server-streaming** (`Maintenance_SnapshotClient`, `Maintenance_SnapshotServer`).
- Forward-compat placeholders:
  - `UnimplementedMaintenanceServer`, `UnimplementedAuthServer`.
- Serialization helpers:
  - `encodeVarintRpc`, `sovRpc`, `sozRpc`.
- Oneof-style wrappers:
  - `RequestOp_RequestRange|Put|DeleteRange|Txn`
  - `ResponseOp_ResponseRange|Put|DeleteRange|Txn`
  - `WatchRequest_CreateRequest|CancelRequest|ProgressRequest`
  - `Compare_Version|CreateRevision|ModRevision|Value|Lease`
- Notable message flags/fields visible here:
  - `RangeRequest`: `Serializable`, `KeysOnly`, `CountOnly`, revision filters.
  - `WatchCreateRequest`: `ProgressNotify`, `Filters`, `PrevKv`, `Fragment`.
  - `StatusResponse`: raft/db fields, `Errors`, `StorageVersion`, `DowngradeInfo`.
  - `AuthUserAddRequest` / `AuthUserChangePasswordRequest`: both plaintext `Password` and `HashedPassword` fields exist in wire model.

### Dependencies
- `google.golang.org/grpc` for transport and handler registration.
- `google.golang.org/grpc/status` + `codes` for unimplemented errors.
- `mvccpb` message types (`KeyValue`, `Event`) embedded in KV/watch payloads.
- Standard libs used in codec paths: `io`, `fmt`, `math/bits`.

### Integration role
This file is the vendored contract boundary between moby code and etcd API v3:
- Callers use typed clients (`NewMaintenanceClient`, `NewAuthClient`) instead of manual protobuf/grpc plumbing.
- Servers satisfy generated interfaces and register descriptors.
- All etcd wire compatibility (field numbers, oneof tags, method names) is enforced here.

### Risks
- Generated file: manual edits are fragile and likely overwritten by regeneration.
- Wire compatibility risk: changing tags/order/types in generated code breaks cross-version RPC interoperability.
- Security/handling risk: auth messages can carry plaintext password fields on the wire; callers must enforce transport security and safe logging.
- Operational risk: `Hash` is marked test-only in comments (no MVCC lock guarantees); misuse can produce misleading consistency checks.
- Memory/perf risk: `XXX_unrecognized` retention and large repeated fields/snapshot blobs can increase allocations.

### Study notes
- Treat this as **generated output**, and study `rpc.proto` for source-of-truth semantics.
- For debugging RPC failures, map errors to:
  1. method full path in service descriptors,
  2. oneof wrapper selected in `RequestOp`/`ResponseOp`/`WatchRequest`,
  3. wire-type checks in `Unmarshal` switch cases.
- This chunk ends mid-`Unmarshal` flow (`LeaseGrantResponse`), so full decode coverage continues in the next chunk.

### Chunk 3: `chunk-d44517978847-00003-of-00003`

## CHUNK Notes: `rpc.pb.go` (bytes `524288-682912`, tail segment)

### Purpose
This chunk is generated Protobuf decode logic (`Unmarshal`) for etcd v3 RPC messages in `etcdserverpb`. It handles binary wire parsing for lease, cluster membership, maintenance, downgrade/status, and auth request/response types.

### Important symbols and configuration
- Repeated pattern: `func (m *Type) Unmarshal(dAtA []byte) error`
- Core parser mechanics:
  - Varint tag decode (`wire`, `fieldNum`, `wireType`)
  - Per-field `wireType` checks with explicit errors on mismatch
  - Bounds and overflow guards (`ErrIntOverflowRpc`, `ErrInvalidLengthRpc`, `io.ErrUnexpectedEOF`)
  - Unknown field retention via `m.XXX_unrecognized`
- Shared unknown-field helper:
  - `skipRpc(dAtA []byte) (n int, err error)` supports wire types `0/1/2/3/4/5`, group-depth tracking, and robust erroring
- Shared errors:
  - `ErrInvalidLengthRpc`
  - `ErrIntOverflowRpc`
  - `ErrUnexpectedEndOfGroupRpc`

### Key message families visible in this chunk
- Lease APIs: revoke/checkpoint/keepalive/timetolive/list leases
- Cluster membership APIs: `Member*` add/remove/update/list/promote
- Maintenance/admin APIs: `Defragment*`, `MoveLeader*`, `Alarm*`, `Status*`, `Downgrade*`
- Auth APIs: enable/disable/status/authenticate, user/role CRUD, permission grant/revoke
- Cross-package embedded auth payloads:
  - `authpb.UserAddOptions`
  - `authpb.Permission`

### Dependencies
- Standard library: `fmt`, `io`
- Generated sibling types in same package: `ResponseHeader`, `Member`, `LeaseCheckpoint`, `DowngradeInfo`, etc.
- External generated auth package: `authpb` (for nested auth option/permission messages)

### Integration role
This code is the decode boundary between gRPC/protobuf transport bytes and strongly typed etcd API structs. Upstream RPC handlers depend on these `Unmarshal` methods to safely reconstruct request/response payloads and preserve forward compatibility (unknown fields).

### Risks and caveats
- Generated file: manual edits are brittle and will be overwritten by codegen.
- Security/perf sensitivity:
  - Large repeated/string/bytes fields can amplify allocations (`append`, `make`, `copy`).
  - `XXX_unrecognized` retention can accumulate memory for unknown tags.
- Auth-related messages in this segment include plaintext password fields (`Password`) and hashed variants (`HashedPassword`); callers must ensure safe handling/log redaction above this layer.
- Legacy protobuf pattern (`XXX_unrecognized`) indicates older generator/runtime style, worth tracking during dependency upgrades.

### Study notes
- For protocol debugging, start with:
  1. `skipRpc` behavior for unknown tags/groups
  2. Wire-type expectations per field (common source of decode failures)
  3. High-value admin/auth structs (`StatusResponse`, `AuthenticateRequest/Response`, `AuthRoleGrantPermissionRequest`)
- To understand full semantics, pair this chunk with the `.proto` definitions and service handler implementations; this chunk only shows wire decode mechanics, not business logic.
