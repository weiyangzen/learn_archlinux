# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/errdefs/errdefs_vtproto.pb.go

Source group: `group-033613-156f59475ccd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `compatibility.go`
- **Purpose**: Defines a typed error wrapper for unsupported compatibility-version features.
- **Important symbols/config**:
  - `UnsupportedCompatibilityFeatureError` embeds `*CompatibilityFeature` + underlying `error`.
  - `NewUnsupportedCompatibilityFeatureError(version, feature)` constructor.
  - `(*CompatibilityFeature).WrapError(err)` for chaining.
  - `init()` registers `CompatibilityFeature` with `typeurl` as `errdefs.CompatibilityFeature+json`.
- **Dependencies**: `containerd/typeurl/v2`, `buildkit/util/grpcerrors`, stdlib `fmt`.
- **Integration role**: Enables rich typed error transport (likely across gRPC boundaries) via `ToProto()`.
- **Risks**:
  - Message text is stringly and not stable API.
  - Wrapped `error` may be nil, so behavior differs between base vs nested errors.
- **Study notes**: This file follows the recurring errdefs pattern: proto payload + wrapper + `WrapError` + `ToProto`.

### `context.go`
- **Purpose**: Provides robust cancellation detection with gRPC/containerd edge-case handling.
- **Important symbols/config**:
  - `IsCanceled(ctx, err)` checks `errors.Is(err, context.Canceled)` and gRPC code `codes.Canceled`.
  - Fallback heuristic: if `context.Cause(ctx)` is canceled, treat `EOF` or `"context canceled"` text in `err` as cancellation.
- **Dependencies**: stdlib `context`, `errors`, `strings`; `grpcerrors.Code`; `grpc/codes`.
- **Integration role**: Central helper for normalizing cancellation semantics in solver/stream workflows.
- **Risks**:
  - String matching (`"EOF"`) can create false positives/fragility.
  - Depends on `context.Cause(ctx)` being meaningful in caller context.
- **Study notes**: Documents known mismatch: stream cancel + later `Recv` may not produce canonical canceled status.

### `errdefs.pb.go`
- **Purpose**: Generated Go protobuf types for `errdefs.proto` schema.
- **Important symbols/config**:
  - Core messages: `Vertex`, `Source`, `Frontend`, `FrontendCap`, `CompatibilityFeature`, `Subrequest`, `Solve`, `FileAction`, `ContentCache`.
  - `Solve` includes `oneof Subject` (`file` or `cache`) and `description` map.
  - Descriptor/init wiring: `TypeBuilder`, dependency indexes to `pb.SourceInfo`, `pb.Range`, `pb.Op`.
- **Dependencies**: `google.golang.org/protobuf/*`, `buildkit/solver/pb`.
- **Integration role**: Canonical data model used by typed error wrappers and serialization logic.
- **Risks**:
  - Generated file; manual edits will be lost.
  - Schema changes must stay synchronized with `proto` + all generated outputs.
- **Study notes**: Uses modern protobuf runtime and explicit oneof wrapper types `Solve_File`/`Solve_Cache`.

### `errdefs.proto`
- **Purpose**: Source schema defining structured solver error metadata.
- **Important symbols/config**:
  - `option go_package = "github.com/moby/buildkit/solver/errdefs"`.
  - `Solve` captures graph context (`inputIDs`, `mountIDs`, `op`), failure subject (`oneof file/cache`), and arbitrary `description`.
  - `Source` ties error locations to `pb.SourceInfo` and `pb.Range`.
- **Dependencies**: Imports `github.com/moby/buildkit/solver/pb/ops.proto`.
- **Integration role**: Contract for wire format and cross-component compatibility for rich error details.
- **Risks**:
  - Field numbering and oneof semantics are backward-compat sensitive.
  - Map/oneof evolution must preserve protobuf compatibility rules.
- **Study notes**: Keep this as the single source of truth; regenerate both `pb.go` and `vtproto` after edits.

### `errdefs_vtproto.pb.go`
- **Purpose**: Generated high-performance protobuf methods (clone/equal/marshal/unmarshal/size) via vtprotobuf.
- **Important symbols/config**:
  - `CloneVT`, `EqualVT`, `MarshalVT`, `UnmarshalVT`, `SizeVT` for each message.
  - Oneof-specific handlers for `Solve_File` and `Solve_Cache`.
  - Preserves/handles `unknownFields`.
- **Dependencies**: `planetscale/vtprotobuf/protohelpers`, protobuf runtime, `buildkit/solver/pb`.
- **Integration role**: Fast-path serialization/deserialization likely used in performance-sensitive solver paths.
- **Risks**:
  - Generated code complexity raises maintenance/debug cost.
  - Assumes companion pb types also expose VT methods (`pb.Op`, `pb.Range`, etc.).
- **Study notes**: Treat as derived artifact; investigate generator flags if behavior/perf needs tuning.

### `frontend.go`
- **Purpose**: Typed error wrapper for frontend execution failures.
- **Important symbols/config**:
  - `FrontendError` with special `Error()` behavior: if nested, return inner message only (avoids runaway nested text).
  - `(*Frontend).WrapError(err)`.
  - `Frontends(err)` recursively extracts all wrapped frontend contexts.
  - `init()` registers `Frontend` typeurl key `errdefs.Frontend+json`.
- **Dependencies**: stdlib `errors`, `fmt`; `typeurl`; `grpcerrors`.
- **Integration role**: Carries frontend identity metadata while preserving root error chain.
- **Risks**:
  - Error-string suppression may hide intermediate context in plain-text logs.
  - `Frontends()` order is chain-dependent (inner-first then append current).
- **Study notes**: Pattern is similar to `Sources(err)` in `source.go`.

### `frontendcap.go`
- **Purpose**: Error type for unsupported frontend capabilities.
- **Important symbols/config**:
  - `UnsupportedFrontendCapError`, `NewUnsupportedFrontendCapError(name)`.
  - `(*FrontendCap).WrapError(err)`.
  - Typeurl registration `errdefs.FrontendCap+json`.
- **Dependencies**: `fmt`, `typeurl`, `grpcerrors`.
- **Integration role**: Encodes capability negotiation failures in structured form.
- **Risks**: Capability names are plain strings; no enum enforcement.
- **Study notes**: Mirrors `subrequest`/`compatibility` patterns closely.

### `jobs.go`
- **Purpose**: Defines “job not found” error with gRPC status code metadata.
- **Important symbols/config**:
  - `UnknownJobError{id string}`.
  - `Code() codes.Code` returns `codes.NotFound`.
  - `NewUnknownJobError(id)`.
- **Dependencies**: `fmt`, `google.golang.org/grpc/codes`.
- **Integration role**: Lets upstream gRPC handling map missing-job failures to NotFound status cleanly.
- **Risks**: `id` only stored privately; no accessor if callers need structured retrieval.
- **Study notes**: Simple status-bearing error, separate from proto-typed wrapper family.

### `op.go`
- **Purpose**: Adds operation context (`pb.Op`, description map) to arbitrary errors.
- **Important symbols/config**:
  - `OpError` with embedded `error`, `Op`, `Description`.
  - `WithOp(err, anyOp, opDesc)` only wraps when `anyOp` is `*pb.Op`.
- **Dependencies**: `buildkit/solver/pb`.
- **Integration role**: Intermediate enrichment step consumed later by `WithSolveError`.
- **Risks**:
  - Silent no-op if `anyOp` has wrong dynamic type.
  - `Description` map passed by reference (caller mutation could affect stored context).
- **Study notes**: This is bridge metadata; not directly registered as typed proto.

### `solve.go`
- **Purpose**: Top-level typed solve failure wrapper carrying graph/operation context.
- **Important symbols/config**:
  - `SolveError{*Solve, Err}` with `ToProto()`.
  - `WithSolveError(err, subject, inputIDs, mountIDs)` builds `Solve`, and hoists `Op`/`Description` from nested `OpError` when present.
  - `IsSolve_Subject` alias exported for oneof compatibility.
  - Custom JSON via legacy `jsonpb` marshaling/unmarshaling.
  - Typeurl registration `errdefs.Solve+json`.
- **Dependencies**: `typeurl`, `grpcerrors`, `buildkit/solver/pb`, `golang/protobuf/jsonpb`, stdlib `errors`, `bytes`.
- **Integration role**: Central structured error envelope for solve/execution failures.
- **Risks**:
  - Uses deprecated `github.com/golang/protobuf/jsonpb` (suppressed by `nolint`).
  - Keeps original `Err` chain; large nested stacks can propagate.
- **Study notes**: `WithSolveError` is key composition point tying op metadata + failure subject together.

### `source.go`
- **Purpose**: Wraps errors with source-location metadata and prints highlighted context.
- **Important symbols/config**:
  - `WithSource(err, src)` and `SourceError`.
  - `Sources(err)` recursively collects source contexts.
  - `(*Source).Print(w)` renders filename and nearby lines; marks matched ranges with `>>>`.
  - Helpers: `containsLine`, `getStartEndLine`.
- **Dependencies**: `buildkit/solver/pb`, `grpcerrors`, `github.com/pkg/errors`, stdlib `fmt/io/strings`.
- **Integration role**: Converts parse/build errors into human-friendly, source-anchored diagnostics.
- **Risks**:
  - Assumes `si.Data` newline splitting matches source encoding.
  - Range handling uses line numbers only; columns ignored in print output.
  - Uses `pkg/errors` `As` instead of stdlib (mixed error packages across codebase).
- **Study notes**: Good entry point for understanding user-visible error reporting quality.

### `subrequest.go`
- **Purpose**: Structured error for unsupported subrequests.
- **Important symbols/config**:
  - `UnsupportedSubrequestError`, `NewUnsupportedSubrequestError(name)`.
  - `(*Subrequest).WrapError(err)`.
  - Typeurl registration `errdefs.Subrequest+json`.
- **Dependencies**: `fmt`, `typeurl`, `grpcerrors`.
- **Integration role**: Encodes unsupported auxiliary request types in transportable form.
- **Risks**: Same stringly-typed naming tradeoff as other capability/request errors.
- **Study notes**: Minimal wrapper pattern; nearly identical to frontend capability and compatibility wrappers.

### `vertex.go`
- **Purpose**: Attaches failing solver vertex digest (and source type registration) to errors.
- **Important symbols/config**:
  - `VertexError{*Vertex, error}`, `WrapVertex(err, digest.Digest)`, `(*Vertex).WrapError(err)`.
  - `init()` registers both `Vertex` and `Source` with typeurl.
- **Dependencies**: `typeurl`, `grpcerrors`, `opencontainers/go-digest`.
- **Integration role**: Links failures back to build graph vertex identity for debugging and provenance.
- **Risks**:
  - Digest stored as string; validity depends on caller-provided `digest.Digest`.
- **Study notes**: Registration of `Source` here complements source-specific wrapper logic in `source.go`.

