# Research: sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/activation/packetconns.go

Source group: `group-033262-c2e852594c20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/activation/files.go`
- **Purpose**: Convenience helper that groups activated FDs by name instead of by index order.
- **Important symbols/config**: `FilesWithNames()` calls `Files(true)` and builds `map[string][]*os.File` keyed by `f.Name()`.
- **Dependencies**: Local `Files` function; Go `os.File` naming semantics.
- **Integration role**: Used by callers that rely on `LISTEN_FDNAMES` labels (or generated fallback names) to select sockets by logical name.
- **Risks**: 
  - Calls `Files(true)`, so activation env vars are consumed/unset immediately.
  - Does not close files; lifecycle ownership is passed to caller.
  - Duplicate names intentionally coalesce into slices, so single-value assumptions can break.
- **Study notes**: Name grouping is lossy for original FD order; keep using `Files()` when positional mapping matters.

### `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/activation/files_stub.go`
- **Purpose**: Non-Unix stub implementation for build compatibility.
- **Important symbols/config**: Build tag `//go:build !unix`; `Files(unsetEnv bool) []*os.File` always returns `nil`.
- **Dependencies**: Only `os` type import.
- **Integration role**: Lets cross-platform builds compile while effectively disabling systemd socket activation off Unix.
- **Risks**: Silent no-op behavior may hide missing activation support if caller does not handle empty/nil results.
- **Study notes**: Platform behavior diverges sharply; tests should assert Unix vs non-Unix expectations.

### `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/activation/files_unix.go`
- **Purpose**: Core Unix implementation of systemd fd-passing (`LISTEN_PID`, `LISTEN_FDS`, `LISTEN_FDNAMES`) to `[]*os.File`.
- **Important symbols/config**:
  - Build tag `//go:build unix`.
  - `listenFdsStart = 3` (systemd convention).
  - `Files(unsetEnv bool)` validates `LISTEN_PID == os.Getpid()` and `LISTEN_FDS > 0`.
  - Optional deferred unsetting of `LISTEN_PID`, `LISTEN_FDS`, `LISTEN_FDNAMES`.
  - Parses names via `strings.Split(..., ":")`; fallback names `LISTEN_FD_<fd>`.
  - Sets `syscall.CloseOnExec(fd)` before wrapping via `os.NewFile`.
- **Dependencies**: `os`, `strconv`, `strings`, `syscall`; systemd environment protocol.
- **Integration role**: Foundation for all higher-level activation helpers (`Listeners`, `PacketConns`, name-based variants).
- **Risks**:
  - `unsetEnv=true` is one-shot; repeated calls in same process return nil after first call.
  - Name parsing is positional; malformed `LISTEN_FDNAMES` just falls back silently.
  - Returns `nil` on any parse/PID mismatch, which can blur error diagnostics.
- **Study notes**: Security/process-hygiene intent is clear: verify PID and set close-on-exec to avoid descriptor leaks to child processes.

### `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/activation/listeners.go`
- **Purpose**: Converts activated files into stream listeners, with optional TLS wrapping and name grouping helpers.
- **Important symbols/config**:
  - `Listeners() ([]net.Listener, error)`: preserves index, inserts `nil` for non-listener FDs.
  - `ListenersWithNames() (map[string][]net.Listener, error)`: groups by file name.
  - `TLSListeners(tlsConfig *tls.Config)` and `TLSListenersWithNames(...)`: wrap only listeners where `Addr().Network() == "tcp"`.
- **Dependencies**: `Files(true)`, `net.FileListener`, `crypto/tls`.
- **Integration role**: Primary API for daemons expecting systemd-passed TCP/Unix stream sockets, optionally upgrading TCP endpoints to TLS in-process.
- **Risks**:
  - Conversion failures are swallowed per FD (`err` ignored), so caller only sees `nil` holes.
  - File is closed only on successful conversion; failed conversions leave file handles open.
  - TLS wrapping decision is network-string-based; non-`"tcp"` variants are intentionally skipped.
- **Study notes**: Choose slice API when order matters; choose map API when fd names are the routing key.

### `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/activation/packetconns.go`
- **Purpose**: Converts activated files into datagram-oriented `net.PacketConn` objects.
- **Important symbols/config**: `PacketConns()` mirrors `Listeners()` pattern using `net.FilePacketConn`.
- **Dependencies**: `Files(true)`, `net`.
- **Integration role**: UDP/packet-socket counterpart to listener helpers for services socket-activated on datagram endpoints.
- **Risks**:
  - Per-FD conversion errors are ignored, represented as `nil` entries only.
  - Same file-close asymmetry: close on success, potential leak on conversion failure.
- **Study notes**: Caller must scan returned slice for `nil` and should not rely on non-nil error for per-socket conversion problems.

