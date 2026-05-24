# Research: sources/virtualization-containers/crun/contrib/seccomp-notify-plugin-rust/src/seccompwatcher.rs

Source group: `group-029448-c1cb3bd89e58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [mknod.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/crun/contrib/seccomp-notify-plugin-rust/src/mknod.rs)

**Purpose**
- Implements seccomp-notify handling for `mknod`/`mknodat` by allowing a tightly scoped subset of character devices.
- Instead of creating device nodes directly, it creates a target file in the container mount namespace and bind-mounts an allowed host device onto it.

**Important symbols / configuration**
- `ALLOWED_DEVICES`: hardcoded allowlist of 5 device nodes (`/dev/null`, `zero`, `full`, `random`, `urandom`) with `(major, minor)`.
- `handle_mknod_request` / `handle_mknodat_request`: syscall-specific entrypoints mapping argument positions.
- `handle_mknod_internal(...)`: core validation + fork/wait orchestration.
- `do_mount_in_mountns(...)`: joins target task namespaces (`user`, `mnt`), `fchdir`s to target cwd/dirfd, creates destination path, performs bind mount.
- Return contract: `EPERM` is translated to “handled with continue” by callers, other errors bubble up.

**Dependencies**
- `nc` crate types/functions: `seccomp_notif_t`, capability structs, syscall numbers, `capget`.
- `libc`: `fork`, `wait4`, `setns`, `mount`, `open/close`, signal mask ops, constants.
- `/proc/<pid>/mem`, `/proc/<pid>/cwd`, `/proc/<pid>/fd/*`, `/proc/<pid>/ns/*` for cross-process inspection/namespace entry.

**Integration role**
- Serves as policy+execution backend for the plugin dispatcher in `seccompwatcher.rs`.
- Expected behavior: when request is allowed, plugin returns success; when denied by policy (`EPERM`), higher layer can still continue syscall flow according to seccomp-notify semantics.

**Risks / edge cases**
- Device number parsing uses 8-bit major/minor extraction (`>>8 & 0xFF`, `&0xFF`), which may not match full Linux `dev_t` encoding for larger values.
- Reads pathname from `/proc/<pid>/mem` using `PATH_MAX` buffer; malformed/non-NUL-terminated data becomes `EINVAL`.
- Heavy `unsafe` + FFI/process control path; correctness relies on strict kernel/libc behavior.
- Child uses `libc::exit(errno)` style status passing; only low 8 bits survive wait status extraction.

**Study notes**
- This is a “deny-by-default + allowlist + capability check (`CAP_MKNOD`)” design.
- The actual effect is mount-based substitution of known-safe device files, not arbitrary node creation.
- Namespace transitions intentionally happen in child process to isolate side effects.

---

## [seccompwatcher.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/crun/contrib/seccomp-notify-plugin-rust/src/seccompwatcher.rs)

**Purpose**
- Exposes the Rust seccomp-notify plugin ABI expected by crun (`start/stop/version/handle_request`).
- Dispatches incoming syscall notifications to registered Rust handlers.

**Important symbols / configuration**
- `RunOciSeccompNotifyHandleRet`: plugin handling mode enum mapped to C integer codes.
- `SyscallHandler = fn(&mut seccomp_notif_t) -> Result<bool, Errno>`.
- `run_oci_seccomp_notify_start(...)`: validates config struct size; installs handlers for `SYS_MKNOD` and `SYS_MKNODAT`.
- `run_oci_seccomp_notify_handle_request(...)`: lookup by syscall number, invoke handler, populate `seccomp_notif_resp_t` (`id`, `val`, `error`) and handled mode.
- `run_oci_seccomp_notify_stop(...)`: frees handler map allocated in `start`.

**Dependencies**
- `nc` crate for seccomp structs/constants (`SYS_MKNOD`, `SYS_MKNODAT`).
- `libc` for `EINVAL` and C-compatible types.
- Internal module dependency on `mknod`.

**Integration role**
- Acts as the plugin entrypoint layer between crun’s C runtime and Rust policy logic.
- Keeps syscall-specific logic modular by storing function pointers in a `HashMap`.

**Risks / edge cases**
- FFI pointer handling is fully `unsafe`; ABI/type mismatches can cause UB.
- `opaque` pointer typing differs across exported functions (`*mut c_void` vs `*mut *mut c_void`), so correctness depends on caller-side contract being exactly aligned.
- No synchronization primitives; assumes callback access pattern is safe from concurrent mutation.

**Study notes**
- Dispatch design is minimal and extensible: add a syscall by inserting another handler in `start`.
- Error protocol: handler returns `Err(errno)` -> response carries negative errno; handled mode controls seccomp-notify continuation behavior.

