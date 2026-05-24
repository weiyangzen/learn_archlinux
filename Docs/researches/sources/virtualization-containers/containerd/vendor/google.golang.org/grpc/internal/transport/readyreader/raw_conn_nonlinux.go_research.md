# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/readyreader/raw_conn_nonlinux.go

Source group: `group-029246-04d3a26f03fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/readyreader/raw_conn_linux.go`

- **Purpose:** Linux-specific low-level helpers for `readyreader` non-blocking socket reads via raw file descriptor access.
- **Important symbols/configuration:**
  - `isRawConnSupported() bool` returns `true` on Linux, enabling RawConn path.
  - `sysRead(fd uintptr, p []byte)` calls `syscall.Read`.
  - `wouldBlock(err error)` treats `syscall.EAGAIN`/`syscall.EWOULDBLOCK` as retryable non-readiness.
- **Dependencies:** Go `syscall` package only.
- **Integration role:** Supplies platform hooks used by `ready_reader.go` (`NewNonBlocking` + RawConn callback flow) to perform readiness-gated reads without long-lived memory pinning.
- **Risks:** Uses legacy `syscall` (intentional for race-detector behavior consistency); Linux-only assumptions around error codes.
- **Study notes:** The race-detector comment is design-critical: mixing `syscall` and `x/sys/unix` read/write paths is explicitly avoided.

---

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/readyreader/raw_conn_nonlinux.go`

- **Purpose:** Non-Linux stub implementation that disables raw-connection optimization.
- **Important symbols/configuration:**
  - Build tag `//go:build !linux`.
  - `isRawConnSupported() bool` returns `false`.
  - `sysRead(...)` and `wouldBlock(...)` panic if called.
- **Dependencies:** None beyond language/runtime.
- **Integration role:** Forces `ready_reader.go` to skip RawConn path and use fallback reader on non-Linux builds.
- **Risks:** Panic guards mean any accidental call path on non-Linux would fail hard; correctness depends on callers respecting `isRawConnSupported`.
- **Study notes:** This file is intentionally incomplete feature parity; it is a capability gate, not an alternative implementation.

---

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/transport/readyreader/ready_reader.go`

- **Purpose:** Core abstraction and implementations for non-memory-pinning reads, with Linux RawConn optimization plus buffered adapter.
- **Important symbols/configuration:**
  - `type Reader` with `ReadOnReady(bufSize, pool)` contract.
  - `NewNonBlocking(r io.Reader) Reader`: prefers custom `Reader`, else tries `syscall.RawConn` path when platform/type checks pass.
  - Type restriction in `NewNonBlocking`: only `*net.TCPConn`, `*net.UDPConn`, `*net.UnixConn`, `*net.IPConn` to avoid encrypted-wrapper misreads.
  - `nonBlockingReader` + `readState` + callback `doRead`: allocates from pool, performs `sysRead`, handles would-block/error semantics.
  - `ReadOnReady` (nonBlocking): reconciles `raw.Read` callback errors, converts `n==0` to `io.EOF`, ensures pool return paths.
  - `blockingReader`: fallback `io.Reader` implementation using pool buffer.
  - `New(r io.Reader) Reader`: non-blocking if available, otherwise blocking fallback.
  - `bufReadyReader` + `NewBuffered`: exposes standard `io.Reader` with one-read buffering behavior and direct-read fast path for large caller buffers.
  - `constBufferPool`: temporary pool wrapper for direct read into caller buffer.
- **Dependencies:** `io`, `net`, `syscall`, and `google.golang.org/grpc/mem` (`BufferPool`).
- **Integration role:** Transport-level read primitive for gRPC internals, balancing performance (readiness-based fd reads, reduced pinning/copies) with broad compatibility (fallback path).
- **Risks:**
  - Statefulness implies not safe for concurrent `ReadOnReady`/`Read` calls on same reader instance.
  - Correctness depends on strict buffer pool lifecycle; misuses could leak or double-return buffers.
  - Direct-read path via `constBufferPool` bypasses pooled buffer ownership conventions (intentional but subtle).
  - EOF/error edge behavior is nuanced (`n>0` must be consumed before error interpretation).
- **Study notes:**
  - Key design axis is memory behavior under Go runtime/network stack interactions, not just raw throughput.
  - The buffering layer intentionally returns data from at most one underlying read per `Read`, matching documented semantics and simplifying error propagation.

