# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/pb/gateway_grpc.pb.go

Source group: `group-033592-ab1cd9abe722`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/pb/caps.go`
- **Purpose:** Defines the frontend gateway capability IDs and registers the local capability list (`Caps`) at init time.
- **Important symbols/config:**
  - `var Caps apicaps.CapList`
  - Capability constants like `CapSolveBase`, `CapGatewayExec`, `CapFrontendInputs`, `CapSourceMetaResolver...`
  - `init()` calls `Caps.Init(apicaps.Cap{...})` for each capability, mostly `Enabled: true`, `Status: experimental`.
  - Policy comment: incompatible protocol changes require a new capability; stable caps should not be disabled.
- **Dependencies:** `github.com/moby/buildkit/util/apicaps`.
- **Integration role:** Acts as feature-negotiation surface between frontend clients and gateway/bridge server behavior.
- **Risks:**
  - Drift risk if `.proto` capability annotations and this list diverge.
  - Most caps are still marked experimental; behavior may vary across BuildKit versions.
  - Some comments are copy-paste inconsistent (several “CapGatewayExecExtraHosts” comment labels), which can mislead maintainers.
- **Study notes:** Track caps together with `gateway.proto` RPC comments; this file is the compatibility contract for feature gating.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/pb/exit.go`
- **Purpose:** Defines typed exit-status error mapping for gateway exec process failures.
- **Important symbols/config:**
  - `UnknownExitStatus = 255` mirrors containerd constant to avoid importing containerd.
  - `init()` registers `ExitMessage` with `typeurl`.
  - `ExitError` with methods `ToProto()`, `Error()`, `Unwrap()`.
  - `(*ExitMessage).WrapError(err)` wraps transport error into `ExitError`.
- **Dependencies:** `containerd/typeurl/v2`, `buildkit/util/grpcerrors`, `fmt`.
- **Integration role:** Bridges gRPC typed-error transport and Go error handling for `ExecProcess` lifecycle.
- **Risks:**
  - `Error()` returns wrapped `Err.Error()` when present, so exit code may be hidden in human-readable output unless caller inspects `ExitCode`.
  - `255` conflates “process not started” and “status unavailable” unless caller checks surrounding context.
- **Study notes:** Useful when tracing non-zero exec exits across stream/gRPC boundaries.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/pb/gateway.pb.go`
- **Purpose:** Generated Go protobuf bindings for `gateway.proto` (messages, enums, reflection metadata, service descriptor data).
- **Important symbols/config:**
  - Core domain types: `Result`, `Ref`, `RefMap`, `SolveRequest/Response`, `ExecMessage`, `ResolveSource*`, `WarnRequest`.
  - Oneofs:
    - `Result.result` supports deprecated and current ref formats.
    - `ExecMessage.Input` multiplexes init/stdin/stdout/resize/start/exit/done/signal.
  - Capability-adjacent fields appear in request types (`CacheImports`, `FrontendInputs`, `Evaluate`, attestation fields, etc.).
  - Raw descriptor and `TypeBuilder` wire runtime reflection/registration.
- **Dependencies:** protobuf runtime + many BuildKit protos (`solver/pb`, `sourcepolicy/pb`, `apicaps/pb`, worker types, fsutil stat, google status/timestamp).
- **Integration role:** Serialization contract used by both client and server code; authoritative Go types consumed by higher-level gateway APIs.
- **Risks:**
  - Generated file; manual edits will be overwritten.
  - Backward-compatibility burden is visible via deprecated fields kept in active structs.
  - Field naming mixes proto style and Go-exported names (`Ref`, `FilePath`, `allowResultReturn`) and can cause usage mistakes.
- **Study notes:** For behavior, prefer reading `gateway.proto`; use this file for exact Go field names and oneof wrappers.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/pb/gateway.proto`
- **Purpose:** Canonical API schema for BuildKit frontend `LLBBridge` gRPC service.
- **Important symbols/config:**
  - Service `LLBBridge` defines solve/read/stat/evaluate/ping/inputs/container/exec/warn RPCs.
  - Capability annotations in comments (`apicaps:Cap...`) map RPC availability to capability negotiation.
  - Key protocol shapes:
    - `Result` with deprecated and modern ref representations.
    - `SolveRequest` with cache imports, frontend inputs, evaluation, source policy controls.
    - `ExecMessage` bidi streaming process protocol with control/data events.
    - Source metadata resolution (`ResolveSourceMeta*`) including image attestation chain and HTTP checksum request/response.
- **Dependencies:** Imports BuildKit worker/solver/policy/apicaps protos plus fsutil stat and Google protobuf types.
- **Integration role:** Single source of truth that drives `gateway.pb.go` and `gateway_grpc.pb.go`; cross-version API contract.
- **Risks:**
  - Deprecated fields remain in protocol for compatibility; incorrect client assumptions can break across versions.
  - Capability comments are advisory metadata; enforcement must happen in implementation.
  - Streaming exec protocol is stateful and easy to misuse (ordering of `Init`, `Started`, `Exit`, `Done`, FD messages).
- **Study notes:** Start protocol understanding here, then validate generated Go mappings in `gateway.pb.go`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/pb/gateway_grpc.pb.go`
- **Purpose:** Generated gRPC client/server stubs for `LLBBridge`.
- **Important symbols/config:**
  - Method constants like `LLBBridge_Solve_FullMethodName`.
  - `LLBBridgeClient` and concrete `lLBBridgeClient` with unary invoke helpers.
  - `ExecProcess` exposed as generic bidi stream (`grpc.BidiStreamingClient/Server[ExecMessage, ExecMessage]`).
  - `LLBBridgeServer` interface + `UnimplementedLLBBridgeServer`.
  - `RegisterLLBBridgeServer` includes embedded-by-value safety check.
- **Dependencies:** `google.golang.org/grpc` and `grpc/status/codes`; requires gRPC-Go v1.64+ per compile assertion.
- **Integration role:** Runtime transport layer binding generated proto messages to gRPC method handlers and registration metadata.
- **Risks:**
  - Implementers must embed `UnimplementedLLBBridgeServer` by value to avoid runtime panic path.
  - Capability comments are present but not enforced at stub level.
  - As generated code, local manual fixes are non-durable.
- **Study notes:** Use this file for call patterns and server registration mechanics; pair with `gateway.proto` for intended semantics.

