# Research: sources/virtualization-containers/moby/daemon/internal/mountref/counter.go

Source group: `group-032472-fb331241c397`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/mountref/counter.go`

### Purpose
Provides a concurrency-safe reference counter keyed by mount `path`, intended for graphdriver `Get/Put` lifecycle tracking. It lazily initializes each path and optionally seeds initial usage by checking whether the path is already mounted.

### Important symbols / configuration
- `type minfo struct { check bool; count int }`
  - `check`: one-time guard so mount-state bootstrap happens only once per path.
  - `count`: current refcount.
- `type Counter struct`
  - `counts map[string]*minfo`: per-path state.
  - `mu sync.Mutex`: global lock for all operations.
  - `isMounted Checker`: injected mount detection function.
- `type Checker func(path string) bool`
  - Dependency injection point; caller defines mount truth source.
- `NewCounter(c Checker) *Counter`
  - Constructs counter with empty map and checker.
- `Increment(path string) int` / `Decrement(path string) int`
  - Public API wrapping shared `incdec`.
- `incdec(path, infoOp)`
  - Core logic: lock, lazy create, one-time mount bootstrap (`if isMounted(path) { count++ }`), apply increment/decrement op, delete entry if `count <= 0`, return resulting count.

### Dependencies
- Standard library only: `sync`.
- External behavior dependency is entirely via injected `Checker`.

### Integration role
Acts as daemon-internal mount reference accounting glue between runtime mount reality and in-process Get/Put calls. The one-time bootstrap prevents undercounting when daemon state starts without a prior in-memory counter but mount is already active.

### Risks / edge cases
- `Checker` executes while holding `mu`; slow/blocking checker can serialize all ref operations.
- Re-entrant checker calling back into this counter could deadlock.
- `Decrement` on unknown path can return negative (`-1`) before deletion; callers must handle non-positive returns correctly.
- Mount state is only sampled once per path (`check` flag). External mount/unmount changes after first touch are not reflected automatically.
- Single global mutex may become contention point under high parallel mount churn.

### Study notes
- Verify expected semantics for negative return from `Decrement`; current design allows transient negative result even though entry is removed.
- Confirm checker implementations are fast and non-reentrant.
- If scalability issues appear, consider lock partitioning or per-path synchronization, but preserve one-time bootstrap behavior.

