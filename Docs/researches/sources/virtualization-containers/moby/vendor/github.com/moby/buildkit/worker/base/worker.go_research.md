# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/base/worker.go

Source group: `group-033712-267d85cbcb1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/worker/base/worker.go`

**Purpose**
- Implements BuildKit’s legacy “base” worker composition layer that wires cache, sources, execution, export, and GC behaviors into one `Worker`.
- Acts as an adapter between solver operations (`pb.Op_*`) and concrete runtime components (`cache.Manager`, `executor.Executor`, source resolvers, exporters).
- Includes explicit TODO that this file should eventually disappear in favor of backend-specific workers (`ContainerdWorker`, `OCIWorker`).

**Important symbols / configuration**
- `WorkerOpt`: core dependency injection surface (snapshotter, content store, image store, registry hosts, lease manager, network providers, metadata store, parallelism semaphore, CDI manager, GC hooks, etc.).
- `Worker`: runtime instance holding `CacheMgr`, `SourceManager`, `imageWriter`, and concrete source handlers (`ImageSource`, `OCILayoutSource`, optional `GitSource`, `HTTPSource`).
- `NewWorker`: main constructor; initializes cache manager, registers source backends (image, blob, git-if-supported, http, local, OCI layout), builds image writer, and cleans temporary leases labeled `buildkit/lease.temporary`.
- `ResolveOp`: dispatches protobuf ops to solver ops (`Source`, `Exec`, `File`, `Build`, `Merge`, `Diff`).
- `ResolveSourceMetadata`: routes source metadata resolution by identifier type (`containerimage`, `oci`, `git`, `http`) and fills `sourceresolver.MetaResponse`.
- `FromRemote`: imports remote descriptors into cache chain via `GetByBlob`, handling provider checks, progress, annotations, creation time, snapshot labels, and optional unlazy session.
- `Platforms(noCache bool)`: dynamically appends host-supported platforms when `noCache=true`.
- `Exporter(name)`: factory for `image`, `local`, `tar`, `oci`, `docker` exporters.
- `ID(root)`: persists/reads worker ID at `<root>/workerid`.

**Dependencies**
- Heavy coupling to BuildKit internals: `cache`, `source`, `solver`, `ops`, exporter packages, session/progress utilities.
- Container/image plumbing via containerd content/diff/images APIs and OCI descriptor/platform types.
- Uses lease and GC utilities (`leaseutil.Manager`, `GarbageCollect` callback) to manage lifecycle.
- Relies on optional runtime capabilities: git support check (`git.Supported()`), optional image store, optional resource monitor, optional remote provider extensions (`SnapshotLabels`, `UnlazySession`).

**Integration role**
- Central assembly point used by higher-level BuildKit orchestration to create a worker capable of:
  - resolving and executing LLB graph ops,
  - materializing/importing cache refs,
  - resolving source metadata for frontend/solver flows,
  - exporting outputs in multiple formats,
  - exposing disk usage/prune/GC controls.

**Risks / edge cases**
- Mutable platform list in `Platforms(noCache=true)` appends to `w.WorkerOpt.Platforms`; repeated calls can alter worker state over time.
- `PruneCacheMounts` releases refs asynchronously (`go mref.Release(...)`), which may complicate deterministic cleanup timing.
- `Close` aggregates errors but continues shutdown; partial cleanup failures can be easy to miss if caller ignores joined error.
- Lease cleanup in `NewWorker` deletes all temporary leases matching the label; correctness depends on label hygiene.
- `FromRemote` repeatedly releases previous `current` refs while chaining; error paths are careful but lifecycle complexity is high.
- `ID` writes `workerid` with mode `0400`; portability/permission expectations must match runtime user model.

**Study notes**
- This file is mostly composition/orchestration, not low-level algorithmic logic.
- Best follow-up reading order for behavior tracing:
  1. `cache.Manager` (`Get`, `GetByBlob`, `Prune`, `DiskUsage`)
  2. `ops.New*Op` implementations for execution semantics
  3. `containerimage`/`git`/`http` source metadata resolvers
  4. exporter implementations (`imageexporter`, `ociexporter`) for output paths.
- Keep in mind the deprecation note: architecture may be transitioning away from this shared base abstraction.

