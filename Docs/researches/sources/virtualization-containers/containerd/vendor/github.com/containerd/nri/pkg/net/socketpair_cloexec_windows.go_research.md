# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/net/socketpair_cloexec_windows.go

Source group: `group-028780-3ce50f4d9c28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### File 1: [conn.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/net/conn.go)
- **Purpose:** Utilities to bridge raw file descriptors and pre-connected sockets into Go `net` abstractions (`net.Conn`, `net.Listener`).
- **Important symbols/configuration:** `NewFdConn(fd int)` wraps an fd via `os.NewFile` + `net.FileConn`; `connListener` turns one existing `net.Conn` into a listener; `Accept()` returns that conn once, then blocks until `Close()`, then returns `io.EOF`.
- **Dependencies:** Standard library only (`net`, `os`, `io`, `sync`, `fmt`, `strconv`).
- **Integration role:** Lets higher layers that expect listener-style APIs consume already-established transport channels (common in plugin/runtime handoff paths).
- **Risks:** `NewFdConn` assumes fd validity/ownership; `Close()` closes wrapped conn (callers must not double-manage lifecycle); single-shot listener semantics can surprise code expecting multi-accept behavior.
- **Study notes:** Channel-based `Accept` behavior is intentional: second `Accept` unblocks only when listener is closed, signaling terminal `EOF`.

### File 2: [socketpair.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/net/socketpair.go)
- **Purpose:** Creates and manages connected Unix-domain-style socket pairs, exposed as `*os.File` or `net.Conn`.
- **Important symbols/configuration:** `SocketPair{local, peer}`; `NewSocketPair()` calls OS-specific `newSocketPairCLOEXEC`; `LocalConn()/PeerConn()` convert file to `net.Conn` and close the file handle afterward.
- **Dependencies:** Standard library (`os`, `net`, `fmt`) plus platform helper function from sibling files.
- **Integration role:** Core IPC primitive for in-process or parent/child communication where two connected endpoints are needed without external bind/listen setup.
- **Risks:** `LocalClose()`/`PeerClose()` ignore close errors; calling `LocalConn()`/`PeerConn()` transfers handle usage pattern (file closed immediately after conversion); misuse can cause lifecycle confusion.
- **Study notes:** `CLOEXEC` handling is delegated by build tags; this file is platform-agnostic orchestration around that detail.

### File 3: [socketpair_cloexec_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/net/socketpair_cloexec_linux.go)
- **Purpose:** Linux implementation of socketpair creation with atomic close-on-exec.
- **Important symbols/configuration:** `newSocketPairCLOEXEC()` uses `unix.Socketpair(AF_UNIX, SOCK_STREAM|SOCK_CLOEXEC, 0)`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Provides safest path on Linux by setting `SOCK_CLOEXEC` at creation time (avoids fork/exec race).
- **Risks:** Linux-only via build tag; assumes AF_UNIX availability and permission to create sockets.
- **Study notes:** This is the preferred modern pattern for fd inheritance safety.

### File 4: [socketpair_cloexec_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/net/socketpair_cloexec_unix.go)
- **Purpose:** Non-Linux Unix fallback for socketpair + close-on-exec.
- **Important symbols/configuration:** Build tag `!linux && !windows`; uses `syscall.ForkLock` around `unix.Socketpair(...)`, then `unix.CloseOnExec` on both fds.
- **Dependencies:** `syscall` and `golang.org/x/sys/unix`.
- **Integration role:** Emulates Linux atomic CLOEXEC behavior where `SOCK_CLOEXEC` at creation is not used.
- **Risks:** Two-step `Socketpair` then `CloseOnExec` is less ideal than atomic flags; lock mitigates fork/exec leak race but must be correctly maintained.
- **Study notes:** `ForkLock` use is the key portability/safety detail to remember here.

### File 5: [socketpair_cloexec_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/net/socketpair_cloexec_windows.go)
- **Purpose:** Windows stub for `newSocketPairCLOEXEC`.
- **Important symbols/configuration:** Always returns invalid handles and `errors.New("...unimplemented for windows")`; comment references `WSA_FLAG_NO_HANDLE_INHERIT` as required future approach.
- **Dependencies:** `golang.org/x/sys/windows` and `errors`.
- **Integration role:** Explicitly marks this feature as unsupported on Windows so callers fail fast.
- **Risks:** Any Windows code path depending on `NewSocketPair()` will fail at runtime; portability is intentionally incomplete.
- **Study notes:** This is a deliberate TODO boundary, not accidental breakage; cross-platform consumers must gate or provide alternate IPC on Windows.

