# Research: sources/virtualization-containers/containerd/pkg/gc/gc_test.go

Source group: `group-028518-3687b034d155`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/pkg/gc/gc.go`

- **Purpose:** Core GC utilities for containerd resources: graph marking (`Tricolor`, `ConcurrentMark`) plus deletion pass (`Sweep`). Designed for deterministic cleanup when callers provide stable snapshots of roots/all/refs.
- **Important symbols/configuration:**  
  - `ResourceType` and `ResourceMax (0x1F)`: low 5 bits are canonical type; upper bits can carry caller metadata during mark.  
  - `Node {Type, Namespace, Key}`: graph vertex identity and lookup key.  
  - `Tricolor(...)`: single-thread depth-first tri-color mark; masks `id.Type` with `ResourceMax` before finalizing reachable set.  
  - `ConcurrentMark(...)`: channel/workgroup-based concurrent traversal; cancel-on-first-error via `context.WithCancel` + `sync.Once`.  
  - `Sweep(...)`: removes nodes not present in reachable map.
- **Dependencies:** only stdlib (`context`, `sync`, `time`); graph expansion/removal logic is fully injected by callbacks (`refs`, `remove`).
- **Integration role:** reusable GC engine layer; storage/snapshot/content subsystems can plug in object graph discovery and deletion while keeping traversal logic centralized.
- **Risks/edge cases:**  
  - Callers must freeze graph inputs during run; mutations can cause incorrect reachability/deletion.  
  - `ConcurrentMark` spawns one goroutine per discovered node; large graphs may cause high goroutine/memory pressure.  
  - Duplicate references are deduped late (after channel receive), so queue/work can still inflate.  
  - Inconsistency risk: `Tricolor` normalizes `Type` bits, `ConcurrentMark` does not.
- **Study notes:** compare callback contracts carefully: sync `refs(Node) []Node` vs async `refs(ctx, node, emit)`; verify downstream code expects normalized `Node.Type` semantics across both mark paths.

### `sources/virtualization-containers/containerd/pkg/gc/gc_test.go`

- **Purpose:** Validates reachability behavior for both mark implementations and provides a small `Tricolor` benchmark.
- **Important symbols/configuration:**  
  - `TestTricolorBasic`: cyclic/branching graph; asserts reachable set from roots `A,C` equals `{A,B,C,D,F,H}`.  
  - `TestConcurrentBasic`: same idea with root channel + context and an extra unreachable chain (`G -> I`) to confirm exclusion.  
  - `BenchmarkTricolor`: expands graph with 100 synthetic nodes (`X0..X99`) pointing to `D`.  
  - Helpers: `lookup`, `lookupc`, `toNodes`, `writeNodes`.
- **Dependencies:** stdlib test stack (`testing`, `reflect`, `context`, `fmt`); no external packages.
- **Integration role:** serves as executable contract for GC traversal semantics and callback shapes used by production code.
- **Risks/gaps in coverage:**  
  - No tests for error propagation/cancellation paths in `ConcurrentMark`.  
  - No tests for `Sweep` behavior (including remove-error short-circuit).  
  - No tests around `ResourceType` high-bit masking behavior.  
  - No stress/race-oriented test for very large fan-out in concurrent traversal.
- **Study notes:** useful as minimal reference for expected callback usage; add targeted tests for failure/cancellation and `Type` normalization to lock in subtle semantics.

