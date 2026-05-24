# Research: sources/virtualization-containers/containerd/plugins/streaming/manager.go

Source group: `group-028622-9f140ba077ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/plugins/streaming/manager.go`

### Purpose
Implements the `streaming` plugin `"manager"` for containerd, providing in-memory lifecycle management of named streams scoped by namespace and optionally tied to leases. It also integrates stream objects into containerd metadata GC as a collectible resource (`metadata.ResourceStream`).

### Important Symbols / Configuration
- `init()`:
  - Registers plugin with `registry.Register`.
  - Type: `plugins.StreamingPlugin`, ID: `"manager"`.
  - Requires `plugins.MetadataPlugin`.
  - Creates `streamManager` and registers it via `metadata.DB.RegisterCollectibleResource(...)`.
- `streamManager`:
  - `streams map[namespace]map[name]*managedStream`: primary index.
  - `byLease map[namespace]map[lease]map[name]struct{}`: lease reverse-index.
  - `rwlock sync.RWMutex`: global concurrency guard.
- `Register(ctx, name, stream)`:
  - Extracts namespace (`namespaces.Namespace`) and lease (`leases.FromContext`) from context.
  - Rejects duplicate `name` in same namespace (`errdefs.ErrAlreadyExists`).
  - Adds lease index when lease exists.
- `Get(ctx, name)`:
  - Namespace-scoped lookup; returns `errdefs.ErrNotFound` when absent.
- `StartCollection(ctx)` / `ReferenceLabel()`:
  - GC entry points for metadata collectible resource.
- `managedStream.Close()`:
  - Removes stream from both indexes under lock, then closes underlying `streaming.Stream`.
- `collectionContext`:
  - `All`, `Active`, `Leased`: enumerate GC nodes.
  - `Remove`: marks nodes for deletion.
  - `Cancel`: unlock-only rollback path.
  - `Finish`: removes marked streams, unlocks, then closes streams and returns `errors.Join(errs...)`.

### Dependencies
- Containerd internals:
  - `core/streaming` (stream interface),
  - `core/metadata` (collectible resource / collection context),
  - `core/leases`, `pkg/namespaces` (context scoping),
  - `pkg/gc` (GC nodes),
  - `plugins`, `plugin`, `plugin/registry` (plugin system),
  - `errdefs` (typed errors).
- Go stdlib:
  - `sync` for locking,
  - `errors` for `errors.Join`.

### Integration Role
Acts as the bridge between runtime stream objects and containerd’s plugin + GC framework:
- Exposes stream registration/lookup to other components via streaming plugin.
- Supplies GC visibility for stream resources by namespace and lease.
- Ensures stream closure on explicit `Close()` or GC-driven removal (`Finish()`).

### Risks / Edge Cases
- Global lock (`rwlock`) serializes all namespaces; potential contention under high stream churn.
- `Register`/`Get` ignore missing namespace/lease errors (`ns, _`, `ls, _`), so empty namespace/lease can propagate if caller context is malformed.
- `Active` explicitly excludes leased streams (lease decides liveness); correctness depends on lease handling elsewhere.
- `StartCollection` holds write lock until `Cancel`/`Finish`; long GC phases could block register/get/close operations.
- Stream closure happens after unlock in `Finish`, which avoids lock-held I/O but allows post-removal close failures to surface only as aggregated errors.

### Study Notes
- Track lock lifecycle carefully: `StartCollection` lock is intentionally released only by `Cancel`/`Finish`.
- `managedStream` wraps underlying stream to keep index cleanup centralized.
- The dual-index design (`streams` + `byLease`) is key to GC queries (`Active` vs `Leased`) and should stay consistent on every mutation path (`Register`, `Close`, `Finish`).

