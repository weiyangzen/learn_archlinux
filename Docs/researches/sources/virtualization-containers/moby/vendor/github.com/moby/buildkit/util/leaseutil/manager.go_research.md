# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/leaseutil/manager.go

Source group: `group-033672-3fa93c9549a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/leaseutil/manager.go`

**Purpose**
- Utility layer around containerd `leases.Manager` for BuildKit-style lease lifecycle handling.
- Provides:
  - Conditional lease creation (`WithLease`) when a lease is not already present in context.
  - Lease reference object (`LeaseRef`) for disposal/adoption flows.
  - Namespace-bound manager wrapper (`Manager`) that auto-injects containerd namespace into every call.

**Important symbols / configuration**
- `WithLease(ctx, ls, opts...)`:
  - Reuses existing lease from context if present.
  - Otherwise creates lease via `NewLease`, returns cleanup func that deletes the lease.
- `NewLease(...)`:
  - Defaults: `leases.WithRandomID()` + `leases.WithExpiration(time.Hour)`.
  - Writes lease ID into context via `leases.WithLease`.
- `LeaseRef`:
  - Fields: `lm`, underlying lease `l`, cached `resources`, `once`, `err`.
  - `Discard()`: deletes lease using `context.Background()`.
  - `Adopt(ctx)`:
    - One-time snapshot of resources from original lease (`sync.Once`).
    - Requires destination lease ID in `ctx` (`leases.FromContext`), else errors.
    - Re-attaches resources to current lease via `AddResource`.
    - If no resources: synchronous discard; else discard in goroutine.
- `MakeTemporary(l *leases.Lease)`:
  - Adds label `buildkit/lease.temporary=<RFC3339Nano UTC timestamp>`.
- `WithNamespace` + `Manager` wrapper:
  - Stores fixed namespace and applies `namespaces.WithNamespace` in all lease/resource operations.

**Dependencies**
- containerd leases API: `github.com/containerd/containerd/v2/core/leases`
- containerd namespace propagation: `github.com/containerd/containerd/v2/pkg/namespaces`
- error wrapping/message helper: `github.com/pkg/errors`
- stdlib: `context`, `sync`, `time`

**Integration role**
- Sits between BuildKit internals and containerd lease service.
- Ensures temporary build artifacts are tracked by leases, can be transferred (`Adopt`) to a target lease, and cleaned up.
- Namespace wrapper allows callers to avoid repeatedly setting namespace context.

**Risks / edge cases**
- `Adopt` caches resources once; later resource mutations on source lease are ignored.
- Async `go l.Discard()` can hide deletion failure (error dropped).
- `Discard()` uses `context.Background()`, bypassing caller cancellation/deadline and namespace unless manager already wraps namespace.
- `WithLease` cleanup closure deletes using provided context; failure handling is caller responsibility.
- `MakeTemporary` mutates lease labels map in place.

**Study notes**
- Read alongside caller paths to see when `Adopt` is invoked and whether async discard races matter.
- Verify how containerd interprets `buildkit/lease.temporary` label in GC/cleanup flows.
- Confirm whether all call sites use namespaced `Manager`; missing namespace would affect cross-tenant isolation.

