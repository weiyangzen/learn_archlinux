# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/internal/poller/util.go

Source group: `group-032872-fa7643fef19a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/internal/poller/util.go`

### Purpose
Utility helpers for Azure SDK long-running operation (LRO) polling logic: normalize terminal states, validate polling responses, and extract status fields from JSON response bodies.

### Important symbols / configuration
- Build constraint: `//go:build go1.18` (file only included for Go 1.18+ builds).
- LRO state constants:
  - Standard: `Succeeded`, `Canceled`, `Failed`, `InProgress`
  - Back-compat/non-conformant: `Cancelled`, `Completed`
- State predicates:
  - `IsTerminalState(s)` => terminal if `Failed(s)` or `Succeeded(s)`
  - `Failed(s)` includes `Failed`, `Canceled`, `Cancelled` (case-insensitive)
  - `Succeeded(s)` includes `Succeeded`, `Completed` (case-insensitive)
- HTTP/status helpers:
  - `StatusCodeValid(resp)` accepts `200`, `201`, `202`, `204`
  - `IsValidURL(s)` requires parseable absolute URL
- Body/JSON helpers:
  - `ErrNoBody` signals empty response payload
  - `GetJSON(resp)` reads payload and unmarshals into `map[string]any`
  - Extractors: `provisioningState(jsonBody)`, `status(jsonBody)`
  - Public readers from `*http.Response`:
    - `GetStatus`
    - `GetProvisioningState`
    - `GetResourceLocation` (returns `""` if missing, error if wrong type)

### Dependencies
- Stdlib: `encoding/json`, `errors`, `fmt`, `net/http`, `net/url`, `strings`
- Internal Azure SDK dependency:
  - `github.com/Azure/azure-sdk-for-go/sdk/internal/exported`
  - Uses `exported.HasStatusCode` and `exported.Payload`

### Integration role
Sits at the core of poller state interpretation for Azure LRO flows (e.g., Azure-AsyncOperation, provisioning-state, Operation-Location/resourceLocation patterns). Higher-level poller implementations can call these helpers to consistently:
1. validate response status codes,
2. parse body safely,
3. derive state transitions and terminal outcomes.

### Risks / edge cases
- `GetJSON` fully depends on payload being JSON object; non-object JSON or malformed body yields error.
- Empty body is treated as explicit error (`ErrNoBody`), which callers must handle per flow.
- Missing `status` / `provisioningState` returns empty string (silent absence), so caller logic must distinguish “not present” vs terminal state.
- `GetResourceLocation` is permissive for missing field but strict on type; mixed/invalid API responses can surface runtime errors.
- Case-insensitive matching helps robustness, but state set is fixed; unknown terminal-like provider values will not be recognized.

### Study notes
- This file encodes Azure LRO compatibility behavior (not just spec-conformant values).
- The two extraction paths (`status` vs `properties.provisioningState`) map to different Azure polling patterns; understanding which operation uses which is key when tracing poller behavior.
- `StatusCodeValid` and JSON-field extractors are intentionally minimal primitives likely reused by multiple poller strategy implementations.

