# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/async/async.go

Source group: `group-032855-1e9e180f2124`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/async/async.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/async/async.go)

- **Purpose**
  - Implements Azure SDK long-running operation (LRO) polling for the `Azure-AsyncOperation` header pattern.
  - Handles poll lifecycle: applicability detection, creation/rehydration, status polling, terminal result retrieval.

- **Important symbols / configuration**
  - `Applicable(resp)`: selects this poller when `Azure-AsyncOperation` header exists.
  - `CanResume(token)`: resume-token compatibility check via `token["asyncURL"]`.
  - `type Poller[T]`: stateful generic poller carrying pipeline, last response, URLs, original method, final-state strategy, and current state.
  - `New(...)`: validates async polling URL, initializes state from provisioning status when available, defaults to `InProgress`.
  - `Done()`: terminal-state check via shared poller state helpers.
  - `Poll(ctx)`: polls `AsyncURL`, validates response/status payload, updates `CurState` and cached `resp`.
  - `Result(ctx, out)`: enforces failure handling and final GET behavior by original HTTP method and `FinalState` mode.
  - JSON-tagged fields (`asyncURL`, `locURL`, `origURL`, `method`, `finalState`, `state`) are the resumable state contract.

- **Dependencies**
  - `internal/exported`: request creation, pipeline execution, standardized response errors.
  - `internal/pollers`: common poll loop/result helpers and `FinalStateVia` enum.
  - `internal/shared`: Azure header constants.
  - `sdk/internal/poller`: status parsing, terminal/failure classification, URL validation.
  - `internal/log`: LRO tracing events.

- **Integration role**
  - One concrete poller strategy within azcore’s LRO framework; selected when ARM-style async headers are present.
  - Used by vendored Azure SDK code in this repository (`moby/vendor`), so behavior is upstream-coupled and should generally not be locally diverged.

- **Risks / edge cases**
  - `Result()` dereferences `p.resp` (`p.resp.StatusCode`); misuse before a valid response exists can panic if caller violates lifecycle expectations.
  - Only `AsyncURL` is URL-validated in `New`; `LocURL` is consumed later without explicit validation here.
  - Missing `"status"` in poll responses is treated as hard error.
  - Final-state resolution for `POST` is heuristic (`FinalState` first, then fallback to `Location`), matching real-world API inconsistency but can yield surprising fetch target selection.

- **Study notes**
  - This file encodes Azure async LRO semantics from the ARM async reference; compare with sibling poller implementations (`location`, `body`, etc.) to understand strategy dispatch and resume-token schema consistency.
  - Good place to trace end-to-end LRO behavior: `Applicable` -> `New` -> repeated `Poll` -> `Done` -> `Result`.

