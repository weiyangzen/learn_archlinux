# Research: sources/base-system/systemd/src/basic/xattr-util.c

Source group: `group-008588-2626eee2d819`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/basic/virt.c`

**Purpose**
- Central runtime detection for virtualization/container context in `systemd` basic layer.
- Exposes detection logic used by `detect_vm()`, `detect_container()`, `detect_virtualization()`, plus helpers for userns/chroot and CPU feature flags.

**Important symbols / configuration**
- VM detection pipeline: `detect_vm_dmi()` → `detect_vm_uml()` → `detect_vm_xen()`/`detect_vm_xen_dom0()` → `detect_vm_cpuid()` → `detect_vm_hypervisor()` → `detect_vm_device_tree()` → `detect_vm_zvm()`.
- Container detection pipeline: WSL/OpenVZ/proot/env+files/pidns heuristics in `detect_container()`.
- Thread-local caches:
  - `static thread_local Virtualization cached_found` in `detect_vm()` and `detect_container()`.
- Architecture-gated logic:
  - CPUID: x86 only.
  - Device-tree checks: arm/aarch64/powerpc/riscv.
  - z/VM check: s390 only.
- String mappings:
  - `container_table[]` + `container_from_string()`.
  - `virtualization_table[]` + `virtualization_to_string()`.

**Dependencies**
- Heavy use of internal basic helpers: file reads (`read_one_line_file`, `read_full_virtual_file`), proc/sysfs parsing, namespace checks (`namespace_is_init`), env parsing, string helpers, logging.
- External interfaces: `/proc/*`, `/sys/*`, DMI/SMBIOS, CPUID intrinsics, namespace semantics from kernel.

**Integration role**
- Provides a single normalization layer from many low-level host/container signals to `Virtualization` enum values.
- `detect_virtualization()` prioritizes container result over VM result, which affects higher-level systemd behavior in constrained environments.
- `has_cpu_with_flag()` reuses CPUID decoding tables for feature gating elsewhere.

**Risks / edge cases**
- Heuristic ambiguity is intentional but can misclassify novel platforms (unknown signatures fall back to `VM_OTHER`/`CONTAINER_OTHER`).
- Result caching is thread-local and not dynamically refreshed; environment changes post-start aren’t re-evaluated per thread.
- Access/permission limitations (DMI, proc environ) can force fallback assumptions (notably EC2 behavior).
- Detection order is critical; regressions can occur if reordered (e.g., Hyper-V enlightenments vs real hypervisor identity, Xen Dom0 nested cases).

**Study notes**
- Read comments around ordering in `detect_vm()`; they encode key policy decisions.
- EC2 and GCE branches are special-case logic worth tracing carefully.
- Container detection combines explicit markers and namespace fallback; this mixed strategy is deliberate robustness.

---

## `sources/base-system/systemd/src/basic/virt.h`

**Purpose**
- Public/basic interface for virtualization detection and related namespace/chroot helpers.

**Important symbols / configuration**
- `Virtualization` enum partitions:
  - VM range: `VIRTUALIZATION_VM_FIRST.._LAST`.
  - Container range: `VIRTUALIZATION_CONTAINER_FIRST.._LAST`.
- Error-embedding design:
  - `_VIRTUALIZATION_INVALID = -EINVAL`
  - `_VIRTUALIZATION_ERRNO_MAX = -ERRNO_MAX`
- Type predicates:
  - `VIRTUALIZATION_IS_VM()`
  - `VIRTUALIZATION_IS_CONTAINER()`
- API surface:
  - `detect_vm()`, `detect_container()`, `detect_virtualization()`
  - `running_in_userns()`, `running_in_chroot()`
  - `has_cpu_with_flag()`
  - string table lookup declaration.

**Dependencies**
- `basic-forward.h` for base types/macros and errno constants.

**Integration role**
- Stable contract between `virt.c` and consumers across systemd codebase.
- Enum ordering underpins range checks and string-table indexing; consumers rely on this layout.

**Risks / edge cases**
- Reordering enum values can silently break range predicates and table mappings.
- Because detection functions may return negative errno-like values, callers must treat return type as either enum or error code carefully.

**Study notes**
- Any extension should preserve contiguous VM/container ranges and update string tables in `virt.c`.

---

## `sources/base-system/systemd/src/basic/xattr-util.c`

**Purpose**
- Unified wrappers for extended attribute operations across path/fd modes, with safe allocation/parsing helpers and compatibility fallbacks.
- Also implements creation-time (`crtime`) emulation/interoperability using xattrs + `statx`.

**Important symbols / configuration**
- Thread-local syscall capability cache: `static thread_local bool have_xattrat = true;`.
- Core normalizer: `normalize_and_maybe_pin_inode()`:
  - Normalizes empty path.
  - Adds `AT_EMPTY_PATH` semantics.
  - Pins inode via `openat(..., O_PATH)` when both fd+path are supplied.
  - Handles O_PATH fallback via `/proc/self/fd`.
- Read helpers:
  - `getxattr_at_malloc()`, `getxattr_at_bool()`, `getxattr_at_strv()`.
  - `listxattr_at_malloc()`.
- Write/remove helpers:
  - `xsetxattr_full()` with no-op optimization when value unchanged.
  - `xsetxattr_strv()`, `xremovexattr()`.
  - Uses `setxattrat()/removexattrat()` when available, falls back on classic APIs on `-ENOSYS`.
- Crtime logic:
  - `getcrtime_at()` picks older of `statx(STATX_BTIME)` and `user.crtime_usec`.
  - `fd_setcrtime()` writes little-endian `user.crtime_usec`.
- Classification helpers: `xattr_is_acl()`, `xattr_is_selinux()`.

**Dependencies**
- Kernel xattr syscalls and libc xattr APIs (`getxattr/lgetxattr/fgetxattr`, etc.).
- Internal helpers for fd type checks, parsing booleans, NULSTR parsing, statx wrapper, endian/time utilities.

**Integration role**
- Provides safer, higher-level xattr primitives used by subsystems that need fd/path flexibility, race-resistant behavior, and better error handling.
- Bridges old/new kernel behavior (`*xattrat` availability; btime vs legacy xattr-based creation time).

**Risks / edge cases**
- TOCTOU/race mitigation is best-effort; loops cap retries (`n_attempts=7`) and can return `-EBUSY` under contention.
- NUL-handling is strict: embedded NUL rejected when caller omits size (`-EBADMSG`), which is correct but can surprise naive callers.
- `have_xattrat` is thread-local; different threads may independently probe syscall support.
- `/proc/self/fd` path fallback assumes procfs availability and expected semantics.

**Study notes**
- `normalize_and_maybe_pin_inode()` is the key to understanding AT-style behavior consistency.
- The “skip write if unchanged” optimization in `xsetxattr_full()` is important for timestamp stability.
- Crtime path reflects compatibility policy, not just API availability.

---

## `sources/base-system/systemd/src/basic/xattr-util.h`

**Purpose**
- Header for xattr utility API; exposes core functions and convenience inline wrappers mirroring `getxattr/lgetxattr/fgetxattr` and list/set variants.

**Important symbols / configuration**
- Main APIs:
  - `getxattr_at_malloc`, `getxattr_at_bool`, `getxattr_at_strv`
  - `listxattr_at_malloc`
  - `xsetxattr_full`, `xsetxattr`, `xsetxattr_strv`
  - `xremovexattr`
  - `fd_setcrtime`, `getcrtime_at`, `fd_getcrtime`
  - `xattr_is_acl`, `xattr_is_selinux`
- Inline wrappers encode default `AT_FDCWD` + `AT_SYMLINK_FOLLOW`/`AT_EMPTY_PATH` combinations.

**Dependencies**
- `basic-forward.h` for exported basic types (`usec_t`, etc.).

**Integration role**
- Canonical entry point for consumers; centralizes consistent calling conventions for fd/path/flags behavior.

**Risks / edge cases**
- Wrapper defaults imply symlink-following unless using `l*` variants; misuse can target unintended inode.
- Callers must respect ownership/format contracts (`malloc`d buffers, optional size, NULSTR formats for `strv`).

**Study notes**
- Prefer `_at_` forms in new code for explicit fd/path semantics.
- Use `*_strv` only for NUL-separated xattr payloads, not arbitrary blobs.

