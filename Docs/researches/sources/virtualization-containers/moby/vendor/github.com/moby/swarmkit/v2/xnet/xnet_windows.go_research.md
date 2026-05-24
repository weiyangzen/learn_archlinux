# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/xnet/xnet_windows.go

Source group: `group-033840-004627a09c66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/xnet/xnet_unix.go`

- **Purpose**
  - Unix-specific implementation of local control-channel networking for `xnet`.
  - Provides OS-neutral API (`ListenLocal`, `DialTimeoutLocal`) backed by Unix domain sockets.

- **Important symbols / configuration**
  - Build tag: `//go:build !windows` ensures this file is selected on non-Windows.
  - `ListenLocal(socket string)` → `net.Listen("unix", socket)`.
  - `DialTimeoutLocal(socket string, timeout time.Duration)` → `net.DialTimeout("unix", socket, timeout)`.

- **Dependencies**
  - Standard library only: `net`, `time`.

- **Integration role**
  - Serves as one half of a cross-platform shim (`xnet_unix.go` + `xnet_windows.go`) so higher-level swarmkit code can open/dial “local sockets” without OS branching.

- **Risks / behavior notes**
  - No socket-file lifecycle handling here (e.g., stale socket path cleanup) and no explicit permission setup; behavior depends on caller/environment.
  - Timeout behavior delegates fully to Go’s Unix socket dial semantics.

- **Study notes**
  - Very thin adapter: almost no policy, mostly transport selection.
  - Any reliability/security behavior for Unix sockets likely lives in callers, not this file.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/xnet/xnet_windows.go`

- **Purpose**
  - Windows-specific implementation of the same local control-channel API, using named pipes instead of Unix sockets.

- **Important symbols / configuration**
  - Build tag: `//go:build windows`.
  - `ListenLocal(socket string)`:
    - Uses `winio.ListenPipe` with `winio.PipeConfig`.
    - Security descriptor (`sddl`): `D:P(A;;GA;;;BA)(A;;GA;;;SY)` (Administrators + SYSTEM full access).
    - `MessageMode: true` to support `CloseWrite()`.
    - `InputBufferSize`/`OutputBufferSize`: `65536` each.
  - `DialTimeoutLocal(socket string, timeout time.Duration)`:
    - Uses `winio.DialPipe(socket, &timeout)`.

- **Dependencies**
  - Standard library: `net`, `time`.
  - External vendored dependency: `github.com/Microsoft/go-winio`.

- **Integration role**
  - Windows counterpart to Unix adapter, preserving identical function signatures so upstream code remains platform-agnostic.

- **Risks / behavior notes**
  - ACL is hardcoded; non-admin/non-SYSTEM service identities may be unable to connect unless changed upstream.
  - Named-pipe semantics differ from Unix sockets (message mode, pipe-specific behavior), so cross-OS edge cases may appear despite shared API.
  - Performance/security posture depends on fixed buffer sizes and SDDL choices in this file.

- **Study notes**
  - This file carries most platform policy (ACL + pipe mode + buffer sizing), unlike the Unix file’s minimal mapping.
  - Good place to inspect first when debugging Windows-only local control connectivity/permission issues.

