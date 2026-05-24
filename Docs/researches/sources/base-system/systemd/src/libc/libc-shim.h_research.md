# Research: sources/base-system/systemd/src/libc/libc-shim.h

Source group: `group-008684-9f2586d821df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/libc/bpf.c`
- **Purpose:** Provides `bpf_shim(...)` wrapper for `bpf(2)`.
- **Important symbols/config:** `DEFINE_SYSCALL_SHIM(bpf, int, int cmd, union bpf_attr *attr, size_t size)`.
- **Dependencies:** `<sys/bpf.h>`, `libc-shim.h`.
- **Integration role:** Lets systemd call libc `bpf` if exported, otherwise direct `syscall(__NR_bpf, ...)`.
- **Risks:** Kernel/libc/header skew around `union bpf_attr`; syscall fallback behavior differs by kernel support (`ENOSYS`).
- **Study notes:** Good minimal example of syscall-backed shim.

### FILE: `sources/base-system/systemd/src/libc/epoll.c`
- **Purpose:** Wraps `epoll_pwait2`, a libc helper-style API.
- **Important symbols/config:** `DEFINE_LIBC_ERRNO_SHIM(epoll_pwait2, ...)`.
- **Dependencies:** `<sys/epoll.h>`, `libc-shim.h`.
- **Integration role:** Calls libc symbol if present; if absent returns `-1` and sets `errno=ENOSYS`.
- **Risks:** No syscall fallback path here; behavior depends entirely on libc availability.
- **Study notes:** Distinguishes errno-style libc shim from direct-syscall shim.

### FILE: `sources/base-system/systemd/src/libc/fcntl.c`
- **Purpose:** Adds `openat2_shim`.
- **Important symbols/config:** `DEFINE_SYSCALL_SHIM(openat2, int, ... struct open_how *how, size_t usize)`.
- **Dependencies:** `<fcntl.h>`, `libc-shim.h`.
- **Integration role:** Enables use of `openat2` across libc versions.
- **Risks:** Struct layout/versioning (`open_how`) and flags compatibility.
- **Study notes:** Common pattern for newer syscalls that may be absent in older libc.

### FILE: `sources/base-system/systemd/src/libc/ioprio.c`
- **Purpose:** Exposes shimmed `ioprio_get` and `ioprio_set`.
- **Important symbols/config:** Two `DEFINE_SYSCALL_SHIM` invocations.
- **Dependencies:** `<sys/ioprio.h>`, `libc-shim.h`.
- **Integration role:** Stable access to I/O priority syscalls via libc-or-syscall dispatch.
- **Risks:** Privilege/capability requirements handled at runtime; possible `EPERM`/`EINVAL`.
- **Study notes:** Straightforward multi-wrapper file.

### FILE: `sources/base-system/systemd/src/libc/kcmp.c`
- **Purpose:** Provides `kcmp_shim`.
- **Important symbols/config:** `DEFINE_SYSCALL_SHIM(kcmp, int, pid_t pid1, pid_t pid2, int type, unsigned long idx1, unsigned long idx2)`.
- **Dependencies:** `<sys/kcmp.h>`, `libc-shim.h`.
- **Integration role:** Supports process resource comparison syscall without hard libc dependency.
- **Risks:** Kernel feature gating; may be blocked by security policy.
- **Study notes:** Indices/`type` semantics are kernel-defined and sensitive to misuse.

### FILE: `sources/base-system/systemd/src/libc/kexec.c`
- **Purpose:** Conditional shim for `kexec_file_load`.
- **Important symbols/config:** `#ifdef __NR_kexec_file_load` guards `DEFINE_SYSCALL_SHIM`.
- **Dependencies:** `<sys/kexec.h>`, `libc-shim.h`.
- **Integration role:** Compiles wrapper only when syscall number is known at build time.
- **Risks:** Build-time header environment controls symbol presence; runtime may still deny operation.
- **Study notes:** Good example of compile-time syscall-number gating.

