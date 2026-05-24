# Research: sources/base-system/util-linux/libmount/src/hook_mount_legacy.c

Source group: `group-009264-60ca185f43f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/libmount/src/fs_statmount.c`
- **Purpose:** Adds `statmount()`-backed lazy metadata fetching for `libmnt_fs` objects, with optional shared fetch state (`libmnt_statmnt`) to reduce allocations and control fetch masks.
- **Important symbols/config:** `mnt_new_statmnt/mnt_ref_statmnt/mnt_unref_statmnt`, `mnt_statmnt_set_mask`, `mnt_statmnt_disable_fetching`, `mnt_fs_refer_statmnt`, `mnt_fs_fetch_statmount`; gated by `HAVE_STATMOUNT_API`.
- **Dependencies:** Kernel-facing `ul_statmount()`, `has_statmount()`, mount option builders (`mnt_optstr_append_option`), string unmangling (`unmangle`), and FS setters (`mnt_fs_set_*`).
- **Integration role:** Fills missing `libmnt_fs` fields (IDs, root/target/source/fstype/options/namespace/devno) and marks data as kernel-sourced (`MNT_FS_KERNEL`), coordinating with table/listmount/monitor paths that rely on mount IDs.
- **Risks & study notes:** Manual refcounting and shared buffer reuse require lifecycle discipline; `fs->stmnt_done |= mask` even on failure can suppress retries for partial failures; temporary fetch-disable avoids recursion from getter-triggered statmount calls.

### `sources/base-system/util-linux/libmount/src/fuzz.c`
- **Purpose:** libFuzzer entrypoint for mountinfo parser robustness.
- **Important symbols/config:** `LLVMFuzzerTestOneInput`, 128KiB input cap, `mnt_table_parse_stream(tb, f, "mountinfo")`.
- **Dependencies:** `fmemopen`, `mnt_new_table`, `mnt_table_enable_comments`, `mnt_unref_table`; fatal helpers `err_oom/err`.
- **Integration role:** Exercises parser and comment handling through public table APIs.
- **Risks & study notes:** Hard-aborts on allocation/`fmemopen` failures (fine for fuzz infra, not library behavior); only mountinfo path is covered.

### `sources/base-system/util-linux/libmount/src/hook_idmap.c`
- **Purpose:** Implements `X-mount.idmap=` by creating/using a user namespace and applying ID-mapped mount attributes.
- **Important symbols/config:** `hookset_idmap`, `hook_prepare_options`, `hook_mount_post`, `get_userns_fd_from_idmap`, `map_ids`; enabled only with `HAVE_MOUNTFD_API && HAVE_LINUX_MOUNT_H`.
- **Dependencies:** `unshare(CLONE_NEWUSER)`, `/proc/<pid>/{u,g}id_map`, `open_tree`, `mount_setattr(MOUNT_ATTR_IDMAP)`, `move_mount`, libmount hook framework.
- **Integration role:** Prep stage parses option and allocates namespace FD; post-mount stage reattaches an ID-mapped tree (or reuses tree FD from `__mount` hookset).
- **Risks & study notes:** Fork/socket handshake and procfs writes are fragile under permission/LSM constraints; map buffer limited to 4KiB per kernel rules; error surface intentionally collapsed to mount-option/idmap errors for user-facing flow.

### `sources/base-system/util-linux/libmount/src/hook_loopdev.c`
- **Purpose:** Auto/explicit loop device setup and cleanup for regular-file mounts.
- **Important symbols/config:** `hookset_loopdev`, `is_loopdev_required`, `setup_loopdev`, `hook_cleanup_loopdev`; supports `loop=`, `offset=`, `sizelimit=`, `X-mount.noloop`.
- **Dependencies:** loopdev subsystem (`loopcxt_*`, `loopdev_detach`), blkid FS knowledge, namespace switching helpers, Linux version checks (autoclear behavior).
- **Integration role:** PREP_SOURCE may rewrite FS source to `/dev/loopX`, adjust options (e.g., remove redundant `loop=`), and install post hook to close/delete on failure.
- **Risks & study notes:** Race handling for stolen/autocleared loop devices is present but complex; overlap detection prevents corruption; readonly mismatch handling mutates options (`MS_RDONLY`) late.

