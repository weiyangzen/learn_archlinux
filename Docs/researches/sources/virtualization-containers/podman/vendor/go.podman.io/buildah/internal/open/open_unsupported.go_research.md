# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/open/open_unsupported.go

Source group: `group-035572-6f0008b4331e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/open/open.go`
- **Purpose**: Public wrapper `InChroot(...)` to open a single path after optional chroot + cwd change, returning `(fd, errno, err)`.
- **Important symbols/config**:
  - `InChroot(root, wd, path string, mode int, perm uint32)`
  - Builds a `requests` payload with one `request`, calls internal `inChroot`.
  - Validates exactly one result entry (`len(results.Open) == 1`).
  - Error shaping: wraps syscall errno with `%w` when present.
- **Dependencies**: `errors`, `fmt`, `syscall`; internal structs from `open_types.go`; backend impl from `inChroot(...)`.
- **Integration role**: Stable API surface for callers that need a file descriptor opened in a constrained filesystem view.
- **Risks**:
  - If backend returns mismatched result count, immediate failure.
  - Caller must manage returned fd lifecycle; leaks possible if not closed.
  - Dual error channel (`errno` + `err`) can be misused by callers.
- **Study notes**:
  - This file is intentionally thin; behavior is mostly in platform-specific `inChroot`.
  - Check call sites for whether they key off `errno`, `err`, or both.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/open/open_linux.go`
- **Purpose**: Linux-only helper to bind-mount an already-open directory fd onto a target path via reexec child.
- **Important symbols/config**:
  - `bindFdToPathCommand = "buildah-bind-fd-to-path"` registered in `init()`.
  - `BindFdToPath(fd uintptr, targetPath string) error`
  - Child entrypoint `bindFdToPathMain()`: reads JSON `targetPath`, `Fchdir(3)`, then `Mount(".", targetPath, "bind", unix.MS_BIND, "")`.
  - Parent passes fd via `cmd.ExtraFiles` (fd becomes `3` in child).
- **Dependencies**: `go.podman.io/storage/pkg/reexec`, `golang.org/x/sys/unix`, `logrus`, JSON + pipes.
- **Integration role**: Bridges fd-based directory handles into path-based mount points needed by other filesystem/mount workflows.
- **Risks**:
  - Requires mount privileges/capabilities; failures surface at runtime.
  - Assumes child fd numbering (`3`) remains consistent with `ExtraFiles` usage.
  - `trimmedOutput := stdout + stderr` concatenates streams without separator; diagnostics may be hard to parse.
  - Function always closes the incoming fd; caller must not reuse it afterward.
- **Study notes**:
  - Reexec pattern avoids doing sensitive mount steps in the original process path.
  - Worth checking where unmount responsibility is enforced after success.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/open/open_types.go`
- **Purpose**: Shared wire/data model for parent-child IPC in `open` package.
- **Important symbols/config**:
  - Request side: `request{Path, Mode, Perms}`, `requests{Root, Wd, Open []request}`.
  - Response side: `result{Fd uintptr, Err string, Errno syscall.Errno}`, `results{Err string, Open []result}`.
- **Dependencies**: `syscall` for `Errno`.
- **Integration role**: Canonical schema serialized/deserialized over JSON (with ancillary fd passing).
- **Risks**:
  - `Fd` in JSON is not authoritative when descriptors are SCM_RIGHTS-transferred; must be patched on receive.
  - String error fields lose typed error context except separate `Errno`.
- **Study notes**:
  - Top-level `results.Err` indicates protocol/system failure; per-entry `result.Err` indicates per-open failure.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/open/open_unix.go`
- **Purpose**: Unix backend for `inChroot` using reexec + Unix socketpair + SCM_RIGHTS fd passing.
- **Important symbols/config**:
  - Build tag: `linux || freebsd || darwin`.
  - `inChrootCommand = "buildah-open-in-chroot"` registered in `init()`.
  - Parent `inChroot(requests)`:
    - `unix.Socketpair(...)`, spawn reexec child with child socket in `ExtraFiles`.
    - JSON-encodes requests, shutdown write side, `Recvmsg` for in-band JSON + OOB rights.
    - Parses SCM control messages, maps received fds onto successful `result.Open` entries.
  - Child `inChrootMain()`:
    - Decodes request from fd `3`.
    - Optional `Chdir(root)` + `Chroot(root)` + `Chdir("/")`, then optional `Chdir(wd)`.
    - Runs `unix.Open` per request, captures `Err` and `Errno`, sends results + rights via `Sendmsg`.
- **Dependencies**: `reexec`, `golang.org/x/sys/unix`, `syscall`, JSON, `os`.
- **Integration role**: Core mechanism enabling safe-ish path resolution inside alternate root while returning usable fds to parent.
- **Risks**:
  - Fixed buffers (`65536` for in-band and OOB) can truncate under larger payload/fd counts.
  - Child open fds are sent out; parent must close on all error/normal paths to avoid leaks.
  - Security-sensitive sequence (`chroot`, cwd changes, opens) depends on process privileges and correct inputs.
  - No explicit timeout/wait handling around child process completion in parent path.
- **Study notes**:
  - Distinguish transport-level errors (`results.Err`) from per-open errors.
  - Mapping logic (`j` index over `receivedFds`) is critical consistency point.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/open/open_unsupported.go`
- **Purpose**: Fallback backend for non-`linux/freebsd/darwin` platforms.
- **Important symbols/config**:
  - Build tag: `!linux && !freebsd && !darwin`.
  - `inChroot(...)` always returns `results{Err: "open-in-chroot not available on this platform"}`.
- **Dependencies**: none beyond local types.
- **Integration role**: Keeps package compilable cross-platform with explicit runtime unavailability message.
- **Risks**:
  - Callers not checking `results.Err` (or wrapper error) may mis-handle unsupported platforms.
- **Study notes**:
  - Platform behavior is explicit and deterministic; useful for test expectations on unsupported OSes.

