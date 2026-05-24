# Research: sources/virtualization-containers/buildah/internal/open/open_unsupported.go

Source group: `group-027270-e18ac05a3740`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/internal/open/open.go`
- **Purpose**: Public wrapper `InChroot(...)` for a single open request executed via the lower-level `inChroot(...)` subprocess flow.
- **Important symbols/config**:
  - `InChroot(root, wd, path, mode, perm)` builds a `requests` payload with one `request`.
  - Validates `len(results.Open) == 1`; otherwise hard-fails with formatted error.
  - Returns triple: `(fd int, errno syscall.Errno, err error)`.
- **Dependencies**: local types (`requests`, `request`, `results`) and `inChroot` transport; stdlib `errors`, `fmt`, `syscall`.
- **Integration role**: Thin adapter used by callers that need one fd + errno extraction without handling bulk request structures.
- **Risks**:
  - Error stitching depends on child-populated `Err`/`Errno`; malformed child response can surface as generic errors.
  - Returns `fd` from result even when error exists; caller must honor `err/errno`.
- **Study notes**: This is API ergonomics only; real security/namespace behavior is in `open_unix.go`.

---

### `sources/virtualization-containers/buildah/internal/open/open_linux.go`
- **Purpose**: Linux-only helper to bind-mount a directory referenced by an existing fd onto a target path.
- **Important symbols/config**:
  - `bindFdToPathCommand = "buildah-bind-fd-to-path"` registered in `init()` through `reexec.Register`.
  - `BindFdToPath(fd, targetPath)`:
    - wraps incoming fd via `os.NewFile`,
    - launches reexec child,
    - passes fd via `cmd.ExtraFiles` (child sees it as fd `3`),
    - sends `targetPath` JSON over pipe stdin.
  - Child `bindFdToPathMain()` performs `unix.Fchdir(3)` then `unix.Mount(".", targetPath, "bind", unix.MS_BIND, "")`.
- **Dependencies**: `go.podman.io/storage/pkg/reexec`, `golang.org/x/sys/unix`, `logrus`, stdlib JSON/pipe/process utilities.
- **Integration role**: Converts a “directory capability” (fd) into a filesystem-visible mountpoint for downstream code that needs path-based access.
- **Risks**:
  - Requires mount privileges (`CAP_SYS_ADMIN` typically); failures are environment-sensitive.
  - `trimmedOutput` concatenates stdout+stderr without delimiter.
  - Always closes passed fd; callers must not reuse it.
- **Study notes**: Reexec isolates privileged syscalls in a short-lived child and avoids fd path races.

---

### `sources/virtualization-containers/buildah/internal/open/open_linux_test.go`
- **Purpose**: Verifies `BindFdToPath` by bind-mounting one temp dir onto another and reading test file through mounted path.
- **Important symbols/config**:
  - Opens source dir fd with `unix.Open(..., unix.O_DIRECTORY, 0)`.
  - Calls `BindFdToPath(uintptr(fd), second)`.
  - Cleanup uses `unix.Unmount(second, unix.MNT_DETACH)`.
- **Dependencies**: `testing`, `testify/require`, `unix`, filesystem helpers.
- **Integration role**: Behavioral regression test for fd->bind-mount path mechanics.
- **Risks**:
  - Requires environment permitting mounts; may fail in restricted CI/containers.
  - No explicit root/privilege guards in test itself.
- **Study notes**: Good end-to-end check of child reexec + mount semantics, not just unit logic.

---

### `sources/virtualization-containers/buildah/internal/open/open_test.go`
- **Purpose**: Tests subprocess chroot/open pipeline and the `InChroot` wrapper.
- **Important symbols/config**:
  - `TestMain` calls `reexec.Init()` to dispatch registered child entrypoints.
  - `TestOpenInChroot` builds temp layout with same relative filename under host root and future chroot root.
  - Exercises:
    - direct `inChroot` without `Root`,
    - direct `inChroot` with `Root`,
    - wrapper `InChroot` success/failure paths.
- **Dependencies**: `reexec`, `unix`, `testify/require`, stdlib fs/io.
- **Integration role**: Confirms fd passing + chroot path resolution behavior across parent/child boundary.
- **Risks**:
  - `chroot` generally needs elevated privilege; test reliability depends on runtime permissions.
  - In last failure branch, `f.Close()` is called after `fd == -1` (and `f` references previous file), which is logically questionable test hygiene.
  - Third wrapper assertion compares `secondContents` with previously read `contents` without re-reading from the new `f`.
- **Study notes**: Tests validate transport pattern but include minor assertion/handle-management issues that could mask regressions.

---

### `sources/virtualization-containers/buildah/internal/open/open_types.go`
- **Purpose**: Shared request/response schema between parent and reexec child.
- **Important symbols/config**:
  - `request`: `Path`, `Mode`, `Perms`.
  - `requests`: optional `Root`, `Wd`, plus `Open []request`.
  - `result`: `Fd uintptr`, `Err string`, `Errno syscall.Errno`.
  - `results`: top-level `Err` and per-open `Open []result`.
- **Dependencies**: `syscall` for errno typing.
- **Integration role**: JSON-serializable contract over unix socket + SCM_RIGHTS fd side-channel.
- **Risks**:
  - `Fd` in JSON is not authoritative on parent side; must be replaced from received rights data.
  - Error signaling split across `Err` and `Errno`, requiring careful caller handling.
- **Study notes**: Central protocol definition; any field changes must stay in lockstep across parent/child codepaths.

---

### `sources/virtualization-containers/buildah/internal/open/open_unix.go`
- **Purpose**: Core unix implementation for “open in (optional) chroot and return live fds” via reexec and unix socket fd passing.
- **Important symbols/config**:
  - Build tag: `linux || freebsd || darwin`.
  - `inChrootCommand = "buildah-open-in-chroot"` registered in `init()`.
  - Parent `inChroot(requests)`:
    - creates socketpair,
    - spawns reexec child with one socket end in `ExtraFiles`,
    - JSON-encodes request,
    - receives in-band JSON + OOB SCM_RIGHTS fds via `Recvmsg`,
    - maps received fds back onto successful `result.Open[i]`.
  - Child `inChrootMain()`:
    - decodes request from fd `3`,
    - optional `Chdir(root)` + `Chroot(root)` + `Chdir("/")`,
    - optional `Chdir(wd)`,
    - executes `unix.Open` for each request,
    - sends `results` JSON plus rights (`unix.UnixRights(fds...)`) via `Sendmsg`.
- **Dependencies**: `reexec`, `golang.org/x/sys/unix`, stdlib JSON/syscall/error/process primitives.
- **Integration role**: Security/containment boundary and fd-capability transport layer used by higher-level Buildah operations.
- **Risks**:
  - Privilege-sensitive operations (`chroot`, raw opens under changed root).
  - Fixed 64 KiB buffers for in-band/OOB data may cap batched request/result sizes.
  - Parent does not explicitly close surplus received fds if more fds than successful result slots are present.
  - Error fallback path uses JSON `Encode` over same socket; protocol mixing must remain strictly consistent.
- **Study notes**: Key pattern is “metadata in JSON, capabilities via SCM_RIGHTS”; understanding fd index mapping is essential for debugging.

---

### `sources/virtualization-containers/buildah/internal/open/open_unsupported.go`
- **Purpose**: Non-unix fallback implementation.
- **Important symbols/config**:
  - Build tag: `!linux && !freebsd && !darwin`.
  - `inChroot` returns `results{Err: "open-in-chroot not available on this platform"}`.
- **Dependencies**: local `requests/results` types only.
- **Integration role**: Compile-time portability shim so callers get deterministic runtime error on unsupported OSes.
- **Risks**:
  - Feature silently unavailable unless callers inspect `results.Err`/wrapper error propagation.
- **Study notes**: Confirms platform gating is explicit and centralized at this file boundary.

