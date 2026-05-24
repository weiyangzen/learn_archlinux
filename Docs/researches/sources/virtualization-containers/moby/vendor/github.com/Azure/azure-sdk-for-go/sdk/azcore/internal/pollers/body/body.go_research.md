# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/body/body.go

Source group: `group-032856-0dbfc7d801cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/body/body.go`

### Purpose
Implements Azure SDK long-running-operation (LRO) polling for the **“Body” pattern**: no authoritative polling headers, status inferred from HTTP code plus `provisioningState` in response body. It supports initial creation, resume-token rehydration, polling progression, terminal detection, and result extraction.

### Important symbols / configuration
- `const kind = "body"`: poller type tag used in resume tokens.
- `Applicable(resp)`: chooses this poller for `PUT`/`PATCH` requests (explicitly avoids strict header-absence checks due to service quirks).
- `CanResume(token)`: validates token `"type" == "body"`.
- `type Poller[T any]`:
  - `pl exported.Pipeline`: HTTP pipeline for follow-up polls.
  - `resp *http.Response`: latest response snapshot.
  - serialized fields: `Type`, `PollURL`, `CurState`.
- `New(pl, resp)`:
  - `resp == nil` path for rehydration.
  - initializes `PollURL` from original request URL.
  - computes initial `CurState` from status code + provisioning state:
    - default `InProgress`
    - `201` + provisioning state => that state
    - `200` + no provisioning state => `Succeeded`
    - `204` => `Succeeded`
- `Done()`: terminal-state check via `poller.IsTerminalState`.
- `Poll(ctx)`:
  - uses `pollers.PollHelper` to GET/refresh `PollURL`.
  - rejects invalid status codes via `exported.NewResponseError`.
  - `204` => success terminal.
  - non-204 with missing body (`ErrNoBody`) => error.
  - body without provisioning state => terminal success.
- `Result(ctx, out)`: materializes final result with `pollers.ResultHelper`, treating failed states as errors.

### Dependencies
- Internal Azure SDK packages:
  - `internal/pollers` (shared helper orchestration)
  - `internal/poller` (state constants, state parsing, terminal/failed checks)
  - `internal/exported` (pipeline + response error type)
  - `internal/log` (LRO instrumentation)
- Standard library: `context`, `errors`, `net/http`.

### Integration role
This file is one strategy in the azcore LRO framework. Dispatcher logic likely selects it when `Applicable()` is true; serialized fields (`Type`, `PollURL`, `CurState`) allow resumable polling across process boundaries. It normalizes inconsistent service behavior into a consistent SDK LRO contract.

### Risks / edge cases
- `Applicable()` is broad (`PUT`/`PATCH` only); wrong selection risk is mitigated elsewhere by poller precedence/selection logic.
- Treating `200` or body-without-`provisioningState` as success can mask services that omit state incorrectly.
- Missing body is fatal for non-`204`; brittle if services return empty payloads intermittently.
- `PollURL` fixed to original request URL; if service expects alternate poll endpoint without headers/body hints, this strategy may misfit.

### Study notes
- Compare with other azcore poller types (e.g., `azure-asyncoperation`, `location`, `op`) to understand selection/fallback order.
- Track how `poller.GetProvisioningState` parses payload shape/casing and how it maps unknown states.
- Verify resume-token schema compatibility (`Type`, `PollURL`, `CurState`) with higher-level SDK resume APIs.

