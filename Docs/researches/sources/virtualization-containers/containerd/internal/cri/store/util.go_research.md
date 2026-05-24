# Research: sources/virtualization-containers/containerd/internal/cri/store/util.go

Source group: `group-028474-d98009b06383`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/internal/cri/store/util.go`

**Purpose**
- Provides small shared primitives for CRI store internals:
  - `StatsCollector` interface for lifecycle hooks around per-container/sandbox stats tracking.
  - `StopCh` wrapper for one-time, concurrency-safe stop signaling.

**Important symbols / configuration**
- `type StatsCollector interface`
  - `AddContainer(id string)`: initialize stats storage/sampling state for an ID.
  - `RemoveContainer(id string)`: tear down stats state for an ID.
- `type StopCh struct`
  - Fields: `ch chan struct{}` (signal channel), `once sync.Once` (idempotent close guard).
- `NewStopCh() *StopCh`
  - Returns an instance with an open channel (`make(chan struct{})`).
- `(s *StopCh) Stop()`
  - Uses `sync.Once` to safely close channel exactly once.
- `(s *StopCh) Stopped() <-chan struct{}`
  - Exposes read-only stop signal channel to consumers.

**Dependencies**
- Only standard library `sync`.
- No external package imports; intentionally minimal utility layer.

**Integration role**
- `StatsCollector` decouples store components from specific stats implementation details while enforcing add/remove lifecycle events.
- `StopCh` is a reusable cancellation/termination signal primitive for container-related goroutines in CRI store paths.

**Risks / caveats**
- `StatsCollector` contract is minimal; caller/implementer must coordinate semantics (e.g., duplicate add/remove, missing IDs) elsewhere.
- `StopCh` is one-way and non-resettable; once stopped, channel remains closed for lifetime of the object.
- No context payload on stop signal; consumers only get binary stopped/not-stopped state.

**Study notes**
- This file is foundational glue: interface boundary + concurrency primitive, not business logic.
- `sync.Once + close(chan struct{})` is a standard Go pattern for broadcast cancellation with panic-free repeated stop calls.

