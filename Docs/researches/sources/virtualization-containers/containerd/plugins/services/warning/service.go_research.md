# Research: sources/virtualization-containers/containerd/plugins/services/warning/service.go

Source group: `group-028604-63f0b997f17f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/services/warning/service.go`

### Purpose
Implements a small in-process warning service plugin that records deprecation warning occurrences and exposes them as structured entries (`ID`, timestamp, message).

### Important Symbols / Configuration
- `type Service interface`:
  - `Emit(context.Context, deprecation.Warning)`: record a warning occurrence.
  - `Warnings() []Warning`: return currently tracked warnings.
- `init()` + `registry.Register(...)`:
  - Registers plugin as:
    - `Type: plugins.WarningPlugin`
    - `ID: plugins.DeprecationsPlugin`
  - `InitFn` constructs `service` with `warnings` map initialized.
- `type Warning`:
  - Output DTO containing warning ID, `LastOccurrence`, and resolved human message.
- `type service`:
  - State: `warnings map[deprecation.Warning]time.Time`
  - Concurrency: `sync.RWMutex` (`m`) guarding map access.
- `Emit(...)` behavior:
  - Validates warning via `deprecation.Valid`.
  - Logs invalid IDs (`log.G(ctx)...Warn(...)`) and skips storage.
  - Stores/updates `time.Now()` for warning key.
- `Warnings()` behavior:
  - Iterates map under read lock.
  - Resolves message via `deprecation.Message`.
  - Skips entries whose message lookup fails.

### Dependencies
- Internal containerd/plugin stack:
  - `github.com/containerd/containerd/v2/plugins`
  - `github.com/containerd/plugin`, `github.com/containerd/plugin/registry`
  - `github.com/containerd/containerd/v2/pkg/deprecation`
- Logging:
  - `github.com/containerd/log`
- Stdlib:
  - `context`, `sync`, `time`

### Integration Role
Acts as the canonical runtime collector for deprecation warnings inside containerd’s plugin framework. Other components can emit deprecation IDs through this service; consumers can query accumulated warning state for reporting/inspection.

### Risks / Caveats
- In-memory only: no persistence across process restart.
- Unbounded growth potential if warning ID space ever expands unexpectedly (currently constrained by `deprecation.Valid`).
- Timestamp uses local `time.Now()` at emit time; no monotonic/clock-source abstraction.
- `Warnings()` returns map iteration order (non-deterministic ordering).

### Study Notes
- This service intentionally stores only the **last** occurrence per warning ID (overwrite semantics).
- Message resolution is deferred to read time (`deprecation.Message`), avoiding message duplication in storage.
- Good example of minimal plugin registration + thread-safe shared state in containerd.

