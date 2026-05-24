## CHUNK Notes — `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/pb/gateway_vtproto.pb.go` (bytes 262144–372492)

### Purpose
This chunk is generated `vtproto` decode logic (`UnmarshalVT`) for many BuildKit gateway protobuf messages. It converts wire-format protobuf bytes into Go structs efficiently, with explicit bounds checks and unknown-field retention.

### Important symbols / configuration
- `UnmarshalVT(dAtA []byte) error` methods for many message types:
  - Source/solve path: `ResolveSourceHTTPRequest`, `ChecksumRequest`, `ChecksumResponse`, `SolveRequest`, `CacheOptionsEntry`, `SolveResponse`.
  - File APIs: `ReadFileRequest/Response`, `FileRange`, `ReadDirRequest/Response`, `StatFileRequest/Response`.
  - Session/control: `EvaluateRequest/Response`, `PingRequest`, `PongResponse`, `WarnRequest/Response`.
  - Container/exec: `NewContainerRequest/Response`, `ReleaseContainerRequest/Response`, `ExecMessage`, `InitMessage`, `ExitMessage`, `StartedMessage`, `DoneMessage`, `FdMessage`, `ResizeMessage`, `SignalMessage`.
  - Content descriptor: `Blob`, `Descriptor`.
- Core parse helpers/patterns:
  - Varint/wire parsing loops with overflow guards.
  - `protohelpers.ErrIntOverflow`, `protohelpers.ErrInvalidLength`, `io.ErrUnexpectedEOF`.
  - `protohelpers.Skip(...)` + `m.unknownFields` append for forward compatibility.
- Notable field structures:
  - Maps: `FrontendOpt`, `FrontendInputs`, `Attrs`, `Annotations`.
  - Repeated messages: `CacheImports`, `Workers`, `Ranges`, `Mounts`, `ExtraHosts`, etc.
  - Oneof handling: `ExecMessage.Input` (`Init`, `File`, `Resize`, `Started`, `Exit`, `Done`, `Signal`).

### Dependencies visible in chunk
- Protobuf runtime/helpers: `proto`, `protohelpers`.
- Google/protobuf types: `timestamppb.Timestamp`, `status.Status`.
- BuildKit/internal proto packages: `pb`, `pb1`, `pb2`.
- Worker/fs types: `types.Stat`, `types1.WorkerRecord`.

### Integration role
This code is the wire decode boundary for BuildKit gateway RPC payloads. Higher-level gateway/session/container features depend on these methods to materialize requests/responses accurately and preserve unknown fields when newer peers send extra data.

### Risks / edge cases
- Generated code is schema-coupled; manual edits are fragile and will be overwritten.
- Large/untrusted payloads can still drive high allocations (maps/slices/repeated fields) despite bounds checks.
- Map entry parsing assigns last value for duplicate keys (protobuf map semantics), which can hide earlier entries.
- `ExecMessage` oneof decoding replaces/updates `Input`; consumers must handle message ordering/state externally.
- Several empty response/request messages only retain `unknownFields`; behavior changes rely entirely on schema evolution.

### Study notes
- Treat this file as generated; inspect corresponding `.proto` definitions for semantic intent.
- For behavior debugging, focus on field numbers and wire types in each `switch fieldNum`.
- For compatibility issues, inspect unknown-field handling and fallback `proto.Unmarshal` branches (e.g., `types.Stat`, `status.Status`).
