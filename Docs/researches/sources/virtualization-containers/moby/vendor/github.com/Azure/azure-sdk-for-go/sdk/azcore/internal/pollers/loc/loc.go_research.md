# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/loc/loc.go

Source group: `group-032858-9b662b7bab3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/loc/loc.go`

**Purpose**
- Implements Azure SDK long-running operation (LRO) polling for the **Location-header pattern**.
- Provides creation, resume-token compatibility checks, polling progress updates, terminal-state detection, and result extraction.

**Important symbols / configuration**
- `const kind = "loc"`: resume-token type discriminator.
- `Applicable(resp)`: true when initial response includes `Location` header.
- `CanResume(token)`: validates token map contains `type == "loc"`.
- `type Poller[T any]`:
  - Runtime fields: `pl` (pipeline), `resp` (latest HTTP response).
  - Serialized fields: `Type`, `PollURL`, `CurState`.
- `New(pl, resp)`:
  - `resp == nil` => resume-mode empty poller shell.
  - Validates `Location` header and URL format (`poller.IsValidURL`).
  - Initializes state from provisioning state if present, else defaults to `InProgress`.
- `Done()`: terminal-state check via `poller.IsTerminalState`.
- `Poll(ctx)`:
  - Calls `pollers.PollHelper` against `PollURL`.
  - Accepts `Location` header URL updates mid-flight.
  - State derivation priority:
    1. provisioning state (if present),
    2. HTTP 202 => in progress,
    3. HTTP 2xx (non-202) => succeeded,
    4. non-terminal retryable statuses (`pollers.IsNonTerminalHTTPStatusCode`) => keep prior state,
    5. otherwise => failed.
- `Result(ctx, out)`: delegates to `pollers.ResultHelper`, using `Failed(CurState)` guard.

**Dependencies**
- Internal Azure SDK packages: `exported`, `log`, `pollers`, `shared`, `poller`.
- Standard libs: `context`, `errors`, `fmt`, `net/http`.
- Header/constants coupling:
  - Reads `shared.HeaderLocation`.
  - Uses `poller` state constants (`InProgress`, `Succeeded`, `Failed`).

**Integration role**
- One concrete LRO strategy under `azcore/internal/pollers`.
- Selected when service returns Location-based async workflow.
- Supports serialization/resume semantics via `Type/PollURL/CurState` and `CanResume`.

**Risks / edge cases**
- If service returns malformed or unsafe `Location`, constructor fails early.
- State logic depends on either provisioning-state payload or status code; unusual service behavior may cause prolonged `InProgress` or premature `Failed`.
- On throttling/timeouts (non-terminal statuses), state is intentionally preserved; callers must continue polling with retry/backoff strategy from higher layers.
- `Result` uses last stored `resp`; if `Poll` never succeeds in storing a meaningful final response, result handling depends on helper behavior.

**Study notes**
- This file encodes Azure’s documented Location-LRO semantics, including dynamic poll URL changes.
- Compare with sibling poller implementations (`operation-location`, `azure-asyncoperation`) to understand strategy selection and differing terminal-state rules.
- Resume-token compatibility is intentionally minimal (`type` only), so persisted `PollURL`/`state` integrity matters externally.

