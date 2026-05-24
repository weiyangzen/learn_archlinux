# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/transport/readyreader/raw_conn_nonlinux.go

Source group: `group-035978-85cacaca75f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `raw_conn_linux.go`
**Purpose**
- Linux-specific low-level helpers for `readyreader` non-blocking raw socket reads.

**Important symbols / configuration**
- `isRawConnSupported() bool`: hardcoded `true` on Linux.
- `sysRead(fd uintptr, p []byte)`: uses `syscall.Read`.
- `wouldBlock(err error)`: checks `syscall.EAGAIN` / `syscall.EWOULDBLOCK`.

**Dependencies**
- Standard library `syscall` only.

**Integration role**
- Provides OS-specific primitives used by `ready_reader.go`’s `nonBlockingReader` callback path.
- Encapsulates “would block” handling so higher-level logic can loop via `RawConn.Read`.

**Risks**
- Uses legacy `syscall` API (intentional), so portability/maintenance relies on gRPC keeping this compatibility rationale valid.
- Error matching is narrow to classic non-blocking errno cases.

**Study notes**
- Comment documents race-detector behavior as the reason for preferring `syscall` over `x/sys/unix` in this path.
- This file is the enabling half of build-split behavior with `raw_conn_nonlinux.go`.

---

### `raw_conn_nonlinux.go`
**Purpose**
- Non-Linux fallback stubs for `readyreader` raw-conn helpers.

**Important symbols / configuration**
- Build tag: `//go:build !linux`.
- `isRawConnSupported() bool`: returns `false`.
- `sysRead` / `wouldBlock`: panic if called.

**Dependencies**
- No imports; pure stubs.

**Integration role**
- Forces `NewNonBlocking` in `ready_reader.go` to disable raw-conn optimization on non-Linux.
- Panic stubs serve as guardrails if invariants are broken.

**Risks**
- If call paths bypass `isRawConnSupported()` checks, panics occur at runtime.
- Non-Linux platforms always lose the non-blocking raw optimization here.

**Study notes**
- Design is fail-fast: unsupported platform behavior is explicit rather than silently degraded inside these helpers.

---

### `ready_reader.go`
**Purpose**
- Core abstraction and implementations for “non-memory-pinning reads” with buffer-pool integration.
- Provides both direct `Reader` API and buffered `io.Reader` adapter.

**Important symbols / configuration**
- `type Reader interface { ReadOnReady(bufSize int, pool mem.BufferPool) ... }`.
- `NewNonBlocking(r io.Reader) Reader`:
  - Returns existing `Reader` implementation if present.
  - Requires `isRawConnSupported()`.
  - Restricts concrete types to `*net.TCPConn`, `*net.UDPConn`, `*net.UnixConn`, `*net.IPConn` before `syscall.Conn` assertion.
- `nonBlockingReader`:
  - Holds `syscall.RawConn`, reusable `readState`, and `doRead` callback.
  - Callback allocates from pool, calls `sysRead`, returns retry signal based on `wouldBlock`.
- `ReadOnReady` on `nonBlockingReader`:
  - Calls `raw.Read(callback)`, normalizes closure (`n==0`) to `io.EOF`, handles pool return on all error paths.
- `blockingReader` + `New(r io.Reader)`:
  - Fallback path when raw conn optimization unavailable.
- `NewBuffered(rd Reader, size int, pool mem.BufferPool)` and `bufReadyReader.Read`:
  - Single-read buffering semantics.
  - Large-read fast path: direct read into caller buffer via `constBufferPool`.
- `constBufferPool`:
  - Adapts a caller-owned byte slice to `mem.BufferPool` interface (`Put` no-op).

**Dependencies**
- Stdlib: `io`, `net`, `syscall`.
- gRPC package: `google.golang.org/grpc/mem` (`BufferPool` contract).

**Integration role**
- This is the transport-side read adapter layer between socket readiness/raw syscalls and pooled-memory consumption.
- Used to reduce long-lived memory pinning while preserving `io.Reader` compatibility via buffering wrapper.

**Risks**
- Correctness depends on strict buffer lifecycle discipline (`Get`/`Put` symmetry); leaks or double puts would be subtle.
- Type restriction in `NewNonBlocking` is security/correctness critical (avoids reading encrypted/raw mismatched streams); expanding types carelessly is dangerous.
- `bufReadyReader.Read` intentionally may return `n < len(p)` from at most one underlying read; callers assuming full fills may mis-handle.
- EOF/error ordering behavior follows `io.Reader` edge cases; integration code must process `n > 0` before `err`.

**Study notes**
- `readState` and `doRead` as struct fields are micro-optimizations to reduce heap allocations in hot path.
- Non-blocking path and buffered wrapper are separate concerns: readiness-aware acquisition vs. consumer-facing read ergonomics.


