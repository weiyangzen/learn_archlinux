# Research: sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go

Source group: `group-033281-f7e7baf608f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go`

- **Purpose**
  - Linux `procfs` facade compiled when `//go:build libpathrs` is enabled.
  - Exposes a stable local API (`Handle`, `Open*`, `ProcSelfFdReadlink`) backed by external `cyphar.com/go-pathrs/procfs`.

- **Important symbols / configuration**
  - Build tag: `libpathrs` selects this implementation.
  - `type Handle struct { inner *procfs.Handle }`: wrapper boundary.
  - `OpenProcRoot()` prefers safer `/proc` handle; `OpenUnsafeProcRoot()` explicitly opens unmasked `/proc`.
  - `OpenThreadSelf/OpenSelf/OpenRoot/OpenPid` all use `unix.O_PATH|unix.O_NOFOLLOW` for safer descriptor opens.
  - `ProcSelfFdReadlink(*os.File)` resolves a file’s real target via `/proc/thread-self/fd/<n>` using `Readlink`.

- **Dependencies**
  - `cyphar.com/go-pathrs/procfs` (core implementation).
  - `golang.org/x/sys/unix` (open flags).
  - stdlib: `os`, `strconv`.

- **Integration role**
  - Acts as the `libpathrs` backend for `pathrs-lite/procfs`, keeping caller-facing API consistent with pure-Go build.
  - Security-sensitive helper layer for container/runtime code needing procfs access without naive path traversal/FD-follow behavior.

- **Risks**
  - `OpenUnsafeProcRoot` and especially `OpenRoot` can expose broad `/proc` surface; comments explicitly tie this to CVE-style FD leak attack classes.
  - `OpenThreadSelf` requires correct closer usage (thread pin/unpin lifecycle); misuse can cause thread-affinity bugs.
  - Returning `*os.File` means descriptor lifetime/leak hygiene remains caller responsibility.

- **Study notes**
  - Main value is policy + flags + API shape; most behavior is delegated to external `go-pathrs`.
  - Compare with pure-Go file to understand exact backend swap via build tags.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_purego.go`

- **Purpose**
  - Linux `procfs` facade compiled when `//go:build linux && !libpathrs`.
  - Provides the same exported API as `libpathrs` variant, but delegates to in-repo `internal/procfs` implementation.

- **Important symbols / configuration**
  - Build tags: `linux && !libpathrs` (default Linux fallback without libpathrs backend).
  - `type ProcThreadSelfCloser = procfs.ProcThreadSelfCloser` and `Handle{ inner *procfs.Handle }`.
  - `OpenProcRoot`, `OpenUnsafeProcRoot`, `OpenThreadSelf`, `OpenSelf`, `OpenRoot`, `OpenPid`, `ProcSelfFdReadlink` are thin forwarding wrappers.

- **Dependencies**
  - `github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs`.
  - stdlib `os`.

- **Integration role**
  - Maintains API compatibility across build modes while hiding internal symbols and avoiding dependency-cycle leakage.
  - Lets upstream callers use one package contract regardless of backend (`libpathrs` vs pure-Go).

- **Risks**
  - Security properties depend on `internal/procfs` correctness; this file itself adds little logic.
  - Same operational risks documented in comments remain: unsafe root handles, fd leaks, thread-self handle misuse.

- **Study notes**
  - This file is intentionally minimal; real semantics/security checks live in `internal/procfs`.
  - Useful as an API-map/reference for tracing where each exported call lands in pure-Go mode.