### FILE: `sources/base-system/systemd/src/libc/keyctl.c`
- **Purpose:** Shims for key management syscalls (`keyctl`, `add_key`, `request_key`).
- **Important symbols/config:** One `long` return (`keyctl`) plus `key_serial_t` returns.
- **Dependencies:** `<sys/keyctl.h>`, `libc-shim.h`.
- **Integration role:** Unifies access to keyring APIs across libc variants.
- **Risks:** Security policy/capabilities heavily affect behavior; argument typing uses `unsigned long` slots.
- **Study notes:** Mixed signatures show macro flexibility.

### FILE: `sources/base-system/systemd/src/libc/libc-shim.h`
- **Purpose:** Core macro framework implementing runtime libc-symbol probing with syscall/libc fallbacks.
- **Important symbols/config:**
  - Argument-pair plumbing: `_SHIM_PAIRS`, `_SHIM_DECL`, `_SHIM_NAME` (supports up to 8 pairs).
  - Wrappers: `DEFINE_SYSCALL_SHIM`, `DEFINE_LIBC_SHIM`, `DEFINE_LIBC_ERRNO_SHIM`.
  - Constructor-time `dlsym(RTLD_DEFAULT, #func)` cache + memory clobber barrier.
- **Dependencies:** `<dlfcn.h>`, `<errno.h>`, `<sys/syscall.h>`, `<unistd.h>`.
- **Integration role:** Shared implementation used by all files in this directory.
- **Risks:**
  - Vararg macro limit (8 params) is hard-coded.
  - Depends on constructor execution model and symbol interposition assumptions.
  - Subtle compiler/LTO behavior mitigated by explicit asm barrier (documented glibc tail-call issue).
- **Study notes:** This is the key file; comments explain correctness constraints and why helper extraction is avoided.

### FILE: `sources/base-system/systemd/src/libc/mempolicy.c`
- **Purpose:** Shims `set_mempolicy` and `get_mempolicy`.
- **Important symbols/config:** Two `DEFINE_SYSCALL_SHIM` entries with nodemask/maxnode arguments.
- **Dependencies:** `<sys/mempolicy.h>`, `libc-shim.h`.
- **Integration role:** NUMA policy syscalls via unified shim layer.
- **Risks:** Nodemask sizing/`maxnode` correctness; kernel config may lack NUMA policy features.
- **Study notes:** Error handling comes from syscall semantics, not custom logic.

### FILE: `sources/base-system/systemd/src/libc/meson.build`
- **Purpose:** Build-system registration for libc wrapper sources.
- **Important symbols/config:**
  - `libc_wrapper_sources` list (includes all wrapper `.c` files and `subdir('musl')`).
  - Adds sources to main build: `sources += libc_wrapper_sources`.
  - Creates static lib: `libc_wrapper_static = static_library('c-wrapper', ...)`.
  - `c_args : ['-fvisibility=default']`, `build_by_default : false`.
- **Dependencies:** Meson build graph, `system_includes`, `userspace` dependency.
- **Integration role:** Ensures wrappers are available both in core sources and as optional static archive.
- **Risks:** Source list drift can silently omit wrappers; visibility choice affects symbol export behavior.
- **Study notes:** Central inventory file for this directory.

### FILE: `sources/base-system/systemd/src/libc/mount.c`
- **Purpose:** Shims modern mount API functions.
- **Important symbols/config:** Wrappers for `fsopen`, `fsmount`, `move_mount`, `fsconfig`, `open_tree`, `mount_setattr`, `open_tree_attr`.
- **Dependencies:** `<sys/mount.h>`, `libc-shim.h`.
- **Integration role:** Abstracts libc/kernel rollout differences for new mount interfaces.
- **Risks:** API churn across kernel/libc versions; struct/flag compatibility (`mount_attr`, command enums).
- **Study notes:** Highest concentration of new VFS syscalls in this module.

### FILE: `sources/base-system/systemd/src/libc/pidfd.c`
- **Purpose:** Shims `pidfd_open` and `pidfd_send_signal`.
- **Important symbols/config:** Two syscall shims with `pid_t`/`siginfo_t*`.
- **Dependencies:** `<sys/pidfd.h>`, `libc-shim.h`.
- **Integration role:** Enables pidfd-based process control even with older libc.
- **Risks:** Kernel support/version dependency; signal permission checks remain runtime concern.
- **Study notes:** Important for race-resistant process management.

