# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/pools/pools.go

Source group: `group-035775-6c3a9bdd3246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/pools/pools.go`

### Purpose
Central shared pool utilities for reusable `bufio.Reader`/`bufio.Writer` instances (32 KiB), reducing transient allocations and GC pressure in hot I/O paths.

### Important symbols and configuration
- `BufioReader32KPool`, `BufioWriter32KPool`: package-level singleton pools initialized in `init()`.
- `buffer32K = 32 * 1024`: fixed default buffer size used by both pools.
- `BufioReaderPool` / `BufioWriterPool`: thin wrappers around `sync.Pool`.
- `Get(...)`: acquires pooled object and `Reset(...)` to bind new underlying reader/writer.
- `Put(...)`: `Reset(nil)` then return to pool, avoiding retention of previous backing objects.
- `Copy(dst, src)`: convenience copy path using pooled reader (`BufioReader32KPool`).
- `NewReadCloserWrapper(...)` / `NewWriteCloserWrapper(...)`: lifecycle wrappers that return pooled buffers on `Close()` and optionally close underlying stream.

### Dependencies
- Stdlib: `bufio`, `io`, `sync`.
- Internal: `go.podman.io/storage/pkg/ioutils` for close-wrapper construction (`NewReadCloserWrapper`, `NewWriteCloserWrapper`).

### Integration role
- Acts as shared infra for storage/vendor code that needs buffered streaming without per-call allocation.
- Encourages consistent buffer sizing and cleanup behavior across packages by centralizing pool creation in one package.

### Risks / caveats
- Close callback paths ignore underlying `Close()`/`Flush()` errors (always return `nil`), which can hide write/close failures.
- `sync.Pool` is opportunistic (items may be dropped at GC); consumers must treat it as perf optimization, not capacity guarantee.
- Correctness relies on callers not using buffers after `Put()`/wrapper `Close()`.

### Study notes
- `Reset(nil)` before `Put()` is a deliberate anti-retention pattern.
- Writer wrapper flushes before closing underlying writer, preserving buffered data semantics.
- Unexported pool constructors enforce “define shared pools here” governance.

