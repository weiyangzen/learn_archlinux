# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/proto/grpc_gcp/transport_security_common.pb.go

Source group: `group-034419-ebed828ddade`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/proto/grpc_gcp/altscontext.pb.go`

- **Purpose**: Generated protobuf model for ALTS channel context (`AltsContext`) returned/consumed by gRPC ALTS internals, carrying negotiated protocol metadata and peer/local identity attributes.
- **Important symbols/configuration**:
  - `type AltsContext` with fields: `ApplicationProtocol`, `RecordProtocol`, `SecurityLevel`, `PeerServiceAccount`, `LocalServiceAccount`, `PeerRpcVersions`, `PeerAttributes`.
  - `PeerAttributes` is a protobuf map (`map[string]string`) encoded via synthetic `PeerAttributesEntry`.
  - Proto runtime wiring: `File_grpc_gcp_altscontext_proto`, raw descriptor gzip, type/dependency index tables.
- **Dependencies**:
  - Depends on `transport_security_common.proto` types: `SecurityLevel`, `RpcProtocolVersions`.
  - Uses protobuf runtime packages (`protoreflect`, `protoimpl`) and Go `unsafe` for descriptor byte slicing/compression.
- **Integration role**:
  - Shared data contract for ALTS context propagation across gRPC credentials/handshake layers in vendored `grpc_gcp` package.
  - Primarily consumed via getters and marshaling/unmarshaling, not hand-written business logic.
- **Risks**:
  - Generated file: manual edits are brittle and will be overwritten.
  - `unsafe` descriptor handling assumes generator/runtime compatibility.
  - `GetSecurityLevel()` defaults to `SECURITY_NONE` when unset; callers must distinguish unset vs explicit low-security semantics.
- **Study notes**:
  - Treat as schema artifact; behavior of interest is in code that constructs/interprets `AltsContext`, not here.
  - Look at call sites where `PeerAttributes` and `PeerRpcVersions` are validated or logged.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/proto/grpc_gcp/handshaker.pb.go`

- **Purpose**: Core generated protobuf schema for ALTS/TLS handshaker protocol, including request/response stream payloads and negotiated results.
- **Important symbols/configuration**:
  - Enums: `HandshakeProtocol` (`UNSPECIFIED`, `TLS`, `ALTS`), `NetworkProtocol` (`UNSPECIFIED`, `TCP`, `UDP`).
  - Identity/address primitives: `Endpoint`, `Identity` (`oneof` `service_account` or `hostname` + attributes).
  - Request flow types:
    - `StartClientHandshakeReq`
    - `StartServerHandshakeReq` (includes `handshake_parameters` map keyed by enum int value)
    - `NextHandshakeMessageReq`
    - Wrapper `HandshakerReq` (`oneof`: client_start/server_start/next)
  - Response flow types:
    - `HandshakerResult` (negotiated protocols, key data, identities, peer RPC versions, negotiated transport)
    - `HandshakerStatus` (code/details)
    - `HandshakerResp` (outgoing frames, bytes consumed, optional result/status)
  - Service descriptor metadata includes bidirectional streaming `HandshakerService.DoHandshake`.
- **Dependencies**:
  - Depends on shared transport types: `RpcProtocolVersions`, `TransportProtocolPreferences`, `NegotiatedTransportProtocol`.
  - Protobuf runtime (`protoimpl`, `protoreflect`) and generated oneof wrapper machinery.
- **Integration role**:
  - Defines the wire contract between gRPC ALTS client/server handshaker logic and handshaker service process.
  - Encodes multi-round-trip handshake state machine inputs/outputs over a bidi stream.
- **Risks**:
  - `KeyData` may exceed required key length; downstream must truncate correctly per record protocol.
  - `handshake_parameters` uses `int32` keys (enum-as-int workaround), increasing risk of invalid/unknown keys.
  - Partial frame handling (`in_bytes`, `out_frames`, `bytes_consumed`) requires strict caller correctness to avoid desync.
  - Optional sensitive fields (`access_token`, `token`) can leak if logged.
- **Study notes**:
  - Focus on state-machine semantics: exactly one start message then one/more `next` messages.
  - Inspect consumers for validation of `status`, forwarding of non-empty `out_frames` on failure, and handling of `keep_channel_open`.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/proto/grpc_gcp/handshaker_grpc.pb.go`

- **Purpose**: Generated gRPC service/client stubs for `HandshakerService` bidi streaming RPC.
- **Important symbols/configuration**:
  - `HandshakerServiceClient.DoHandshake(...)` returns `grpc.BidiStreamingClient[HandshakerReq, HandshakerResp]`.
  - `HandshakerServiceServer` interface with `DoHandshake(grpc.BidiStreamingServer[...])`.
  - Registration: `RegisterHandshakerServiceServer`, service descriptor `HandshakerService_ServiceDesc`.
  - Compile-time compatibility guard: `grpc.SupportPackageIsVersion9` (requires gRPC-Go v1.64+).
  - Default server implementation: `UnimplementedHandshakerServiceServer`.
- **Dependencies**:
  - `google.golang.org/grpc` plus `codes`/`status`.
  - Message types from `handshaker.pb.go`.
- **Integration role**:
  - Thin transport binding layer used by ALTS handshaker client/server implementation to open and serve handshake streams.
  - Provides backward-compatible stream type aliases for old non-generic references.
- **Risks**:
  - Implementations must embed `UnimplementedHandshakerServiceServer` by value; pointer nil embedding can panic (guard checks this).
  - Version skew with gRPC runtime may break generated generic streaming expectations.
- **Study notes**:
  - No handshake policy logic here; only RPC plumbing.
  - Real behavior lives in service implementation and caller stream loop.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/alts/internal/proto/grpc_gcp/transport_security_common.pb.go`

- **Purpose**: Shared generated protobuf definitions for transport-security primitives reused across ALTS context and handshaker schemas.
- **Important symbols/configuration**:
  - `SecurityLevel` enum ordered by increasing security: `SECURITY_NONE`, `INTEGRITY_ONLY`, `INTEGRITY_AND_PRIVACY`.
  - `RpcProtocolVersions` with nested `Version {major, minor}` for min/max supported RPC protocol versions.
  - `TransportProtocolPreferences` (ordered protocol preference list).
  - `NegotiatedTransportProtocol` (single selected protocol).
- **Dependencies**:
  - Pure protobuf runtime dependencies; no service definitions.
- **Integration role**:
  - Canonical type source for version negotiation and transport preference signaling in handshaker and ALTS context messages.
- **Risks**:
  - Comment explicitly requires security-level ordering stability; reordering enum values would be semantically breaking.
  - Min/max RPC versions require consumer-side comparison logic; schema alone does not enforce valid ranges.
- **Study notes**:
  - Useful as baseline vocabulary file before reading handshake negotiation code paths.
  - Because it is vendored/generated, changes should originate from upstream proto + regeneration, not local edits.

