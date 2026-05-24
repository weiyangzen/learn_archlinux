# Research: sources/virtualization-containers/containerd/plugins/leases/local.go

Source group: `group-028572-519c8af0a88e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/leases/local.go`

### Purpose
Implements and registers the containerd **Lease plugin** (`ID: "manager"`) backed by metadata storage, with optional **synchronous GC trigger** on lease deletion.

### Important symbols / configuration
- `init()`:
  - Registers plugin via `registry.Register`.
  - `Type: plugins.LeasePlugin`, `ID: "manager"`.
  - `Requires`: `plugins.MetadataPlugin`, `plugins.GCPlugin`.
  - `InitFn` wires:
    - `metadata.NewLeaseManager(m.(*metadata.DB))` as core lease manager.
    - GC dependency cast to `gcScheduler`.
- `type gcScheduler interface`:
  - Minimal contract: `ScheduleAndWait(context.Context) (gc.Stats, error)`.
- `type local struct`:
  - Embeds `leases.Manager` (delegation pattern).
  - Holds `gc gcScheduler`.
- `func (l *local) Delete(...) error`:
  - Applies `leases.DeleteOpt` chain into `leases.DeleteOptions`.
  - Calls underlying `l.Manager.Delete`.
  - If `do.Synchronous`, runs `l.gc.ScheduleAndWait(ctx)` before returning.

### Dependencies
- Internal containerd packages:
  - `core/leases`, `core/metadata`, `pkg/gc`, `plugins`.
- Plugin framework:
  - `github.com/containerd/plugin`, `github.com/containerd/plugin/registry`.
- Strong runtime assumptions:
  - Metadata plugin instance is `*metadata.DB`.
  - GC plugin instance satisfies local `gcScheduler`.

### Integration role
Acts as an adapter layer between:
1. persistent lease state (`metadata.NewLeaseManager`), and  
2. lifecycle cleanup coordination (`GCPlugin`) for synchronous delete semantics.

This makes lease deletion behavior policy-aware (`Synchronous` option) without changing core metadata lease manager logic.

### Risks / edge cases
- Type assertions in `InitFn` (`m.(*metadata.DB)`, `g.(gcScheduler)`) can panic if plugin contracts drift.
- Synchronous delete path blocks on GC completion; latency/error from GC propagates to caller.
- Option processing short-circuits on first error from any `DeleteOpt`.
- If `Manager.Delete` succeeds but synchronous GC fails, delete returns error after state change (important for caller retry semantics).

### Study notes
- This file is intentionally thin: registration + behavior extension around delete.
- Key design pattern: embed interface (`leases.Manager`) and override only one method (`Delete`) to add side effects.
- To understand full behavior, trace:
  - `metadata.NewLeaseManager(...).Delete`
  - `leases.DeleteOptions` / `DeleteOpt` definitions
  - GC plugin implementation of `ScheduleAndWait`.

