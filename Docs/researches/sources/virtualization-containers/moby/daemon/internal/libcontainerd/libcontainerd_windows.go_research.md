# Research: sources/virtualization-containers/moby/daemon/internal/libcontainerd/libcontainerd_windows.go

Source group: `group-032463-86cf587b4fb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/internal/libcontainerd/libcontainerd_linux.go`

**Purpose**
- Linux-specific `NewClient` constructor for the `libcontainerd` package.
- Always builds a client via the `remote` implementation.

**Important symbols / configuration**
- `NewClient(ctx, cli, stateDir, ns, b) (libcontainerdtypes.Client, error)`
- Parameters include `stateDir` and `ns` (namespace) and backend `b`, then delegated unchanged.

**Dependencies**
- `github.com/containerd/containerd/v2/client` (`*containerd.Client`)
- `github.com/moby/moby/v2/daemon/internal/libcontainerd/remote`
- `github.com/moby/moby/v2/daemon/internal/libcontainerd/types`

**Integration role**
- Thin OS-specific adapter layer: on Linux, daemon code paths are forced onto containerd remote mode.

**Risks / edge cases**
- No nil-check for `cli`; behavior depends on `remote.NewClient` handling.
- Any Linux fallback/non-remote mode is intentionally absent here.

**Study notes**
- Compare with Windows file to understand cross-platform client selection policy.
- Useful as a seam for platform behavior, but not business logic-heavy by itself.

---

### FILE: `sources/virtualization-containers/moby/daemon/internal/libcontainerd/libcontainerd_windows.go`

**Purpose**
- Windows-specific `NewClient` constructor with dual mode:
  - `local` mode when no containerd client is provided.
  - `remote` mode when `cli != nil`.

**Important symbols / configuration**
- `NewClient(ctx, cli, stateDir, ns, b) (libcontainerdtypes.Client, error)`
- Branch:
  - `if cli == nil { return local.NewClient(ctx, b) }`
  - else `remote.NewClient(...)`

**Dependencies**
- Same base as Linux plus:
  - `github.com/moby/moby/v2/daemon/internal/libcontainerd/local`

**Integration role**
- Platform routing point enabling Windows daemon compatibility with and without an external containerd client.

**Risks / edge cases**
- Behavior divergence from Linux can create platform-specific bugs/tests.
- `stateDir`/`ns` are ignored in local branch (by this function), so caller expectations must match mode.

**Study notes**
- Key file for understanding why Windows supports fallback client behavior.
- Worth tracing `local.NewClient` vs `remote.NewClient` capability differences.

---

### FILE: `sources/virtualization-containers/moby/daemon/internal/libcontainerd/replace.go`

**Purpose**
- Implements conflict-tolerant container creation: create container, and if ID conflict occurs, clean stale task/container, then retry creation.

**Important symbols / configuration**
- `ReplaceContainer(ctx, client, id, spec, shim, runtimeOptions, opts...)`
- Closure `newContainer()` centralizes retry call to `client.NewContainer(...)`.
- Uses `cerrdefs` classifiers:
  - `IsConflict` to trigger cleanup flow
  - `IsNotFound` as non-fatal during race-prone cleanup
- Cleanup sequence:
  1. `client.LoadContainer`
  2. `ctr.Task`
  3. `tsk.ForceDelete`
  4. `ctr.Delete`
  5. retry `newContainer()`
- Logging: debug message when initial conflict is detected.

**Dependencies**
- Containerd client option type (`containerd.NewContainerOpts`)
- Error classification via `github.com/containerd/errdefs`
- OCI spec input (`*specs.Spec`)
- Wrapped errors via `github.com/pkg/errors`
- Internal abstraction `types.Client` / `types.Container`

**Integration role**
- Defensive orchestration utility around lower-level client calls.
- Encodes daemon behavior for stale containerd state reconciliation during container creation.

**Risks / edge cases**
- TOCTOU/race windows remain possible (objects disappearing/reappearing between load/delete/retry), though `NotFound` handling mitigates common races.
- Uses `goto deleteContainer`; readable but easy to regress if flow changes.
- Final `newContainer()` retry has no loop/backoff; repeated conflicts bubble out immediately.
- Correctness depends on `types.Client` method semantics (`Task`, `ForceDelete`, `Delete`).

**Study notes**
- This function captures expected stale-state recovery policy; valuable reference for similar idempotent-create flows.
- Error wrapping strings are specific and useful for troubleshooting path-of-failure during cleanup.

