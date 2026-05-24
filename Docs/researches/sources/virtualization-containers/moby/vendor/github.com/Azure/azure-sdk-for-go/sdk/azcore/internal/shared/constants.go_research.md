# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/shared/constants.go

Source group: `group-032860-cd0288772611`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/shared/constants.go`

- **Purpose**: Centralizes string/constants used across `azcore` internals (MIME types, HTTP header names, auth prefix, tracing attribute, module identity/version).
- **Important symbols/configuration**:
  - Content types: `ContentTypeAppJSON`, `ContentTypeAppXML`, `ContentTypeTextPlain`.
  - Header keys: auth (`Authorization`, `x-ms-authorization-auxiliary`), polling (`Azure-AsyncOperation`, `Operation-Location`, `Location`), retry (`Retry-After`, `Retry-After-Ms`, `x-ms-retry-after-ms`), request IDs and error metadata.
  - Auth format helper: `BearerTokenPrefix = "Bearer "`.
  - Tracing attribute key: `TracingNamespaceAttrName = "az.namespace"`.
  - Telemetry identity: `Module = "azcore"`, `Version = "v1.21.0"`.
- **Dependencies**: None (pure constant declarations).
- **Integration role**: Provides canonical literals to avoid duplication/typos in request building, polling/retry handling, telemetry, and auth header formatting throughout vendored Azure SDK code.
- **Risks**:
  - Wrong/changed literal values can silently break protocol behavior (retry parsing, LRO polling, auth interoperability).
  - `Version` drift could desync telemetry/reporting if not updated with releases.
- **Study notes**:
  - This file is a low-level “single source of truth” for protocol-facing strings.
  - Pair with retry/pipeline code to see which headers are authoritative in behavior decisions.

### `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/shared/shared.go`

- **Purpose**: Houses reusable internal helpers for context isolation, retry delay parsing, transport adapter glue, generic type reflection, and module version validation.
- **Important symbols/configuration**:
  - Context key marker types: `CtxWithHTTPHeaderKey`, `CtxWithRetryOptionsKey`, `CtxWithCaptureResponse`, `CtxWithTracingTracer`, `CtxAPINameKey`.
  - `Delay(ctx, d)`: cancellable wait helper using `time.After` and `ctx.Done()`.
  - `RetryAfter(resp)`: parses retry headers in priority order:
    1. `Retry-After-Ms` (ms)
    2. `x-ms-retry-after-ms` (ms)
    3. `Retry-After` (seconds or RFC1123 HTTP-date)
  - `TypeOfT[T]`: generic type extraction trick via `reflect.TypeOf((*T)(nil)).Elem()`.
  - `TransportFunc` + `Do`: function-to-interface adapter for HTTP transport.
  - `ValidateModVer(moduleVersion)`: enforces regex `^v\d+\.\d+\.\d+(?:-[a-zA-Z0-9_.-]+)?$`.
  - `ContextWithDeniedValues.Value`: deny-lists selected keys to prevent cross-request context leakage.
- **Dependencies**: `context`, `fmt`, `net/http`, `reflect`, `regexp`, `strconv`, `time`; header constants from same package.
- **Integration role**:
  - Supports pipeline/policy internals where nested/disjoint requests are created.
  - Standardizes retry backoff interpretation from service responses.
  - Helps transport mocking/composition and module metadata validation.
- **Risks**:
  - **Context key maintenance risk**: adding new sensitive keys without updating deny-list can leak state across internal requests.
  - **Retry parsing edge cases**: only positive integer parse is accepted for numeric values; malformed date/numeric falls back to `0`, potentially causing immediate retries.
  - **`Delay` timer allocation**: `time.After` allocates a timer each call; usually fine, but hot paths may prefer reusable timers.
  - **Semver regex strictness**: does not cover full SemVer 2 metadata forms (e.g., `+build`), so valid variants may be rejected by design.
- **Study notes**:
  - The deny-list wrapper is a key safety boundary in request fan-out scenarios.
  - `RetryAfter` behavior is deterministic and header-order-sensitive; useful when debugging unexpected retry timing.