### `sources/base-system/util-linux/libmount/src/hook_mkdir.c`
- **Purpose:** Implements `X-mount.mkdir[=mode]` target creation.
- **Important symbols/config:** `hookset_mkdir`, `is_mkdir_required`, `hook_prepare_target`.
- **Dependencies:** option list lookup, `ul_mkdir_p`, target path resolution cache.
- **Integration role:** PREP_TARGET creates mountpoint before mount and may canonicalize/reset target path.
- **Risks & study notes:** Disabled for restricted/suid mode (`-EPERM`); mode parsing accepts quoted octal and returns mount-option errors on invalid format.

### `sources/base-system/util-linux/libmount/src/hook_mount.c`
- **Purpose:** Primary new mount API pipeline (`fsopen/fsconfig/fsmount/open_tree/mount_setattr/move_mount`), including remount and propagation paths.
- **Important symbols/config:** `hookset_mount`, `hook_prepare`, `init_sysapi`, `hook_create_mount`, `hook_reconfigure_mount`, `hook_set_vfsflags`, `hook_attach_target`; compiled with `USE_LIBMOUNT_MOUNTFD_SUPPORT`.
- **Dependencies:** kernel mount-FD syscalls, `libmnt_sysapi` hookset-global state, option-to-attr translation (`mnt_optlist_get_attrs`), Linux version probes.
- **Integration role:** Registers stage-specific hooks dynamically; coordinates with other hooksets via shared `cxt->force_clone`, `api->fd_tree`, `api->subdir`.
- **Risks & study notes:** Many fallbacks and partial-kernel-support branches (`ENOSYS` returns recoverable `1` to allow legacy hookset); btrfs+SELinux forced legacy path; lifecycle of shared fds/subdir must remain synchronized with `hook_subdir` and `hook_idmap`.

### `sources/base-system/util-linux/libmount/src/hook_mount_legacy.c`
- **Purpose:** Classic `mount(2)` implementation and fallback when new API is unavailable/disabled.
- **Important symbols/config:** `hookset_mount_legacy`, `hook_mount`, `prepare_propagation`, `prepare_bindremount`.
- **Dependencies:** mount flags from optlist, legacy syscall status handling.
- **Integration role:** Adds main `mount(2)` hook plus extra post hooks for propagation and bind-remount semantics.
- **Risks & study notes:** Removes propagation opts from primary mount call and replays them as separate syscalls; correctness depends on hook ordering and shared option list mutations.

### `sources/base-system/util-linux/libmount/src/hook_owner.c`
- **Purpose:** Implements `X-mount.owner=`, `X-mount.group=`, `X-mount.mode=` post-mount chmod/chown.
- **Important symbols/config:** `hookset_owner`, `hook_prepare_options`, `hook_post`.
- **Dependencies:** UID/GID/mode parsers (`mnt_parse_uid/gid/mode`), `lchown`, `chmod`.
- **Integration role:** PREP_OPTIONS parses values, POST applies ownership/mode to final target.
- **Risks & study notes:** Mount may succeed while post-step fails (`MNT_ERR_CHOWN/CHMOD`), so callers must treat these as partial-success states.

### `sources/base-system/util-linux/libmount/src/hook_selinux.c`
- **Purpose:** SELinux mount-option normalization/removal and `rootcontext=@target` late resolution.
- **Important symbols/config:** `hookset_selinux`, `hook_prepare_options`, `hook_selinux_target`; only with `HAVE_LIBSELINUX`.
- **Dependencies:** `is_selinux_enabled`, `selinux_trans_to_raw_context`, `getfilecon_raw`, kernel version checks.
- **Integration role:** PREP_OPTIONS rewrites/removes SELinux options and may insert a dependent hook after `__mkdir` at PREP_TARGET.
- **Risks & study notes:** Handles old-kernel remount incompatibility by removing options; sets `cxt->has_selinux_opt` used by mount API selection (btrfs workaround).

### `sources/base-system/util-linux/libmount/src/hook_subdir.c`
- **Purpose:** Implements `X-mount.subdir=` across legacy and mount-FD kernels by staging temporary mounts/namespaces or delegating detached subdir open (new kernels).
- **Important symbols/config:** `hookset_subdir`, `hook_prepare_target`, `hook_mount_pre`, `hook_mount_post`, global `hookset_data` with namespace FDs.
- **Dependencies:** namespace ops (`unshare`, `setns`), temporary target path (`/run/mount/tmptgt`), optionally `open_tree/move_mount`.
- **Integration role:** PREP_TARGET decides activation; MOUNT_PRE rewrites target and sets up environment; MOUNT_POST attaches selected subdir and cleans temp mount.
- **Risks & study notes:** Cross-namespace switching and cleanup are failure-prone; behavior diverges by kernel/API capabilities, tightly coupled with `hook_mount`’s `api->subdir`.

