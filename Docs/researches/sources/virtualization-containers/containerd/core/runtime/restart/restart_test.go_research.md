# Research: sources/virtualization-containers/containerd/core/runtime/restart/restart_test.go

Source group: `group-028406-369c35634966`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/core/runtime/restart/restart.go`

**Purpose**
- Defines container restart metadata model and policy evaluation logic for containerd restart monitor.
- Encodes restart behavior in container labels and provides mutator helpers (`With*` opts) to set/clear those labels.

**Important symbols / configuration**
- Label keys:
  - `StatusLabel` (`containerd.io/restart.status`)
  - `LogURILabel` (`containerd.io/restart.loguri`)
  - `PolicyLabel` (`containerd.io/restart.policy`)
  - `CountLabel` (`containerd.io/restart.count`)
  - `ExplicitlyStoppedLabel` (`containerd.io/restart.explicitly-stopped`)
- `Policy` struct:
  - `name` (policy kind)
  - `maximumRetryCount` (used by `on-failure[:N]`)
- `NewPolicy(string)`:
  - Accepts `""` (normalized to `always`), `no`, `always`, `on-failure[:N]`, `unless-stopped`.
  - Rejects unsupported names and invalid retry counts.
- `Reconcile(status, labels) bool`:
  - `always`/empty policy => restart.
  - `on-failure` => restart only on non-zero exit and below retry cap (or unlimited when cap is `0`).
  - `unless-stopped` => restart unless `ExplicitlyStoppedLabel=true`.
- Option helpers:
  - `WithLogURI`, `WithLogURIString`, `WithStatus`, `WithPolicy`, `WithNoRestarts`.
  - `ensureLabels` lazily initializes label map.

**Dependencies**
- `github.com/containerd/containerd/v2/client` for `Status`, `ProcessStatus`, `Client`.
- `github.com/containerd/containerd/v2/core/containers` for container metadata mutation.
- `github.com/containerd/log` for reconciliation parse-error logging.
- stdlib: `context`, `fmt`, `net/url`, `strconv`, `strings`.

**Integration role**
- Serves as the contract between higher-level container lifecycle code and restart monitor via labels.
- `Reconcile` is the policy gate used during monitor loops to decide whether to recreate/restart tasks.
- `WithNoRestarts` supports explicit opt-out cleanup.

**Risks / edge cases**
- Any malformed `PolicyLabel` or malformed non-empty `CountLabel` causes `Reconcile` to return `false` (silent no-restart except logs), which can mask expected restarts.
- `on-failure` uses label-based counter consistency; stale/missed `CountLabel` updates can alter restart behavior.
- `WithNoRestarts` does not clear `CountLabel`/`ExplicitlyStoppedLabel`; leftover labels may persist (currently harmless here but can confuse external tooling).
- Empty policy defaults to `always`, which is permissive and may surprise callers expecting explicit opt-in.

**Study notes**
- This package is policy/metadata-only; actual task restart execution is elsewhere.
- Behavioral semantics are label-driven, so reliability depends on external components correctly maintaining those labels over task transitions.

---

### FILE: `sources/virtualization-containers/containerd/core/runtime/restart/restart_test.go`

**Purpose**
- Unit-tests parsing/serialization and decision logic for restart policies.

**Important symbols / coverage**
- `TestNewRestartPolicy`:
  - Validates accepted/rejected policy strings, including default empty string behavior and `on-failure:N`.
- `TestRestartPolicyToString`:
  - Confirms normalized string output, especially retry suffix handling.
- `TestRestartPolicyReconcile`:
  - Covers `always`, `on-failure` with/without/invalid count, retry-cap exhaustion, and `unless-stopped` with explicit stop label.

**Dependencies**
- `testing`
- `github.com/containerd/containerd/v2/client` status enums/struct
- `github.com/stretchr/testify/assert` for assertions

**Integration role**
- Locks down behavioral contract expected by restart monitor consumers and label writers.
- Guards against regressions in policy parsing and reconcile decisions.

**Risks / gaps in test coverage**
- No explicit test for `PolicyLabel: "no"` in `Reconcile` (supported by parser, implicitly falls through to `false`).
- No tests for malformed `PolicyLabel` in `Reconcile` logging path (only outcome behavior indirectly covered by parser tests).
- No tests for helper mutators (`WithLogURI*`, `WithStatus`, `WithPolicy`, `WithNoRestarts`, `ensureLabels`).

**Study notes**
- Tests imply `status.Status` is mostly irrelevant to reconcile decision except via `ExitStatus` and labels.
- Label quality (especially `CountLabel` and `ExplicitlyStoppedLabel`) is central to correctness; invalid text intentionally disables restart for safety.

