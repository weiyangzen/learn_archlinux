# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/containerd/containerd_test_windows.go

Source group: `group-033713-8bd5604e5f3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/containerd/containerd.go`

**Purpose**
- Builds a `base.WorkerOpt` for a BuildKit worker backed by containerd.
- Connects to containerd, validates setup, discovers runtime/platform capabilities, and wires executor/snapshot/content/GC/lease components.

**Important symbols / configuration**
- `WorkerOptions`: primary input contract (`Root`, `Address`, `SnapshotterName`, `Namespace`, security/network/runtime knobs, `CDIManager`, `ParallelismSem`).
- `NewWorkerOpt(...)`: entrypoint; adds `ctd.WithDefaultNamespace` and initializes containerd client.
- `newContainerd(...)`: core assembly logic.
- Snapshotter guard: rejects names containing `/` to avoid invalid/path-like snapshotter identifiers.
- Worker labels (`xlabels`): executor type, snapshotter, hostname, network mode, SELinux/AppArmor, containerd namespace + server UUID, plus caller labels via `maps.Copy`.
- GC hook: `GarbageCollect` creates/deletes a lease synchronously (namespace-scoped via `leaseutil.WithNamespace`).
- Platform discovery: reads runtime plugins (`runtime.v1`/`runtime.v2`) from introspection API and normalizes `ocispecs.Platform`.

**Dependencies**
- Containerd client/services: introspection, diff, leases, snapshots, content, images.
- BuildKit subsystems: metadata store, containerd executor, snapshotter wrapper, network providers, worker base/labels, Windows layer helpers.
- OCI/platform libs: `opencontainers/image-spec`, `containerd/platforms`.
- Concurrency: optional `semaphore.Weighted` for parallelism limiting.

**Integration role**
- This is the containerd worker adapter layer between BuildKit’s generic `base.WorkerOpt` and concrete containerd runtime primitives.
- Produces the fully wired worker object consumed by higher-level BuildKit worker lifecycle/solver code.

**Risks / edge cases**
- If containerd introspection returns no runtime plugins, worker creation fails hard.
- GC function suppresses lease-creation errors (`return nil, nil`), which can hide cleanup failures.
- Uses `context.TODO()` for server/plugin introspection (no caller timeout/cancel propagation).
- Label merge can overwrite defaults if caller passes conflicting keys.
- Hostname fallback to `"unknown"` can reduce diagnostics fidelity.

**Study notes**
- Track how `WorkerOptions.NetworkOpt` maps to `netproviders.Providers(...)` and affects runtime networking behavior.
- Confirm expectations around `metadata_v2.db` schema/lifecycle in BuildKit metadata package.
- Review lease-based GC intent in surrounding code to understand why stats are always `nil`.
- Compare Windows-specific applier/differ wrapping (`winlayers.*WithWindows`) with non-Windows behavior in other workers.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/containerd/containerd_test_unix.go`

**Purpose**
- Provides Unix-only test precondition helper to skip tests requiring root.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `checkRequirement(t *testing.T)`: skips if `os.Getuid() != 0`.

**Dependencies**
- Standard library: `os`, `testing`.

**Integration role**
- Shared helper likely called by containerd worker tests to avoid false failures when run unprivileged on Unix.

**Risks / edge cases**
- Coarse root check only; does not verify specific capabilities (e.g., namespace/cgroup permissions).
- Can mask environment-specific failures by skipping broadly.

**Study notes**
- Locate calling tests to see which operations truly require root and whether capability-based checks would be more precise.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/containerd/containerd_test_windows.go`

**Purpose**
- Windows counterpart of `checkRequirement` for API parity with Unix test code.

**Important symbols / configuration**
- `checkRequirement(t *testing.T)` is a no-op.
- `//lint:ignore U1000` keeps linter quiet when helper appears unused directly.

**Dependencies**
- Standard library: `testing`.

**Integration role**
- Enables cross-platform test code to call `checkRequirement` unconditionally with platform-specific behavior.

**Risks / edge cases**
- Assumes no special Windows requirement; if future tests need privilege checks, this helper may become insufficient.

**Study notes**
- Review Windows test coverage for containerd worker paths that might still require elevated permissions or specific host features.

