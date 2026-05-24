# Research: sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go

Source group: `group-037103-0e2dc256dbf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go`

**Purpose**
Provides the Linux `/proc` safety API when built with `libpathrs` (`//go:build libpathrs`), wrapping `cyphar.com/go-pathrs/procfs` behind a stable local `procfs` package interface.

**Important symbols / configuration**
- `type Handle struct { inner *procfs.Handle }`: façade over upstream pathrs handle.
- `OpenProcRoot()`: prefers safer proc handle (subset=pid-capable pathrs behavior).
- `OpenUnsafeProcRoot()`: explicitly opens unmasked `/proc` (`procfs.UnmaskedProcRoot`).
- `OpenThreadSelf/OpenSelf/OpenRoot/OpenPid`: all open with `unix.O_PATH|unix.O_NOFOLLOW` in this backend.
- `ProcThreadSelfCloser = procfs.ThreadCloser`: caller must invoke closer for thread-pinned access.
- `ProcSelfFdReadlink(*os.File)`: opens proc handle, resolves `fd/<n>` via `proc.Readlink(procfs.ProcThreadSelf, fdPath)`.

**Dependencies**
- External: `cyphar.com/go-pathrs/procfs`, `golang.org/x/sys/unix`, stdlib `os`, `strconv`.
- Security-sensitive flag usage depends on `unix` constants.

**Integration role**
Acts as one of two backend implementations (selected by build tags) so higher layers can call the same procfs API regardless of whether libpathrs is linked.

**Risks**
- `OpenUnsafeProcRoot` is dangerous if fd leaks into container contexts.
- `OpenRoot` intentionally bypasses subset=pid constraints; higher attack surface (CVE-2024-21626 class).
- `OpenThreadSelf` requires strict lifecycle/thread discipline; misuse can cause wrong-thread behavior.
- Build-time backend changes behavior details; tests should cover both tag paths.

**Study notes**
- Key distinction vs pure-Go file: this variant injects open flags at callsites and directly uses upstream pathrs types/options.
- `ProcSelfFdReadlink` is intentionally best-effort on close (`nolint:errcheck`) since readlink result is primary outcome.

---

## FILE: `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_purego.go`

**Purpose**
Linux-only non-libpathrs implementation (`//go:build linux && !libpathrs`) that exposes the same public API but delegates to vendored internal implementation `pathrs-lite/internal/procfs`.

**Important symbols / configuration**
- Same exported surface as libpathrs file: `Handle`, `OpenProcRoot`, `OpenUnsafeProcRoot`, `OpenThreadSelf`, `OpenSelf`, `OpenRoot`, `OpenPid`, `ProcSelfFdReadlink`.
- `ProcThreadSelfCloser = procfs.ProcThreadSelfCloser`.
- All methods are thin pass-throughs; open-flag/security mechanics are handled in internal package rather than here.

**Dependencies**
- Internal: `github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs`.
- Stdlib: `os`.

**Integration role**
Provides ABI/API parity with the libpathrs backend so callers remain backend-agnostic; this is the fallback/default path for Linux builds without `libpathrs`.

**Risks**
- Security properties are opaque at this layer; reviewers must inspect `internal/procfs` for actual open flags and fallback behavior.
- Same operational hazards still apply conceptually (`OpenUnsafeProcRoot`, `OpenRoot`, thread-self closer discipline).
- Divergence risk between backend implementations if one side evolves and wrappers stop being semantically equivalent.

**Study notes**
- This file is primarily an adapter to avoid dependency-cycle/export leakage from `internal/procfs`.
- Good audit approach: diff exported method contracts here against `procfs_libpathrs.go` and then validate semantic equivalence in internal implementation.

