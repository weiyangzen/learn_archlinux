# Research: sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/ratelimiter/leakybucket.go

Source group: `group-035372-1e6dec4453e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/ratelimiter/Licence`

- **Purpose**: Declares the upstream license for this vendored `ratelimiter` code (MIT-style license from 99designs).
- **Important terms**:
  - Permissive use: copy/modify/merge/publish/distribute/sublicense/sell allowed.
  - Condition: copyright + permission text must be retained.
  - Warranty/liability disclaimer: software provided “AS IS”.
- **Dependencies/Integration role**: Not code; governs legal reuse of this vendored subtree in Podman’s source distribution.
- **Risks**:
  - If redistributed without retaining this notice, licensing non-compliance risk.
- **Study notes**:
  - Treat as authoritative licensing metadata for this subcomponent.

## `sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/ratelimiter/leakybucket.go`

- **Purpose**: Core leaky-bucket rate-limiting model and state transitions.
- **Important symbols/config**:
  - `LeakyBucket`: `Size`, `Fill`, `LeakInterval`, `Lastupdate`, `Now`.
  - `NewLeakyBucket(size, leakInterval)`: constructor; initializes `Now` to `time.Now`.
  - `updateFill()`: leaks capacity based on elapsed time.
  - `Pour(amount) bool`: admits/rejects increments based on bucket capacity.
  - `DrainedAt()`, `TimeToDrain()`, `TimeSinceLastUpdate()`: timing helpers.
  - `LeakyBucketSer`, `Serialise()`, `DeSerialise()`: persistence-friendly struct round-trip.
- **Dependencies**: Go `time` package only.
- **Integration role**:
  - Provides backend-agnostic rate-limit math/state.
  - Serialized form supports storage backends (e.g., memory or external cache).
- **Risks**:
  - No synchronization; not safe for concurrent mutation without external locking.
  - Uses `float64` for fill/leak arithmetic; precision drift possible over long runtimes.
  - `LeakInterval` is not validated; zero/invalid interval can cause nonsensical behavior.
- **Study notes**:
  - `Now` function injection is useful for deterministic tests.
  - Caller workflow should be “load bucket -> `Pour` -> save bucket”.

## `sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/ratelimiter/memory.go`

- **Purpose**: In-memory `Storage` implementation with opportunistic garbage collection.
- **Important symbols/config**:
  - `Memory.store map[string]LeakyBucket`.
  - `GC_SIZE = 100`: trigger threshold for GC checks.
  - `GC_PERIOD = 60s`: minimum spacing between GC passes.
  - `GetBucketFor(key)`: returns bucket or `"miss"` error.
  - `SetBucketFor(key, bucket)`: writes bucket; may trigger GC.
  - `GarbageCollect()`: deletes drained buckets.
- **Dependencies**: `errors`, `time`.
- **Integration role**:
  - Default lightweight backend for key-scoped buckets in-process.
- **Risks**:
  - `GetBucketFor` returns pointer to a copy (map value copy), not live map entry; caller must call `SetBucketFor` after mutations or changes are lost.
  - Not thread-safe (map access without mutex); concurrent use can race/panic.
  - GC runs only on `SetBucketFor`, so stale entries may persist in low-write scenarios.
  - GC condition uses `len(m.store) > GC_SIZE` (not `>=`), so threshold behavior is slightly delayed.
- **Study notes**:
  - Error string `"miss"` is untyped and brittle for matching.
  - Time comparisons use Unix-second granularity in GC/drained checks.

## `sources/virtualization-containers/podman/vendor/github.com/nxadm/tail/ratelimiter/storage.go`

- **Purpose**: Defines storage abstraction for bucket retrieval/persistence.
- **Important symbols/config**:
  - `type Storage interface { GetBucketFor(string) (*LeakyBucket, error); SetBucketFor(string, LeakyBucket) error }`
- **Dependencies**: None beyond local package types.
- **Integration role**:
  - Decouples rate-limit logic from backend (memory, memcached, etc.).
- **Risks**:
  - Interface contract does not specify concurrency semantics or mutation expectations (copy vs reference), leaving room for backend-specific surprises.
- **Study notes**:
  - Minimal API indicates intended usage cycle: fetch, mutate with `Pour`, persist back.

