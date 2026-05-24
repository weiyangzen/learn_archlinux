# Research: sources/base-system/util-linux/libmount/src/context_umount.c

Source group: `group-009263-a2c8b127b9ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/util-linux/libmount/src/.gitignore](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/libmount/src/.gitignore)
- **Purpose:** ignores generated `libmount.h` in source tree.
- **Important config:** single entry `libmount.h`, matching build logic that generates header into builddir.
- **Dependencies:** tied to Automake `nodist_*` header install flow.
- **Integration role:** prevents generated API header from being tracked as source.
- **Risks:** if generation path changes, ignore pattern can become stale.
- **Study notes:** read together with `Makemodule.am` `nodist_mountinc_HEADERS`.

### [sources/base-system/util-linux/libmount/src/Makemodule.am](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/libmount/src/Makemodule.am)
- **Purpose:** Automake module defining how `libmount` is built, linked, tested, installed, and uninstalled.
- **Important symbols/configuration:** `libmount_la_SOURCES`, `libmount_la_LIBADD`, `libmount_la_CFLAGS`, `libmount_la_LDFLAGS`, conditional blocks (`LINUX`, `HAVE_BTRFS`, `HAVE_CRYPTSETUP`, `USE_LIBMOUNT_UDEV_SUPPORT`, `BUILD_LIBMOUNT_TESTS`, `FUZZING_ENGINE`).
- **Dependencies:** internal libs (`libcommon.la`, `libblkid.la`), optional external libs (SELinux, cryptsetup/dlopen, systemd/sd-device, realtime, `-ldl`).
- **Integration role:** central build graph for core libmount sources plus unit tests/fuzz target; controls symbol version script use (`libmount.sym`).
- **Risks:** feature-matrix complexity can hide missing dependency/link issues; install hook rewrites SONAME symlink paths and can break if directory assumptions change.
- **Study notes:** trace conditionals first, then test targets; verify install/uninstall hooks in packaging scenarios.

### [sources/base-system/util-linux/libmount/src/btrfs.c](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/libmount/src/btrfs.c)
- **Purpose:** Linux/Btrfs helper to resolve default subvolume ID from a mounted Btrfs path.
- **Important symbols/configuration:** `btrfs_get_default_subvol_id()`, fallback definitions when `linux/btrfs.h` lacks needed structs/constants, `BTRFS_IOC_TREE_SEARCH`, return sentinel `UINT64_MAX`.
- **Dependencies:** Linux-only ioctl API, endian helpers (`leXX_to_cpu` via macros), libmount debug/logging.
- **Integration role:** supports mount logic that needs default-subvolume resolution.
- **Risks:** kernel UAPI compatibility drift; relies on specific tree search layout and `"default"` dir-item naming; returns sentinel for both “not found” and errors (caller must inspect `errno`).
- **Study notes:** follow ioctl key bounds setup and parsing of `btrfs_ioctl_search_header`/`btrfs_dir_item`.

### [sources/base-system/util-linux/libmount/src/cache.c](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/libmount/src/cache.c)
- **Purpose:** cache for canonicalized paths and TAG mappings (`LABEL`, `UUID`, etc.), with blkid/udev-backed discovery.
- **Important symbols/configuration:** `struct libmnt_cache`, `struct mnt_cache_entry`, flags (`MNT_CACHE_ISPATH`, `MNT_CACHE_ISTAG`, `MNT_CACHE_TAGREAD`), APIs like `mnt_resolve_path`, `mnt_resolve_tag`, `mnt_resolve_spec`, `mnt_cache_read_tags`.
- **Dependencies:** `libblkid`, optional `sd-device` (systemd), canonicalization utilities, loop device helpers.
- **Integration role:** shared accelerator/normalizer for table parsing, mount context source/target resolution, and filesystem type probing.
- **Risks:** stale cache data across dynamic device changes; ownership/refcount semantics are subtle (`key==value` optimization); not designed as a thread-safe concurrent cache.
- **Study notes:** understand dual tag-read path (udev first, blkid fallback) and cache short-circuit behavior (`is_device_cached`).

### [sources/base-system/util-linux/libmount/src/context.c](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/libmount/src/context.c)
- **Purpose:** core high-level mount context state machine and shared mount/umount infrastructure.
- **Important symbols/configuration:** lifecycle (`mnt_new_context`, `mnt_reset_context`, `mnt_free_context`), flag toggles (`MNT_FL_*` via `set_flag()` wrappers), table/cache accessors, namespace switching, template save/apply, fstab/mountinfo application, status/message APIs, child-process management for `-F`.
- **Dependencies:** internal FS/table/optlist/cache/lock/update/hook subsystems; namespace support (`setns`) when enabled.
- **Integration role:** base class-like layer consumed by `context_mount.c` and `context_umount.c`; holds all cross-phase state and policy.
- **Risks:** highly stateful ordering constraints (many asserts depend on prepare/merge stages); namespace-switch failure paths are critical; selective reset of flags can surprise callers.
- **Study notes:** map the operation pipeline: apply table -> merge flags/options -> prepare source/target/fstype/helper -> syscall/helper -> utab update -> excode.

### [sources/base-system/util-linux/libmount/src/context_mount.c](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/libmount/src/context_mount.c)
- **Purpose:** mount-operation implementation on top of `libmnt_context`.
- **Important symbols/configuration:** permission evaluation (`evaluate_permissions`), option normalization (`fix_optstr`), helper execution (`exec_helper`), execution pipeline (`mnt_context_prepare_mount`, `mnt_context_do_mount`, `mnt_context_mount`), retry logic (`EROFS` read-only fallback, EROFS-image loop fallback), excode mapper (`mnt_context_get_mount_excode`).
- **Dependencies:** kernel mount syscalls, helper binaries (`/sbin/mount.<type>`), optlist/maps, hooks.
- **Integration role:** translates context state into actual mount behavior including helper invocation and post-mount table updates.
- **Risks:** complex error semantics (`rc` vs syscall status vs helper status); permission logic differs for restricted/unrestricted modes; retries mutate context/options and must preserve consistency.
- **Study notes:** focus on `mnt_context_mount()` `again:` loop and termination conditions in `do_mount_by_types/pattern`.

### [sources/base-system/util-linux/libmount/src/context_umount.c](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/libmount/src/context_umount.c)
- **Purpose:** umount-operation implementation with lookup, permission checks, helper execution, and cleanup.
- **Important symbols/configuration:** mount lookup paths (`lookup_umount_fs_*`), permission policy (`evaluate_permissions`), restricted-mode safety (`UMOUNT_NOFOLLOW` handling), core unmount (`do_umount`), orchestration (`mnt_context_prepare_umount`, `mnt_context_do_umount`, `mnt_context_umount`), excode mapper.
- **Dependencies:** mountinfo/utab parsers, loopdev API, umount syscalls and flags.
- **Integration role:** counterpart to mount path; determines what to unmount, executes syscall/helper, updates userspace mount table, optionally detaches loop device.
- **Risks:** many fallback branches (target/source/loop-image ambiguity); permission decisions rely on agreement between mountinfo, fstab, and utab; fake/lazy/force/read-only-remount interactions are subtle.
- **Study notes:** trace fast path (`statfs`-based lookup) vs full mountinfo path, then restricted-mode checks.

### [sources/base-system/util-linux/libmount/src/fs.c](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/libmount/src/fs.c)
- **Purpose:** `struct libmnt_fs` data model and API for one filesystem entry (fstab/mountinfo/utab/swaps).
- **Important symbols/configuration:** lifecycle/refcount (`mnt_new_fs`, `mnt_unref_fs`, `mnt_reset_fs`), source/target/fstype/tag getters/setters, option split/merge (`vfs/fs/user`), match helpers (`mnt_fs_match_source/target`), copy helpers (`mnt_copy_fs`, `mnt_copy_mtab_fs`), statmount-aware getters.
- **Dependencies:** blkid tag parsing, option-string utilities, optional statmount integration.
- **Integration role:** canonical record type shared across table parsing, context preparation, permission checks, update logic, and debug output.
- **Risks:** memory ownership is dense (many strdup/realloc paths); lazy sync from optlist/statmount means getters may mutate internal cached strings; matching correctness depends on cache canonicalization.
- **Study notes:** study option synchronization (`sync_opts_from_optlist`) and distinction between `source`, `srcpath`, and `tag` semantics.

