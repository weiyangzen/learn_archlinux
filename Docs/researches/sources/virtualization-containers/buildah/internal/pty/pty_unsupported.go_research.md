# Research: sources/virtualization-containers/buildah/internal/pty/pty_unsupported.go

Source group: `group-027273-d0f79b85e0cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/internal/pty/pty_posix.go` (FreeBSD + cgo)

**Purpose**
- FreeBSD implementation of `GetPtyDescriptors()` using POSIX PTY APIs via cgo.

**Important symbols/config**
- Build tag: `//go:build freebsd && cgo`
- Helpers:
  - `openpt()` -> `posix_openpt(O_RDWR)` + `grantpt`
  - `ptsname(fd)` -> slave PTY path lookup
  - `unlockpt(fd)` -> unlock slave side
- Public API: `GetPtyDescriptors() (controlFd, ptyFd int, err error)`

**Dependencies**
- cgo C calls: `posix_openpt`, `grantpt`, `ptsname`, `unlockpt`
- Go: `golang.org/x/sys/unix` (`unix.Open`), `github.com/sirupsen/logrus`

**Integration role**
- Provides platform-specific backend for the internal `pty` package while keeping a uniform API for callers elsewhere in Buildah.

**Risks**
- Error paths do not close already-opened descriptors (`controlFd` leak risk on later failure).
- Uses cgo (toolchain/runtime complexity vs pure-Go path).
- `logrus.Errorf` in low-level helper may duplicate/log at unwanted layers.

**Study notes**
- Compare descriptor lifecycle with Linux implementation; verify caller closes both fds.
- Confirm behavior of cgo errno handling across these C APIs in FreeBSD runtime/tests.

---

### `sources/virtualization-containers/buildah/internal/pty/pty_ptmx.go` (Linux)

**Purpose**
- Linux implementation of `GetPtyDescriptors()` using `/dev/ptmx` + ioctls, avoiding cgo.

**Important symbols/config**
- Build tag: `//go:build linux`
- Main flow:
  1. `unix.Open("/dev/ptmx", O_RDWR, 0o600)` -> master/control fd
  2. `ioctl(TIOCSPTLCK)` with `locked := 0` -> unlock slave
  3. `ioctl(TIOCGPTPEER)` -> open slave directly (preferred)
  4. Fallback for old kernels (`EINVAL`/`ENOTTY`): `TIOCGPTN` + open `/dev/pts/<n>`
- Public API: same `GetPtyDescriptors()` signature.

**Dependencies**
- `golang.org/x/sys/unix` for open/ioctl/syscall constants
- `syscall.Errno`, `unsafe.Pointer`, `fmt`, `os`

**Integration role**
- Primary container-host path on Linux; optimized for compatibility across newer and older kernels.

**Risks**
- Error paths can leak `controlFd` (and potentially other fds) because no cleanup before return.
- Uses raw `unix.Syscall` + `unsafe`, which is correct but brittle if constants/ABI assumptions drift.
- Fallback path assumes `/dev/pts/<n>` namespace/permissions are usable in current environment.

**Study notes**
- Good compatibility pattern: `TIOCGPTPEER` first, `TIOCGPTN` fallback.
- Worth auditing all returns for `Close` hygiene to prevent fd accumulation under repeated failures.

---

### `sources/virtualization-containers/buildah/internal/pty/pty_unsupported.go` (Other platforms)

**Purpose**
- Stub for unsupported OS/build combinations.

**Important symbols/config**
- Build tag: `//go:build !linux && !(freebsd && cgo)`
- `GetPtyDescriptors()` always returns `(-1, -1, error)`.

**Dependencies**
- Standard library `errors`.

**Integration role**
- Ensures package compiles everywhere while clearly signaling runtime unavailability.

**Risks**
- Callers must handle this error path explicitly; otherwise features that assume PTY support will fail at runtime.

**Study notes**
- This file is the API contract guardrail for non-supported targets; useful when mapping platform support matrix.

