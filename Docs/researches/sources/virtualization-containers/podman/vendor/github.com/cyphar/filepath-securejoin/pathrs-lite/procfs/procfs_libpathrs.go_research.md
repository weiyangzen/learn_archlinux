# Research: sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go

Source group: `group-035209-fe042a71b72a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go`

**Purpose**
- Linux `procfs` API surface for `pathrs-lite` when built with `libpathrs` (`//go:build libpathrs`).
- Wraps `cyphar.com/go-pathrs/procfs` behind a stable local `procfs.Handle` interface.

**Important symbols / configuration**
- Build tag: `libpathrs` selects this implementation.
- `type Handle struct { inner *procfs.Handle }`: wrapper used by callers.
- `OpenProcRoot()`: opens safer `/proc` handle (prefers `subset=pid` behavior via upstream library, with fallback handled upstream).
- `OpenUnsafeProcRoot()`: explicitly opens unmasked `/proc` (`procfs.UnmaskedProcRoot`).
- `OpenThreadSelf/OpenSelf/OpenRoot/OpenPid`: scoped open helpers; this variant passes `unix.O_PATH|unix.O_NOFOLLOW` explicitly.
- `ProcThreadSelfCloser` alias: caller must run returned closer after `OpenThreadSelf`.
- `ProcSelfFdReadlink(*os.File)`: resolves `/proc/thread-self/fd/<n>` using `proc.Readlink(...)`.

**Dependencies**
- External: `cyphar.com/go-pathrs/procfs`, `golang.org/x/sys/unix`.
- Stdlib: `os`, `strconv`.

**Integration role**
- Acts as the lib-backed backend for all higher-level safe `/proc` operations in vendored `filepath-securejoin/pathrs-lite`.
- Preserves same public API shape as pure-Go backend, enabling build-time backend swap.

**Risks**
- `OpenUnsafeProcRoot` and `OpenRoot` can increase exposure to fd-leak/known-fd attacks (explicitly documented, references CVE-2024-21626 class).
- `OpenThreadSelf` is thread-affine; misusing returned file across goroutines or after closer call is unsafe.
- `ProcSelfFdReadlink` opens proc handle per call; close errors are intentionally ignored.

**Study notes**
- Key design: safe-by-default root opener, with explicit escape hatch for unmasked `/proc`.
- Security posture is largely enforced by open flags (`O_PATH`, `O_NOFOLLOW`) and restricted path entry points.
- Compare with pure-Go file to confirm API parity and backend-only behavior differences.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_purego.go`

**Purpose**
- Linux fallback implementation when `libpathrs` is not enabled (`//go:build linux && !libpathrs`).
- Re-exports a clean public API while delegating to internal package `.../pathrs-lite/internal/procfs`.

**Important symbols / configuration**
- Build tags: active on Linux without `libpathrs`.
- `type Handle struct { inner *procfs.Handle }`: same wrapper pattern as lib-backed variant.
- Methods/functions mirror libpathrs file exactly (`OpenProcRoot`, `OpenUnsafeProcRoot`, `OpenThreadSelf`, `OpenSelf`, `OpenRoot`, `OpenPid`, `ProcSelfFdReadlink`), but defer all behavior to internal implementation.
- Comment notes intentional facade to hide internal exported items created for dependency-cycle reasons.

**Dependencies**
- Internal: `github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs`.
- Stdlib: `os`.

**Integration role**
- Drop-in backend equivalent to libpathrs variant, ensuring callers use one stable API regardless of backend.
- Keeps backend-specific logic centralized in `internal/procfs` while public package remains thin.

**Risks**
- Same operational/security caveats as API docs: unsafe root handle leakage, `OpenRoot` broader attack surface, thread-specific misuse for `OpenThreadSelf`.
- Because behavior is delegated, auditing security semantics requires reviewing `internal/procfs` implementation too.

**Study notes**
- This file is primarily an adapter layer; almost no local logic.
- Main research value is build-selection behavior and API contract consistency across backends.
- For deeper analysis, next hop is `internal/procfs` where open flags, fallbacks, and thread pinning mechanics are implemented.

