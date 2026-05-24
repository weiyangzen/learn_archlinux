# Research: sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go

Source group: `group-027673-ec2e19397259`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go`

- **Purpose**: Linux `procfs` wrapper implementation compiled with `//go:build libpathrs`, exposing a stable local API while delegating to `cyphar.com/go-pathrs/procfs`.
- **Important symbols/config**:
  - `type Handle struct { inner *procfs.Handle }`: façade around upstream handle.
  - `OpenProcRoot()` vs `OpenUnsafeProcRoot()`: safe-by-default `/proc` open with unsafe fallback path available explicitly.
  - `OpenThreadSelf`, `OpenSelf`, `OpenRoot`, `OpenPid`: scoped open helpers with security-sensitive semantics documented inline.
  - `ProcThreadSelfCloser = procfs.ThreadCloser`: caller must invoke closer after `OpenThreadSelf`.
  - `ProcSelfFdReadlink(*os.File)`: resolves real path via `/proc/thread-self/fd/<fd>`.
  - Uses `unix.O_PATH|unix.O_NOFOLLOW` on open operations to reduce traversal/symlink risk.
- **Dependencies**:
  - External: `cyphar.com/go-pathrs/procfs`, `golang.org/x/sys/unix`.
  - Stdlib: `os`, `strconv`.
- **Integration role**: One backend for the vendored `pathrs-lite/procfs` package; provides the same exported API as pure-Go backend, selected by build tags.
- **Risks**:
  - `OpenRoot`/`OpenUnsafeProcRoot` can expose dangerous global `/proc` surface if FD leaks (explicit CVE reference in comments).
  - `OpenThreadSelf` requires strict thread-affinity discipline; misuse across goroutines/after closer can cause correctness or safety bugs.
  - `ProcSelfFdReadlink` opens/closes proc handle per call; low risk functionally, but adds per-call overhead.
- **Study notes**:
  - Compare behavior parity with pure-Go file to confirm API invariants across backends.
  - Review upstream `go-pathrs/procfs` for exact guarantees around fallback and handle caching mentioned in comments.
  - Security posture is primarily API-contract driven; correctness depends on callers following lifetime and thread rules.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_purego.go`

- **Purpose**: Linux non-`libpathrs` implementation (`//go:build linux && !libpathrs`) that exposes the same public `procfs` API by forwarding to internal package logic.
- **Important symbols/config**:
  - `Handle` wrapper and all methods mirror the libpathrs variant exactly.
  - `ProcThreadSelfCloser = procfs.ProcThreadSelfCloser` alias from internal package.
  - Entry points: `OpenProcRoot`, `OpenUnsafeProcRoot`, `OpenThreadSelf`, `OpenSelf`, `OpenRoot`, `OpenPid`, `ProcSelfFdReadlink`.
  - Design note: file states this layer exists to avoid exposing internal symbols despite dependency-cycle constraints.
- **Dependencies**:
  - Internal: `github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs`.
  - Stdlib: `os`.
- **Integration role**: Default backend on Linux when `libpathrs` is not enabled; keeps external API stable while swapping implementation source.
- **Risks**:
  - Wrapper-only layer means behavioral/security bugs originate mostly in `internal/procfs`; this file can still hide drift if signatures remain same but semantics diverge.
  - Same caller risks as other backend: unsafe `/proc` handle leakage and thread-self lifecycle misuse.
- **Study notes**:
  - Treat this as API shim; prioritize auditing `internal/procfs` for substantive logic.
  - Ensure tests run under both build-tag modes to catch backend divergence.
  - The near-1:1 method surface with libpathrs file suggests intentional backend interchangeability; verify this contract in callers.