### `sources/base-system/util-linux/libmount/src/hook_veritydev.c`
- **Purpose:** Implements dm-verity source setup from mount options (`verity.*`) and teardown/deferred teardown.
- **Important symbols/config:** `hookset_veritydev`, `setup_veritydev`, `delete_veritydev`; optional `CRYPTSETUP_VIA_DLOPEN` symbol loader.
- **Dependencies:** libcryptsetup APIs, option parsing utilities, file reading helpers, device-mapper path conventions.
- **Integration role:** PREP_SOURCE may create/reuse `/dev/mapper/<roothash>-verity`, rewrites mount source, enforces readonly; POST handles cleanup policy.
- **Risks & study notes:** Large option/state matrix (hash device, root hash source, FEC, signatures, corruption policy); reuse path must validate existing mapper hash/signature mode to avoid unsafe aliasing.

### `sources/base-system/util-linux/libmount/src/hooks.c`
- **Purpose:** Core hook engine: registration, per-hookset global data, stage dispatch, dependency ordering (`after`).
- **Important symbols/config:** built-in hookset list/order, `mnt_context_call_hooks`, `mnt_context_append_hook`, `mnt_context_insert_hook`, `mnt_context_remove_hook`.
- **Dependencies:** context-linked lists, hookset `firstcall/deinit` contracts.
- **Integration role:** Orchestrates all mount preparation/execution extensions; ordering here defines effective pipeline behavior.
- **Risks & study notes:** Dependency execution uses name matching and same-stage triggering; hookset order is platform/feature gated and materially impacts semantics.

### `sources/base-system/util-linux/libmount/src/init.c`
- **Purpose:** Initializes libmount debug mask and debug feature reporting.
- **Important symbols/config:** `mnt_init_debug`, `LIBMOUNT_DEBUG` env parsing, debug mask table (`MNT_DEBUG_*` names).
- **Dependencies:** util-linux debug framework macros.
- **Integration role:** One-time global debug setup used by all `DBG*` instrumentation.
- **Risks & study notes:** Idempotent (subsequent calls ignored), so early caller decides debug behavior process-wide.

### `sources/base-system/util-linux/libmount/src/iter.c`
- **Purpose:** Minimal generic iterator object lifecycle/reset APIs.
- **Important symbols/config:** `mnt_new_iter`, `mnt_reset_iter`, `mnt_iter_get_direction`.
- **Dependencies:** struct layout from `mountP.h`.
- **Integration role:** Shared traversal primitive for tables, options, monitor entries.
- **Risks & study notes:** `mnt_reset_iter` zeroes full struct; callers must preserve intended direction via argument.

### `sources/base-system/util-linux/libmount/src/libmount.h.in`
- **Purpose:** Public libmount API header template (types, constants, errors, function declarations).
- **Important symbols/config:** version macros, public structs/opaque types, `MNT_ERR_*`, `MNT_EX_*`, API prototypes including statmount/listmount/monitor additions.
- **Dependencies:** libc headers and optional Linux mount flags fallback defines.
- **Integration role:** Contract consumed by applications; generated into installed header with version substitution.
- **Risks & study notes:** Backward compatibility is critical; new APIs must align with `libmount.sym` version script exports.

### `sources/base-system/util-linux/libmount/src/libmount.sym`
- **Purpose:** ELF symbol version script controlling exported API/version namespaces (`MOUNT_2.19` … `MOUNT_2_42`).
- **Important symbols/config:** staged symbol blocks and inheritance chains, latest exports (e.g., statmount and monitor fanotify-era APIs).
- **Dependencies:** linker versioning at build time.
- **Integration role:** ABI governance: ensures binaries requiring newer symbols won’t run against older libs.
- **Risks & study notes:** Missing/mis-versioned entries cause ABI breakage despite unchanged SONAME.

