# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go

Source group: `group-037285-be97812ae1bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_libpathrs.go`

**Purpose**
- Linux `procfs` public wrapper compiled with `//go:build libpathrs`.
- Exposes a safe-ish `/proc` handle API backed by external module `cyphar.com/go-pathrs/procfs`.

**Important symbols / configuration**
- Build tag: `libpathrs` selects this implementation.
- `type Handle struct { inner *procfs.Handle }`: thin adapter around upstream handle.
- `OpenProcRoot()`: prefers safer proc root (subset behavior delegated to upstream).
- `OpenUnsafeProcRoot()`: explicitly unmasked `/proc` access.
- `OpenThreadSelf/OpenSelf/OpenRoot/OpenPid`: all force `unix.O_PATH|unix.O_NOFOLLOW` when opening.
- `ProcSelfFdReadlink(f *os.File)`: resolves `/proc/thread-self/fd/<fd>` target via `Readlink`.

**Dependencies**
- `cyphar.com/go-pathrs/procfs` (core behavior and safety semantics).
- `golang.org/x/sys/unix` (open flags).
- stdlib `os`, `strconv`.

**Integration role**
- One branch of dual implementation (`libpathrs` vs pure-Go) under same package API.
- Lets vendored callers use consistent `procfs.Handle` methods regardless of backend.

**Risks**
- `OpenRoot` remains high-risk by design (global `/proc`, CVE-2024-21626 class exposure if fd leaks).
- `OpenUnsafeProcRoot` must be tightly scoped; lingering descriptors increase attack surface.
- `OpenThreadSelf` lifecycle correctness depends on caller invoking returned closer and not cross-thread reuse.
- Safety depends heavily on external `go-pathrs` behavior/version.

**Study notes**
- Review how upstream `procfs.Open()` chooses subset=pid and fallback logic.
- Confirm all call sites close `Handle` and thread-self closers.
- Track where `OpenRoot` is used; these are priority audit points for fd leak and container boundary issues.

---

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/procfs/procfs_purego.go`

**Purpose**
- Linux `procfs` public wrapper compiled with `//go:build linux && !libpathrs`.
- Provides same exported API as `libpathrs` variant, backed by internal package.

**Important symbols / configuration**
- Build tag: active when `libpathrs` is not enabled.
- `type Handle struct { inner *internal/procfs.Handle }`.
- Public methods mirror libpathrs file exactly (`OpenProcRoot`, `OpenUnsafeProcRoot`, `OpenThreadSelf`, `OpenSelf`, `OpenRoot`, `OpenPid`, `ProcSelfFdReadlink`), but delegate entirely to internal implementation.
- `ProcThreadSelfCloser` is re-exported alias from internal package.

**Dependencies**
- `github.com/cyphar/filepath-securejoin/pathrs-lite/internal/procfs`.
- stdlib `os`.

**Integration role**
- Compatibility layer hiding internal symbols and avoiding dependency-cycle leakage.
- Ensures callers see stable package-level API independent of backend choice.

**Risks**
- Security and correctness rely on internal `procfs` implementation, not visible here.
- API parity risk: future drift between this wrapper and `libpathrs` variant could cause behavior inconsistencies.
- Same conceptual `OpenRoot`/unsafe handle leak risks apply through delegated methods.

**Study notes**
- Compare internal `procfs` semantics with `go-pathrs` backend for parity (especially thread locking, fallback to unsafe root, and open flags).
- Add/verify tests that run under both build configurations to catch drift.
- Audit comments around thread-specific usage; misuse is easy in goroutine-heavy code.

