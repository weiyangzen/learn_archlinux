# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/readyreader/raw_conn_nonlinux.go

Source group: `group-028200-318ea61c48c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/readyreader/raw_conn_linux.go`

- **Purpose**: Linux-specific syscall helpers for `readyreader`’s RawConn path.
- **Important symbols/config**
  - `isRawConnSupported() bool`: hard-coded `true` on Linux.
  - `sysRead(fd uintptr, p []byte)`: uses `syscall.Read`.
  - `wouldBlock(err error)`: checks `syscall.EAGAIN` / `syscall.EWOULDBLOCK`.
- **Dependencies**: only `syscall`.
- **Integration role**: provides OS-specific primitives consumed by `ready_reader.go`’s non-blocking RawConn implementation.
- **Risks / edge cases**
  - Intentionally relies on deprecated-style `syscall` package for race-detector behavior consistency; changing to `x/sys/unix` could reintroduce race issues noted in comments.
  - Error classification is limited to standard would-block errors.
- **Study notes**
  - This file is part of a platform split; behavior must be read alongside `raw_conn_nonlinux.go`.
  - Key design intent: avoid memory pinning while preserving race-detector-safe syscall behavior.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/readyreader/raw_conn_nonlinux.go`

- **Purpose**: non-Linux build target behavior for RawConn helpers.
- **Important symbols/config**
  - Build tag: `//go:build !linux`.
  - `isRawConnSupported() bool`: always `false`.
  - `sysRead(...)` and `wouldBlock(...)`: panic stubs, explicitly “not implemented”.
- **Dependencies**: none beyond language/runtime.
- **Integration role**: disables RawConn optimization on non-Linux and prevents accidental use of unimplemented code paths.
- **Risks / edge cases**
  - If call sites bypass `isRawConnSupported()` gating, runtime panic occurs.
  - “non-unix platforms” wording in panic suggests intent, but build tag is only `!linux` (includes other Unix-like OSes too).
- **Study notes**
  - Safety relies on higher-level constructor logic (`NewNonBlocking`) not calling these methods when unsupported.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/transport/readyreader/ready_reader.go`

- **Purpose**: defines `readyreader` abstraction and implementations for buffered/non-buffered reads that avoid unnecessary memory pinning and integrate with `mem.BufferPool`.
- **Important symbols/config**
  - `type Reader interface { ReadOnReady(...) }`: optional extension point for `net.Conn` implementations.
  - `NewNonBlocking(r io.Reader) Reader`: chooses optimized RawConn-based reader when safe.
  - `nonBlockingReader` + `readState` + `doRead`: uses `syscall.RawConn.Read` callback with pooled buffers and would-block retry signaling.
  - Type restriction in `NewNonBlocking`: only `*net.TCPConn`, `*net.UDPConn`, `*net.UnixConn`, `*net.IPConn` to avoid wrapped/encrypted conn misuse.
  - `ReadOnReady` on `nonBlockingReader`: normalizes `n==0` to `io.EOF`, handles callback error vs syscall read error distinctly.
  - `blockingReader`: fallback `io.Reader` path with pool allocation.
  - `New(r io.Reader)`: tries non-blocking, else fallback.
  - `bufReadyReader` / `NewBuffered`: buffered `io.Reader` wrapper over `Reader`, including direct-read fast path when `len(p) >= bufSize`.
  - `constBufferPool`: temporary adapter so direct read can target caller-provided slice.
- **Dependencies**
  - stdlib: `io`, `net`, `syscall`.
  - gRPC internal: `google.golang.org/grpc/mem` (`BufferPool` contract).
  - OS-specific hooks: `isRawConnSupported`, `sysRead`, `wouldBlock`.
- **Integration role**
  - Central adapter between transport I/O and pooled-memory strategy.
  - Provides a consistent API to upper layers regardless of RawConn availability.
  - `NewBuffered` offers controlled buffering semantics compatible with `io.Reader`.
- **Risks / edge cases**
  - Correct buffer lifecycle is critical; code explicitly returns buffers on all error/EOF paths.
  - `bufReadyReader.Read` may return `(n>0, err!=nil)` via deferred `b.err` behavior; callers must follow `io.Reader` contract.
  - Non-blocking logic depends on callback state fields; not inherently concurrent-safe for shared reader use.
  - `nonlinux` panic stubs mean constructor gating must remain intact.
- **Study notes**
  - Important invariant: `n==0` from syscall read on socket closure is converted to `io.EOF`.
  - Performance intent: avoid copies for large reads and avoid heap allocations by storing callback state on struct fields.
  - Security/correctness intent: explicit concrete-conn type check prevents reading encrypted wire data from underlying raw socket wrappers.

