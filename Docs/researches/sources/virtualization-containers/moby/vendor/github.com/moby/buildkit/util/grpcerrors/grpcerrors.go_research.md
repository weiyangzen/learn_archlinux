# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/grpcerrors/grpcerrors.go

Source group: `group-033669-dfb0f47bfa48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/grpcerrors/grpcerrors.go`

**Purpose**
- Central error translation layer between internal BuildKit errors and gRPC wire errors.
- Preserves richer context (stack traces + typed metadata) across RPC boundaries.

**Important symbols / configuration**
- `ToGRPC(ctx, err)`: converts local errors into `status.Status` errors, normalizes code/message, appends details.
- `FromGRPC(err)`: reconstructs local error chain from gRPC status details.
- `Code(err)`: recursive code resolver with special handling for `errdefs.IsInternal` + `IsResourceExhausted`, `Code()` method, `GRPCStatus()`, `Unwrap() error`, `Unwrap() []error`, and context errors.
- `AsGRPCStatus(err)`: recursive extraction of first meaningful gRPC status from wrapped/joined errors.
- `WrapCode(err, code)`: force code via `withCodeError`.
- `TypedError` / `TypedErrorProto`: extension point for domain-specific error metadata.
- `errorHasMoreContext`: keeps original message if wrapper added context beyond status text.
- `each(...)`: walks both single and multi-unwrapped trees.

**Dependencies**
- gRPC status/code APIs: `google.golang.org/grpc/status`, `codes`.
- BuildKit internals: `errdefs`, `stack`, `bklog`.
- Detail packing/unpacking: `containerd/typeurl/v2`, `protobuf` Any/status types, JSON encoding.

**Integration role**
- Shared utility used by server/client interceptors to enforce consistent error semantics.
- Enables cross-process debugging by carrying stack traces and typed details via gRPC `Status.Details`.

**Risks / edge cases**
- Detail payloads are JSON-marshaled into `Any.Value` instead of standard proto binary marshal; interoperability depends on `typeurl` expectations.
- Unknown/unregistered detail types are silently preserved/logged, not reconstructed.
- `Code()` picks first non-`OK`/non-`Unknown` in multi-errors; ordering affects resulting code.
- `grpcStatusError.Error()` omits code prefix for `Unknown`, which may reduce observability consistency.
- Recursive traversal assumes unwrap graphs are acyclic.

**Study notes**
- Trace how `stack.Traces(err)` and `stack.Wrap/Enable` round-trip.
- Verify all custom typed errors register with `typeurl` to avoid dropped semantics.
- Compare behavior with Go `errors.Join` trees to ensure deterministic code selection.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/grpcerrors/intercept.go`

**Purpose**
- gRPC interceptors that apply the conversion policy from `grpcerrors.go` at RPC boundaries.

**Important symbols / configuration**
- `UnaryServerInterceptor`: wraps handler errors via `ToGRPC`.
- `StreamServerInterceptor`: stream variant, also converts with `ToGRPC`.
- `UnaryClientInterceptor`: converts inbound RPC errors back to local rich errors with `FromGRPC`.
- `StreamClientInterceptor`: returns `ToGRPC(ctx, err)` for stream creation errors.
- Env flag: `BUILDKIT_DEBUG_PANIC_ON_ERROR=1` enables panic path in unary server conversion anomaly check.

**Dependencies**
- gRPC interceptor interfaces (`grpc` package).
- BuildKit `stack` helper markers.
- `github.com/pkg/errors` + stdlib `log`/`os`.

**Integration role**
- Entry/exit hook layer: server side exports canonical gRPC errors; client side rehydrates richer local errors.

**Risks / edge cases**
- `StreamClientInterceptor` uses `ToGRPC` (not `FromGRPC`) on client receive path; this looks inconsistent with `UnaryClientInterceptor` and may prevent typed-detail rehydration for stream setup errors.
- Unary server anomaly branch wraps `err` (which is nil in that branch) with `pkg/errors.Wrap`, producing nil; debug panic/log may be ineffective.
- Stream server path does not preserve original error variable like unary path (less guard logic).

**Study notes**
- Validate expected direction for stream client conversion against call sites/tests.
- Add/inspect tests covering unary vs stream parity, especially typed-detail round trips and code/message preservation.

