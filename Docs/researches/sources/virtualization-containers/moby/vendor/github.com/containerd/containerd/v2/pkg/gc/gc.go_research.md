# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/gc/gc.go

Source group: `group-033185-0b27efb8ab3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/gc/gc.go`

### Purpose
Provides generic GC primitives for containerd-style resource graphs:
- Mark reachable nodes (`Tricolor`, `ConcurrentMark`)
- Delete unreachable nodes (`Sweep`)
- Keep GC policy/data-source logic outside this package via callbacks

### Important symbols and configuration
- `type ResourceType uint8`: resource class identifier.
- `const ResourceMax = 0x1F`: only low 5 bits are canonical resource type; upper 3 bits are caller-usable during mark.
- `type Node { Type, Namespace, Key }`: graph vertex identity.
- `type Stats interface { Elapsed() time.Duration }`: GC timing abstraction (declared here, implemented elsewhere).
- `Tricolor(roots, refs)`: single-thread tri-color traversal (depth-first via slice stack), returns canonicalized reachable set (`Type & ResourceMax`).
- `ConcurrentMark(ctx, rootChan, refs)`: concurrent traversal using goroutines/channel fanout; returns `seen` set.
- `Sweep(reachable, all, remove)`: deletes nodes in `all` absent from `reachable`.

### Dependencies
Only Go stdlib:
- `context` for cancellation propagation in concurrent mark
- `sync` (`WaitGroup`, `Once`) for coordination/error-first cancel
- `time` for `Stats` contract

### Integration role
This file is the reusable GC engine layer. Callers supply:
- root enumeration (`[]Node` or `<-chan Node`)
- adjacency lookup (`refs` callback)
- deletion side effects (`remove` callback)

That separation lets higher layers (metadata/content/snapshot subsystems) plug in storage-specific logic while sharing traversal/sweep behavior.

### Risks and edge cases
- Snapshot consistency is caller responsibility (explicitly documented): mutating graph during mark/sweep can cause incorrect deletes or leaks.
- `Tricolor` normalizes `Node.Type` with `ResourceMax`; `ConcurrentMark` does not. If callers use upper bits as transient flags, reachable-key matching can diverge across implementations.
- `ConcurrentMark` depends on root channel closure; if never closed, function can block indefinitely.
- `Sweep` stops on first `remove` error, potentially leaving partially swept state.
- Memory use scales with reachable-set size (map-backed visited set in both mark strategies).

### Study notes
- `Tricolor` is effectively DFS mark: O(V+E) time, O(V) memory.
- `ConcurrentMark` parallelizes `refs` expansion and cancels all work on first error.
- Matching semantics rely on exact `Node` key equality (`Type`, `Namespace`, `Key`), so canonicalization policy must be consistent across producer/consumer code.