### `sources/base-system/util-linux/libmount/src/lock.c`
- **Purpose:** File locking abstraction (now flock-based) for libmount-managed state files (e.g., utab).
- **Important symbols/config:** `libmnt_lock`, refcount API, `mnt_lock_file/mnt_unlock_file`, optional signal blocking.
- **Dependencies:** `open/fchmod/flock/sigprocmask`; lockfile naming `<datafile>.lock`.
- **Integration role:** Serializes updates in higher-level update/mount workflows.
- **Risks & study notes:** Signal-mask handling must pair lock/unlock correctly; lock object can be freed while “locked” if refcount misuse occurs.

### `sources/base-system/util-linux/libmount/src/monitor.c`
- **Purpose:** Top-level event multiplexer for mount monitors using epoll and pluggable backends.
- **Important symbols/config:** `mnt_new_monitor`, `mnt_monitor_get_fd`, `mnt_monitor_wait`, `mnt_monitor_next_change`, `mnt_monitor_event_next_fs`.
- **Dependencies:** backend `monitor_opers`, iterator utilities, epoll.
- **Integration role:** Unified API over userspace (`utab`), kernel mountinfo, and fanotify monitors.
- **Risks & study notes:** Consumers must drain events (`next_change` or `event_cleanup`) to avoid stale/false positives; backend-specific detail availability varies.

### `sources/base-system/util-linux/libmount/src/monitor.h`
- **Purpose:** Private monitor internals: entry model and backend operation vtable.
- **Important symbols/config:** `monitor_entry`, `libmnt_monitor`, `monitor_opers`, helper prototypes.
- **Dependencies:** list infra and internal fs types.
- **Integration role:** Contract between generic monitor core and concrete backends.
- **Risks & study notes:** `me->id` ownership semantics (notably fanotify namespace fd reuse) require backend-specific care.

### `sources/base-system/util-linux/libmount/src/monitor_fanotify.c`
- **Purpose:** Fanotify-based kernel monitor backend with mount attach/detach event parsing and mount-ID extraction.
- **Important symbols/config:** `mnt_monitor_enable_fanotify`, fallback defines for `FAN_*`/`fanotify_event_info_mnt`, `fanotify_next_fs`.
- **Dependencies:** fanotify syscalls, optional kernel struct support guard `HAVE_STRUCT_FANOTIFY_EVENT_INFO_HEADER`.
- **Integration role:** Provides detailed kernel events (including IDs) used by `mnt_monitor_event_next_fs`.
- **Risks & study notes:** ABI/feature variability across kernel/libc headers handled via fallbacks; buffer parsing correctness is critical; “kernel veiling” suppresses duplicate events when userspace events are expected.

### `sources/base-system/util-linux/libmount/src/monitor_mountinfo.c`
- **Purpose:** `/proc/self/mountinfo` epoll backend for coarse kernel change detection.
- **Important symbols/config:** `mnt_monitor_enable_mountinfo` (and alias `mnt_monitor_enable_kernel`), `mnt_monitor_veil_kernel`.
- **Dependencies:** file open + epoll edge-trigger usage.
- **Integration role:** Lightweight kernel change notifier when detailed fanotify IDs are unnecessary/unavailable.
- **Risks & study notes:** Signals only “something changed”; no per-mount details; EPOLLIN|EPOLLET behavior relies on initial event draining in core.

### `sources/base-system/util-linux/libmount/src/monitor_utab.c`
- **Purpose:** Userspace monitor backend based on inotify for `utab` event files.
- **Important symbols/config:** `mnt_monitor_enable_userspace`, dynamic watch switching between `.event` file and parent dirs.
- **Dependencies:** inotify, path/file utils, `mnt_get_utab_path`.
- **Integration role:** Detects userspace mount-table update completion and integrates with shared epoll core.
- **Risks & study notes:** Watch migration logic handles file creation/deletion races; unsupported/meaningless on systems using classic regular `/etc/mtab`.

### `sources/base-system/util-linux/libmount/src/mountP.h`
- **Purpose:** Central private header defining libmount internals: structs, private flags, debug macros, hook stages, and internal APIs.
- **Important symbols/config:** internal `struct libmnt_fs/libmnt_table/libmnt_context/libmnt_sysapi/libmnt_statmnt`, `MNT_STAGE_*`, private context flags, debug masks.
- **Dependencies:** util-linux core headers (`list.h`, `debug.h`, etc.) plus public `libmount.h`.
- **Integration role:** Shared internal contract across all source files in this group; ties together hooks, monitor, options, namespace, and mount syscall paths.
- **Risks & study notes:** High coupling point: field/flag changes can ripple widely; must stay consistent with public API semantics and symbol exports.

