# Research: sources/base-system/systemd/src/include/override/signal.h

Source group: `group-008665-078ea144022f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/include/override/fcntl.h`
- **Purpose**: Compatibility override for `<fcntl.h>` to expose newer flags/constants and an `openat2()` entry point on older glibc.
- **Important symbols/config**:
  - Backfilled macros: `F_DUPFD_QUERY`, `F_SEAL_EXEC`, `AT_HANDLE_FID`, `AT_HANDLE_MNT_ID_UNIQUE`, `FD_NSFS_ROOT`.
  - Declares `openat2_shim(...)` and remaps `openat2` to shim via macro.
  - Includes `<linux/openat2.h>` to ensure `struct open_how` exists.
- **Dependencies**: libc `<fcntl.h>`, kernel UAPI header `<linux/openat2.h>`, C `size_t`.
- **Integration role**: Lets callers use modern open/FD features unconditionally while runtime behavior is delegated to shim logic.
- **Risks**:
  - Macro remap (`#define openat2 openat2_shim`) can affect symbol expectations/debugging.
  - Backfilled numeric constants must stay aligned with upstream kernel/glibc values.
  - `AT_HANDLE_FID` aliasing to `AT_REMOVEDIR` is compatibility-driven and can be semantically surprising.
- **Study notes**: Locate `openat2_shim` implementation and verify fallback behavior (`ENOSYS` vs syscall path), plus any feature probing/caching.

### `sources/base-system/systemd/src/include/override/sched.h`
- **Purpose**: Scheduler/process API compatibility layer across glibc and kernel-version gaps.
- **Important symbols/config**:
  - Pre-includes `<linux/sched.h>` and `<linux/sched/types.h>` before `<sched.h>` to avoid header conflicts and ensure `struct sched_attr`.
  - Backfilled/validated constants: `CLONE_NEWTIME`, `PF_KTHREAD`, `TASK_COMM_LEN`, `SCHED_EXT` with `static_assert` when available.
  - IA64 special case: declares `__clone2(...)`, sets `HAVE_CLONE 0`; otherwise `HAVE_CLONE 1`.
  - Declares `sched_setattr_shim(...)` and remaps `sched_setattr`.
- **Dependencies**: glibc `<sched.h>`, kernel UAPI sched headers, `assert.h`, architecture macro `__ia64__`.
- **Integration role**: Provides a single compile-time surface for task cloning/scheduling features independent of libc age/arch quirks.
- **Risks**:
  - Include-order sensitivity is critical; wrong order can break builds.
  - Constant drift across libc/kernel would break assumptions (partly guarded by `static_assert`).
  - Macro remap of `sched_setattr` can hide direct libc symbol usage.
- **Study notes**: Audit all `HAVE_CLONE` callsites and IA64 handling paths; inspect `sched_setattr_shim` for syscall fallback and error normalization.

### `sources/base-system/systemd/src/include/override/signal.h`
- **Purpose**: Signal ABI compatibility for missing siginfo/signo-related constants and thread-targeted real-time signaling syscall wrapper.
- **Important symbols/config**:
  - Backfilled macros: `SEGV_CPERR`, `SI_DETHREAD`, `TRAP_PERF`, `SYS_SECCOMP`, `SYS_USER_DISPATCH`.
  - Declares `rt_tgsigqueueinfo_shim(...)` and remaps `rt_tgsigqueueinfo`.
- **Dependencies**: libc `<signal.h>`, types `pid_t` and `siginfo_t`.
- **Integration role**: Enables uniform use of newer signal reason codes and syscall-like API across libc versions.
- **Risks**:
  - Numeric mismatch would misclassify signal causes.
  - Macro replacement of `rt_tgsigqueueinfo` may complicate tracing to libc vs syscall shim path.
- **Study notes**: Verify shim behavior for permission/error semantics and whether feature detection is compile-time or runtime.

### `sources/base-system/systemd/src/include/override/spawn.h`
- **Purpose**: Compatibility wrapper for new glibc spawn extensions (`pidfd_spawn`, cgroup spawn attrs).
- **Important symbols/config**:
  - Declares/remaps:
    - `pidfd_spawn_shim` -> `pidfd_spawn`
    - `posix_spawnattr_setcgroup_np_shim` -> `posix_spawnattr_setcgroup_np`
  - Backfills `POSIX_SPAWN_SETCGROUP` flag if missing.
  - Comment states runtime `ENOSYS` behavior when libc symbols are unavailable.
- **Dependencies**: libc `<spawn.h>`, POSIX spawn types.
- **Integration role**: Allows callers to use advanced spawn features without compile-time libc gating; shim centralizes fallback policy.
- **Risks**:
  - Callers may assume support if compile succeeds; runtime `ENOSYS` must be handled correctly.
  - Non-portable `_np` interface implies libc-specific behavior expectations.
- **Study notes**: Identify callsites and confirm they gracefully degrade when shim returns `ENOSYS` (especially service manager/process launcher flows).

### `sources/base-system/systemd/src/include/override/unistd.h`
- **Purpose**: Provides a shimmed `pivot_root()` declaration for environments where libc may not expose it consistently.
- **Important symbols/config**:
  - Declares `pivot_root_shim(const char*, const char*)`.
  - Macro remap `pivot_root` -> `pivot_root_shim`.
- **Dependencies**: libc `<unistd.h>`.
- **Integration role**: Normalizes root-pivot invocation for namespace/container/initramfs-style operations via a controlled wrapper.
- **Risks**:
  - Macro interposition may mask direct syscall/libc behavior differences.
  - Correct privilege/namespace error handling depends entirely on shim implementation.
- **Study notes**: Inspect shim for syscall number usage, errno mapping, and any capability/namespace precondition checks.

