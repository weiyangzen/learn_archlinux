# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/op/op.go

Source group: `group-032859-1c83149942f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/op/op.go`

### Purpose
Implements an Azure long-running operation (LRO) poller for the **`Operation-Location`** pattern. It handles:
- poller applicability detection,
- poller state hydration/resume,
- repeated status polling,
- final resource/result retrieval logic.

### Important symbols and configuration
- `Applicable(resp)`: true when `Operation-Location` header exists.
- `CanResume(token)`: resume compatibility check via serialized key `oplocURL`.
- `type Poller[T any]`: generic poller state container.
  - Core persisted fields: `OpLocURL`, `LocURL`, `OrigURL`, `Method`, `FinalState`, `ResultPath`, `CurState`.
  - Runtime fields: `pl` (pipeline), `resp` (latest HTTP response).
- `New(...)`:
  - Validates `Operation-Location` (required) and optional `Location`.
  - Initializes status to `InProgress`, optionally overrides from response body status.
- `Done()`: terminal-state check using shared poller status logic.
- `Poll(ctx)`:
  - Calls `pollers.PollHelper` on `OpLocURL`.
  - Verifies HTTP status code validity, extracts status, updates `CurState` and `resp`.
- `Result(ctx, out)`:
  - Chooses final GET target based on `FinalState`, resource-location hints, original method (`PUT/PATCH/POST`), and `Location`.
  - Clears `ResultPath` if making final GET.
  - Finishes via `pollers.ResultHelper(...)`, including failed-state handling.

### Dependencies
- Internal Azure SDK packages:
  - `internal/exported` (pipeline, request creation, response errors),
  - `internal/pollers` (helpers, final-state strategy, result decoding),
  - `internal/shared` (header constants),
  - `internal/log` (LRO logging),
  - `internal/poller` (status parsing, URL validation, terminal/failed-state logic).
- Standard libs: `context`, `errors`, `fmt`, `net/http`.

### Integration role
This is one concrete LRO strategy module under azcore pollers. Higher-level client operations use it when a service returns `Operation-Location`; it normalizes polling/status semantics and final result retrieval for generated/service client code.

### Risks / edge cases
- Missing/invalid `Operation-Location` hard-fails construction.
- Poll responses without parsable status cause polling failure.
- Final-result URL selection is heuristic and method-dependent; unusual service behavior may produce empty/no final GET.
- `ResultPath` is intentionally disabled after final GET, which can alter decoding expectations if callers assume a fixed path.
- Resume requires token shape containing `oplocURL`; malformed persisted state breaks rehydration.

### Study notes
- Compare with other azcore poller implementations (`Location`, `Azure-AsyncOperation`, body-based) to understand strategy differences.
- Trace `pollers.PollHelper` and `ResultHelper` to see retry policy, terminal handling, and JSON extraction mechanics.
- Pay attention to how `FinalStateViaLocation` interacts with service-specific LRO contracts.

