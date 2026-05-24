# Research: sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/apierror/apierror.go

Source group: `group-033462-e10caefca212`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/apierror/apierror.go`

**Purpose**
- Provides a unified `APIError` wrapper for both gRPC (`status.Status`) and HTTP (`googleapi.Error`) failures.
- Normalizes error details into typed `google/rpc/error_details` messages (`ErrDetails`) so callers can inspect structured failure metadata instead of parsing raw text.

**Important symbols / behavior**
- `canonicalMap` + `toCode(httpCode int)`: maps HTTP status to closest gRPC `codes.Code`, with fallback buckets (`2xx -> OK`, `4xx -> FailedPrecondition`, `5xx -> Internal`, else `Unknown`).
- `ErrDetails`: typed slots for common detail protos (`ErrorInfo`, `BadRequest`, `RetryInfo`, etc.) plus `Unknown []interface{}` for unrecognized detail payloads.
- `ErrDetails.ExtractProtoMessage(v proto.Message)`: searches `Unknown` for same protobuf type and `proto.Merge`s into caller-provided message.
- `APIError` fields: original wrapped error (`err`), parsed gRPC status (`status`), parsed HTTP error (`httpErr`), and parsed detail bundle (`details`).
- `FromError` / `ParseError`: construct `APIError` from either gRPC or HTTP errors; optional wrapping preserves original error chain.
- `parseDetails(details []interface{})`: type-switch converts known detail messages; unknowns retained.
- `parseHTTPDetails(gae *googleapi.Error)`: decodes HTTP JSON error body into internal proto schema, unmarshals `Any` details, then reuses `parseDetails`.
- `Error()`, `Message()`, `GRPCStatus()`, `HTTPCode()`: expose formatted text, raw message, status compatibility, and HTTP code access.

**Dependencies**
- gRPC/status stack: `google.golang.org/grpc/status`, `codes`.
- Google HTTP client error type: `google.golang.org/api/googleapi`.
- Error detail protos: `google.golang.org/genproto/googleapis/rpc/errdetails`.
- Protobuf parsing: `proto`, `protojson`.
- Internal bridge schema: `github.com/googleapis/gax-go/v2/apierror/internal/proto` (for HTTP JSON error shape).

**Integration role in repo**
- Vendored utility layer for Google API client libs: lets higher-level code handle cloud API failures uniformly regardless of transport (HTTP vs gRPC).
- Supports downstream logic that branches on structured reason/domain/metadata or retry hints without transport-specific parsing.

**Risks / edge cases**
- HTTP→gRPC mapping is approximate; some `4xx/5xx` statuses may lose semantic precision via fallback buckets.
- `parseHTTPDetails` silently drops malformed/nonconforming error bodies and malformed `Any` entries, yielding partial/empty details.
- `Error()` output intentionally truncates `googleapi.Error` formatting; useful context present only in structured details may be missed if callers log only message text.
- `Unknown` detail storage as `interface{}` can defer type safety to callers.

**Study notes**
- Prefer `ParseError`/`FromError` at API boundaries, then consume `Details()` and `GRPCStatus()` for programmatic handling.
- Use `HTTPCode()` only when transport-origin matters; otherwise use normalized gRPC code via `status.Code(err)`/`GRPCStatus()`.
- For custom detail protos not in the built-in switch, retrieve them via `ErrDetails.Unknown` + `ExtractProtoMessage`.

