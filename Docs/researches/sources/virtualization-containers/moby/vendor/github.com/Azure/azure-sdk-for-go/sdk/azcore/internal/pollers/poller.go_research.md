# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/poller.go

Source group: `group-032854-271abcdb891b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/poller.go`

**Purpose**
Defines `FinalStateVia`, a small enum-like string type that tells LRO pollers where to fetch the final result payload from.

**Important symbols / configuration**
- `type FinalStateVia string`
- `FinalStateViaAzureAsyncOp = "azure-async-operation"`
- `FinalStateViaLocation = "location"`
- `FinalStateViaOriginalURI = "original-uri"`
- `FinalStateViaOpLocation = "operation-location"`

**Dependencies**
- No imports; purely type/constant definitions.

**Integration role**
- Shared contract for poller implementations to standardize “final GET” source selection across Azure LRO patterns.

**Risks**
- Stringly-typed values: typos or mismatched literal values in other components can silently break final-state routing.
- If new Azure LRO header conventions appear, this enum must be updated consistently with poller logic.

**Study notes**
- Track where `FinalStateVia` is consumed (decision logic for final response retrieval).
- Validate mapping between each constant and actual Azure REST LRO guidance in higher-level poller implementations.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/util.go`

**Purpose**
Provides shared utilities for Azure LRO pollers: resume token encoding/validation, no-op poller for sync-complete operations, poll execution helper, result unmarshalling helper, and retry-eligible HTTP status classification.

**Important symbols / configuration**
- Resume token pipeline:
  - `getTokenTypeName[T]()` derives a stable type label (supports pointer marker; rejects nameless types).
  - `resumeTokenWrapper[T]` JSON shape: `{ "type": "...", "token": ... }`.
  - `NewResumeToken[TResult, TSource](from)` serializes typed token wrapper.
  - `ExtractToken(token)` extracts raw `"token"` field bytes.
  - `IsTokenValid[T](token)` checks wrapper `"type"` compatibility with target generic type.
- Sync completion adapter:
  - `NopPoller[T]` stores initial `*http.Response` + parsed result.
  - `NewNopPoller[T](resp)` parses payload unless `204`/empty body.
  - `Done()` always `true`, `Poll()` returns original response, `Result()` copies cached result.
- Polling and result helpers:
  - `PollHelper(ctx, endpoint, pipeline, update)` issues `GET`, runs `update(resp)`, logs state with `EventLRO`.
  - `ResultHelper[T](resp, failed, jsonPath, out)` handles success/failure, optional JSON-path-like top-level field extraction, unmarshalling, and response closing.
- Retry classification:
  - `IsNonTerminalHTTPStatusCode(resp)` returns true for `408, 429, 500, 502, 503, 504`.

**Dependencies**
- Stdlib: `context`, `encoding/json`, `errors`, `fmt`, `net/http`, `reflect`.
- Azure internal packages:
  - `azcore/internal/exported` (request creation, response error conversion, pipeline abstraction).
  - `azcore/internal/log` (LRO state logging).
  - `azcore/internal/shared` (generic type reflection helper).
  - `sdk/internal/exported` (payload/status helpers).
  - `sdk/internal/poller` (status code validity checks).

**Integration role**
- Central utility layer reused by concrete Azure poller strategies.
- Ensures consistent token format, consistent result/error handling, and shared retry semantics across multiple poller types.

**Risks**
- Token compatibility relies on runtime type-name strings; renames/type-shape shifts can invalidate persisted resume tokens.
- `jsonPath` is a single top-level map key lookup, not full JSONPath; callers may over-assume extraction behavior.
- `ResultHelper` closes response body; callers must not attempt re-read after invocation.
- `ExtractToken`/`IsTokenValid` depend on expected wrapper schema and will fail hard on malformed tokens.

**Study notes**
- Review all concrete pollers calling `ResultHelper` to confirm `failed` and `jsonPath` inputs are set correctly.
- Check token lifecycle across SDK versions to assess backward compatibility expectations.
- Confirm retry loops use `IsNonTerminalHTTPStatusCode` alongside policy/backoff configuration, not as sole retry gate.

