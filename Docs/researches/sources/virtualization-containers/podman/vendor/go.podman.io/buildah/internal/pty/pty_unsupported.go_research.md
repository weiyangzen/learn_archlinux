# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/pty/pty_unsupported.go

Source group: `group-035575-b0f2aaaf46b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/pty/pty_posix.go`

- **Purpose**: FreeBSD+cgo PTY allocator. Creates PTY master/control FD and corresponding slave FD using POSIX libc calls.
- **Important symbols/config**:
  - Build tag: `//go:build freebsd && cgo`
  - Helpers: `openpt()`, `ptsname(fd)`, `unlockpt(fd)`
  - Public API: `GetPtyDescriptors() (controlFd, ptyFd, error)`
- **Dependencies**:
  - cgo C calls: `posix_openpt`, `grantpt`, `unlockpt`, `ptsname`
  - Go packages: `golang.org/x/sys/unix` for opening slave device, `github.com/sirupsen/logrus` for error logging.
- **Integration role**:
  - Platform-specific implementation behind shared `pty.GetPtyDescriptors()` API used by higher-level terminal/container exec flows.
- **Risks / caveats**:
  - Error paths do not close already-opened FDs, so failures after `openpt()` can leak descriptors unless caller/process cleanup handles it.
  - Uses logging inside low-level helper; can duplicate/compete with higher-level error handling.
  - cgo dependency increases build/runtime surface compared with pure-Go paths.
- **Study notes**:
  - Sequence matches PTY lifecycle: open master -> `grantpt`/`unlockpt` -> resolve slave path -> open slave.
  - Returned slave path is string-based (`ptsname`) rather than ioctl peer FD retrieval.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/pty/pty_ptmx.go`

- **Purpose**: Linux PTY allocator without cgo, using `/dev/ptmx` and ioctls.
- **Important symbols/config**:
  - Build tag: `//go:build linux`
  - Public API: `GetPtyDescriptors()`
  - Ioctls/constants: `TIOCSPTLCK` (unlock), `TIOCGPTPEER` (get slave FD directly), fallback `TIOCGPTN` (get PTY number).
- **Dependencies**:
  - `golang.org/x/sys/unix` for open/syscall/ioctl helpers.
  - `syscall.Errno` checks for fallback gating on `EINVAL`/`ENOTTY`.
  - `unsafe.Pointer` for ioctl argument passing.
- **Integration role**:
  - Primary Linux implementation for same cross-file API; likely the common path in container runtime usage.
- **Risks / caveats**:
  - Manual syscall handling is sensitive to kernel behavior and errno interpretation.
  - Error paths can leak `controlFd` if later steps fail.
  - Fallback opens `/dev/pts/<n>` by path, which assumes expected `devpts` layout/permissions.
- **Study notes**:
  - Prefers modern `TIOCGPTPEER` (race-resistant FD return) and degrades gracefully for older kernels.
  - Explicit `O_NOCTTY` on slave open avoids accidental controlling-terminal assignment.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/pty/pty_unsupported.go`

- **Purpose**: Stub for unsupported platforms.
- **Important symbols/config**:
  - Build tag: `//go:build !linux && !(freebsd && cgo)`
  - `GetPtyDescriptors()` returns `(-1, -1, error)` with fixed message.
- **Dependencies**:
  - Standard library only: `errors`.
- **Integration role**:
  - Preserves API availability across all builds while making unsupported status explicit.
- **Risks / caveats**:
  - Callers must handle this error path; otherwise PTY-required features fail at runtime.
- **Study notes**:
  - Build-tag partitioning across files is mutually exclusive and cleanly defines platform capability boundaries.