### FILE: `sources/base-system/systemd/src/libc/quota.c`
- **Purpose:** Provides `quotactl_fd_shim`.
- **Important symbols/config:** `DEFINE_SYSCALL_SHIM(quotactl_fd, int, int fd, int cmd, int id, void *addr)`.
- **Dependencies:** `<sys/quota.h>`, `libc-shim.h`.
- **Integration role:** Access to fd-based quota control API.
- **Risks:** Filesystem/quota feature support varies; command encoding correctness critical.
- **Study notes:** Single-function wrapper, easy trace point for quota feature detection failures.

### FILE: `sources/base-system/systemd/src/libc/sched.c`
- **Purpose:** Shim for `sched_setattr`.
- **Important symbols/config:** `DEFINE_SYSCALL_SHIM(sched_setattr, int, pid_t pid, struct sched_attr *attr, unsigned flags)`.
- **Dependencies:** `<sched.h>`, `libc-shim.h`.
- **Integration role:** Exposes advanced scheduler attribute API uniformly.
- **Risks:** `struct sched_attr` ABI/version fields must match kernel expectations.
- **Study notes:** Another new-kernel API bridged for portability.

### FILE: `sources/base-system/systemd/src/libc/signal.c`
- **Purpose:** Shim for `rt_tgsigqueueinfo`.
- **Important symbols/config:** Wrapper takes target tgid/tid, signal number, `siginfo_t*`.
- **Dependencies:** `<signal.h>`, `libc-shim.h`.
- **Integration role:** Thread-targeted queued signal syscall access.
- **Risks:** Privilege and process relationship constraints; malformed `siginfo_t` usage can fail.
- **Study notes:** Niche but important for fine-grained signal delivery paths.

### FILE: `sources/base-system/systemd/src/libc/spawn.c`
- **Purpose:** Wraps libc-only spawn extensions.
- **Important symbols/config:**
  - `DEFINE_LIBC_SHIM(pidfd_spawn, int, ...)`
  - `DEFINE_LIBC_SHIM(posix_spawnattr_setcgroup_np, int, ...)`
- **Dependencies:** `<spawn.h>`, `libc-shim.h`.
- **Integration role:** Uses libc helper when available; otherwise returns positive `ENOSYS` (not `errno` + `-1`).
- **Risks:** Callers must handle posix_spawn-style error convention correctly.
- **Study notes:** Semantics differ from errno-style wrappers; easy integration pitfall.

### FILE: `sources/base-system/systemd/src/libc/stat.c`
- **Purpose:** Shim for `fchmodat2`.
- **Important symbols/config:** `DEFINE_SYSCALL_SHIM(fchmodat2, int, int dirfd, const char *path, mode_t mode, int flags)`.
- **Dependencies:** `<sys/stat.h>`, `libc-shim.h`.
- **Integration role:** Newer chmod-at variant support across libc versions.
- **Risks:** Flag semantics are kernel-version dependent.
- **Study notes:** Small wrapper, typical syscall fallback behavior.

### FILE: `sources/base-system/systemd/src/libc/unistd.c`
- **Purpose:** Shim for `pivot_root`.
- **Important symbols/config:** `DEFINE_SYSCALL_SHIM(pivot_root, int, const char *new_root, const char *put_old)`.
- **Dependencies:** `libc-shim.h` (no extra include needed here).
- **Integration role:** Maintains direct access to root pivot syscall.
- **Risks:** Requires privileges and strict mount topology preconditions.
- **Study notes:** Minimal wrapper around historically older but privileged syscall.

### FILE: `sources/base-system/systemd/src/libc/xattr.c`
- **Purpose:** Shims `setxattrat` and `removexattrat`.
- **Important symbols/config:** Two syscall shims using path-at style arguments and `struct xattr_args*`.
- **Dependencies:** `<sys/xattr.h>`, `libc-shim.h`.
- **Integration role:** Adds newer xattr-at interfaces independent of libc export timing.
- **Risks:** Header/kernel feature lag; `xattr_args` structure compatibility required.
- **Study notes:** Complements other `*at` modernization wrappers for path-resolution control.

