# Research: sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go

Source group: `group-028844-9347ed8066b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go`

**Purpose**
- Linux `procfs` safety wrapper variant compiled with `//go:build libpathrs`.
- Exposes a stable local API while delegating implementation to external `cyphar.com/go-pathrs/procfs`.

**Important symbols / configuration**
- Build tag: `libpathrs` selects this backend.
- `type Handle struct { inner *procfs.Handle }`: façade over upstream handle.
- `OpenProcRoot()`: prefers safer `/proc` access (subset=pid if available), with fallback behavior handled by upstream.
- `OpenUnsafeProcRoot()`: explicit unmasked `/proc` via `procfs.UnmaskedProcRoot`.
- `OpenThreadSelf`, `OpenSelf`, `OpenRoot`, `OpenPid`: open scoped proc paths with `unix.O_PATH|unix.O_NOFOLLOW`.
- `ProcSelfFdReadlink(*os.File)`: resolves `/proc/thread-self/fd/<fd>` via upstream `Readlink`.

**Dependencies**
- Stdlib: `os`, `strconv`.
- External: `cyphar.com/go-pathrs/procfs`, `golang.org/x/sys/unix`.

**Integration role**
- Backend implementation for the public `pathrs-lite/procfs` API when `libpathrs` is enabled.
- Keeps call sites independent of backend choice by matching method surface with pure-Go variant.

**Risks**
- `OpenRoot` and `OpenUnsafeProcRoot` are explicitly higher risk (fd leak / container escape attack surface, CVE-2024-21626 class).
- `OpenThreadSelf` requires strict closer usage and thread ownership discipline.
- Safety properties depend on upstream `go-pathrs` behavior and kernel procfs semantics.

**Study notes**
- Compare semantics against `internal/procfs` backend for parity guarantees.
- Track where `OpenRoot` is used in higher layers; these are likely security-sensitive call sites.
- `O_NOFOLLOW` + `O_PATH` is central to link-traversal and capability-minimizing behavior.

---

### `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_purego.go`

**Purpose**
- Linux pure-Go wrapper variant compiled with `//go:build linux && !libpathrs`.
- Re-exports safe procfs operations from internal package without exposing internal-only details.

**Important symbols / configuration**
- Build tag: default Linux path when `libpathrs` is not set.
- `type Handle struct { inner *internal/procfs.Handle }`.
- API mirrors libpathrs file: `OpenProcRoot`, `OpenUnsafeProcRoot`, `OpenThreadSelf`, `OpenSelf`, `OpenRoot`, `OpenPid`, `ProcSelfFdReadlink`.
- Delegation is direct to `github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs`.

**Dependencies**
- Stdlib: `os`.
- Internal: `pathrs-lite/internal/procfs`.

**Integration role**
- Default backend for vendored containerd build on Linux unless `libpathrs` is enabled.
- Preserves identical public surface across backends, reducing conditional logic in consumers.

**Risks**
- Same operational risks as libpathrs variant for unsafe/root proc access and thread-affine handles.
- Additional maintenance risk: API/behavior drift between this wrapper and libpathrs wrapper if not tested together.

**Study notes**
- This file is mostly an API shim; real behavior/security logic is in `internal/procfs`.
- For deeper review, focus next on `internal/procfs` open/readlink implementations and thread-locking mechanics.
- Verify backend parity with tests that run both build modes (`libpathrs` on/off).

