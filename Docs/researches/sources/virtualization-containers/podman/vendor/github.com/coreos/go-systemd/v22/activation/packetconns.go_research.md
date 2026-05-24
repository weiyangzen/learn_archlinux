# Research: sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/activation/packetconns.go

Source group: `group-035186-114996878b6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/activation/files.go`
- Purpose: Convenience helper to group activated file descriptors by name (`map[string][]*os.File`), built on top of `Files(true)`.
- Important symbols/config:
  - `FilesWithNames()`: calls `Files(true)` and buckets by `f.Name()`.
- Dependencies:
  - Internal dependency on `Files`.
  - Standard lib: `os`.
- Integration role:
  - Higher-level API for name-based lookup when multiple systemd-passed FDs share logical names.
- Risks:
  - Consumes activation env via `Files(true)`; subsequent activation reads in-process will likely return nothing.
  - Name collisions are expected and handled via slice values.
- Study notes:
  - This function is intentionally thin; behavior is dominated by `Files` implementation and env lifecycle.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/activation/files_stub.go`
- Purpose: Non-Unix fallback implementation.
- Important symbols/config:
  - Build tag: `//go:build !unix`.
  - `Files(unsetEnv bool) []*os.File` always returns `nil`.
- Dependencies:
  - Standard lib: `os` (type only).
- Integration role:
  - Keeps API portable/compilable outside Unix while disabling socket activation behavior.
- Risks:
  - Silent no-op on non-Unix; callers must tolerate `nil`/empty activation results.
- Study notes:
  - Confirms activation logic is Unix-only by design.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/activation/files_unix.go`
- Purpose: Core systemd socket-activation FD intake on Unix.
- Important symbols/config:
  - Build tag: `//go:build unix`.
  - `listenFdsStart = 3` (`SD_LISTEN_FDS_START`).
  - Env contract: `LISTEN_PID`, `LISTEN_FDS`, `LISTEN_FDNAMES`.
  - `Files(unsetEnv bool)`: validates PID and FD count, sets `FD_CLOEXEC`, names FDs, wraps via `os.NewFile`.
- Dependencies:
  - Stdlib: `os`, `strconv`, `strings`, `syscall`.
  - External protocol dependency: systemd fd-passing semantics.
- Integration role:
  - Foundational entrypoint used by listeners/packetconns helpers; all activation objects originate here.
- Risks:
  - If env vars are malformed or PID mismatch, returns `nil` silently.
  - `unsetEnv=true` clears activation env (good for safety, but one-shot behavior can surprise callers).
  - Name parsing is positional (`:` split); partial/missing names fall back to `LISTEN_FD_<n>`.
- Study notes:
  - `defer Unsetenv(...)` ensures cleanup even on early returns.
  - `CloseOnExec` prevents accidental fd leakage to subprocesses.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/activation/listeners.go`
- Purpose: Convert activated FDs into stream listeners (and optional TLS wrappers), with index-preserving and name-grouped variants.
- Important symbols/config:
  - `Listeners()`: `[]net.Listener`, preserves FD order, leaves `nil` for non-listener sockets.
  - `ListenersWithNames()`: `map[string][]net.Listener` keyed by FD name.
  - `TLSListeners(tlsConfig *tls.Config)` and `TLSListenersWithNames(...)`: wrap TCP listeners with `tls.NewListener`.
- Dependencies:
  - Internal: `Files(true)`.
  - Stdlib: `net`, `crypto/tls`.
- Integration role:
  - Primary adapter layer for services expecting `net.Listener` from systemd activation sockets.
- Risks:
  - `TLSListeners` can panic on `nil` entries: it calls `l.Addr()` without checking `l != nil` even though `Listeners()` documents nil gaps.
  - Functions ignore conversion errors (`net.FileListener` failures are dropped), reducing observability.
  - `Files(true)` means activation env is consumed per call path.
- Study notes:
  - File handles are closed after successful conversion (`f.Close()`), relying on net package dup/ownership behavior.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/activation/packetconns.go`
- Purpose: Convert activated FDs into datagram-style `net.PacketConn` values.
- Important symbols/config:
  - `PacketConns()`: preserves FD order and leaves `nil` for non-packet sockets.
- Dependencies:
  - Internal: `Files(true)`.
  - Stdlib: `net`.
- Integration role:
  - UDP/packet-socket counterpart to `Listeners`, enabling socket-activated datagram services.
- Risks:
  - Like listeners path, conversion errors are suppressed.
  - One-shot env consumption via `Files(true)` applies here too.
- Study notes:
  - Symmetric API shape with `Listeners()` simplifies caller-side selection between stream vs packet workflows.

