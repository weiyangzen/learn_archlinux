# Research: sources/virtualization-containers/qemu/hw/9pfs/9p-util-freebsd.c

Source group: `group-036206-47d166792e65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-local.c`
- **Purpose**: Implements the local host-filesystem backend (`local_ops`) for QEMU 9p, including path-based file ops, metadata translation, and security-model behavior.
- **Important symbols/config**: `LocalData.mountfd`; `local_open_nofollow()` path-walk via `openat`; security models `V9FS_SM_PASSTHROUGH`, `V9FS_SM_MAPPED`, `V9FS_SM_MAPPED_FILE`, `V9FS_SM_NONE`; mapped-file metadata constants `.virtfs_metadata` / `.virtfs_metadata_root`; `local_parse_opts()` for `security_model`, `multidevs`, `fmode`, `dmode`.
- **Dependencies**: `9p.h`, `9p-xattr.h`, `9p-util.h`, `fsdev/qemu-fsdev.h`, host syscalls (`openat`, `fchownat`, `renameat`, `xattr`, `statfs`, `ioctl`), GLib utilities.
- **Integration role**: Core backend bound into `FileOperations local_ops`; consumed by coroutine wrappers (`cofile.c`, `codir.c`) and request engine (`9p.c`).
- **Risks**: Complex security-mode branching can diverge semantics; mapped-file sidecar metadata consistency under partial failures; race windows around rename/unlink compensation paths; platform-specific fallbacks (`O_PATH`, `fchmodat_nofollow`) can subtly differ.
- **Study notes**: Trace path-safety strategy first (`*_nofollow`, `openat_dir/file`), then compare credential handling in `local_set_xattrat`, `local_set_mapped_file_attrat`, `local_set_cred_passthrough`.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-local.h`
- **Purpose**: Declares local backend helpers for safe no-symlink path opening.
- **Important symbols/config**: `local_open_nofollow()`, `local_opendir_nofollow()`.
- **Dependencies**: Uses `FsContext` from 9p core types.
- **Integration role**: Shared helper API used by `9p-local.c` and xattr path wrappers in `9p-xattr.c`.
- **Risks**: Minimal; correctness depends on implementation in `9p-local.c`.
- **Study notes**: Small but central interface for path traversal hardening.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-posix-acl.c`
- **Purpose**: Maps POSIX ACL xattrs for different security modes.
- **Important symbols/config**: `MAP_ACL_ACCESS/DEFAULT`, `ACL_ACCESS/DEFAULT`; operation tables `mapped_pacl_xattr`, `mapped_dacl_xattr`, `passthrough_acl_xattr`, `none_acl_xattr`.
- **Dependencies**: `9p-xattr.h`, `fsdev/file-op-9p.h`, `qemu/xattr.h`.
- **Integration role**: Plugged into xattr dispatch arrays in `9p-xattr.c`.
- **Risks**: Name mapping correctness (`user.virtfs.system.posix_acl_*`); cross-platform errno differences (`ENOATTR` vs `ENODATA`) must stay normalized.
- **Study notes**: Focus on list/set/remove behavior differences between mapped and passthrough modes.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-synth.c`
- **Purpose**: Implements synthetic in-memory 9p filesystem backend (`synth_ops`) mainly for test/support scenarios.
- **Important symbols/config**: `synth_root`, `qemu_v9fs_synth_mkdir()`, `qemu_v9fs_synth_add_file()`, `V9fsSynthOpenState`, qtest synthetic files (`WALK*`, `LOPEN`, `WRITE`, `FLUSH`, readdir set).
- **Dependencies**: `9p.h`, `9p-synth.h`, RCU primitives, `qtest_enabled()`.
- **Integration role**: Alternate backend implementing same `FileOperations` contract as local backend, but mostly read/limited write callbacks and many `ENOSYS/EPERM`.
- **Risks**: Not feature-complete (many ops deliberately unsupported); pointer-as-path representation (`V9fsPath.data` stores node ptr) requires strict backend isolation.
- **Study notes**: Understand node model and open-state lifecycle; note that dir entries are synthesized and not OS-backed.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-synth.h`
- **Purpose**: Defines synthetic FS node/types and public construction API.
- **Important symbols/config**: `V9fsSynthNode`, `V9fsSynthNodeAttr`, callback types `v9fs_synth_read/write`, qtest filename macros.
- **Dependencies**: Uses `QLIST`, `NAME_MAX`, `struct dirent`.
- **Integration role**: Shared contract for synthetic backend and any code adding runtime synthetic nodes.
- **Risks**: Struct layout assumptions around `dirent` trailing buffer.
- **Study notes**: Header explains why `dent_trailing_space` exists (portable `dirent` sizing).

### `sources/virtualization-containers/qemu/hw/9pfs/9p-util-darwin.c`
- **Purpose**: Darwin-specific helpers for nofollow xattrs and `mknodat` workaround.
- **Important symbols/config**: `fgetxattrat_nofollow`, `fsetxattrat_nofollow`, `qemu_mknodat()` fallback using `pthread_fchdir_np`; socket creation workaround path.
- **Dependencies**: Darwin xattr API signatures, UNIX socket APIs, optional `CONFIG_PTHREAD_FCHDIR_NP`.
- **Integration role**: Platform backend behind common `9p-util.h` abstractions.
- **Risks**: Thread-local cwd workaround can be fragile; acknowledged transient permission window for socket file chmod path.
- **Study notes**: Read comments on Apple private API and behavioral caveats.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-util-freebsd.c`
- **Purpose**: FreeBSD-specific xattr/mknod utility implementations.
- **Important symbols/config**: `mangle_xattr_name()` remaps `system.`/`user.` prefixes to extattr namespaces; emulates xattr create/replace semantics.
- **Dependencies**: FreeBSD `extattr_*` APIs, `openat_file()` helper.
- **Integration role**: Supplies host-side primitives used by generic xattr flow in `9p-xattr.c`.
- **Risks**: Namespace translation mismatch can break ACL/user xattr expectations; flag emulation is inherently racy.
- **Study notes**: Compare behavior with Linux/Darwin xattr backends to spot semantic gaps.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-util-generic.c`
- **Purpose**: Debug helper converting open flags to string.
- **Important symbols/config**: `qemu_open_flags_tostr(int flags)`.
- **Dependencies**: Flag macros (`O_*`), GLib `g_strconcat`.
- **Integration role**: Trace/logging aid used in request tracing (`v9fs_open` path).
- **Risks**: Debug-only; must stay aligned with supported flag set.
- **Study notes**: Useful when diagnosing guest open-flag translation bugs.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-util-linux.c`
- **Purpose**: Linux-specific nofollow xattr helpers and native `mknodat`.
- **Important symbols/config**: Uses `/proc/self/fd/<dirfd>/<filename>` + `l* xattr` calls; `qemu_mknodat()` passthrough.
- **Dependencies**: Linux `/proc` semantics and `lgetxattr/lsetxattr/...`.
- **Integration role**: Backend implementation for common 9p xattr wrappers.
- **Risks**: Depends on procfs path behavior; path-string construction overhead per op.
- **Study notes**: Contrast with open-fd-based Darwin/FreeBSD implementations.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-util.h`
- **Purpose**: Cross-platform utility layer for 9p backend safety and compatibility.
- **Important symbols/config**: `openat_file()` hardening (`O_NOFOLLOW`, `O_NONBLOCK` drop, `close_if_special_file()` CVE-2023-2861 mitigation), `errno_to_dotl()`, device conversion (`host_dev_to_dotl_dev`), `qemu_dirent_dup()`, platform macros for xattr flags and `O_PATH`.
- **Dependencies**: POSIX IO/stat, GLib, host config macros.
- **Integration role**: Foundational helper API used across local backend, xattr path, and readdir code.
- **Risks**: Security-critical: mistakes here impact all file opens; platform ifdef logic can drift.
- **Study notes**: This is a key file for threat model and portability reasoning.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-xattr-user.c`
- **Purpose**: User xattr filtering logic for mapped mode.
- **Important symbols/config**: Blocks `user.virtfs.*` in mapped mode (`mp_user_get/set/remove`), with ACL exception remapping in listing.
- **Dependencies**: `9p-xattr.h`, local nofollow xattr helpers.
- **Integration role**: Registered as `mapped_user_xattr` / `passthrough_user_xattr` in dispatcher arrays.
- **Risks**: Prefix-based filtering must stay exact to avoid leaking internal metadata namespace.
- **Study notes**: Pay attention to `mp_user_listxattr()` special-case for mapped ACL names.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-xattr.c`
- **Purpose**: Central xattr dispatch and generic nofollow path wrappers.
- **Important symbols/config**: `get_xattr_operations()`, `v9fs_get/list/set/remove_xattr()`, `local_*xattr_nofollow()`, op arrays `mapped_xattr_ops`, `passthrough_xattr_ops`, `none_xattr_ops`.
- **Dependencies**: `9p-local.h` for safe open, platform xattr wrappers in `9p-util.*`, operation tables from user/ACL modules.
- **Integration role**: Used by `9p-local.c` file operations and request handlers in `9p.c`.
- **Risks**: `v9fs_list_xattr()` parsing over NUL-separated buffer is error-prone; per-entry filtering must preserve size/accounting correctness.
- **Study notes**: Understand two-stage list flow: host full list then policy-filter per namespace handler.

### `sources/virtualization-containers/qemu/hw/9pfs/9p-xattr.h`
- **Purpose**: Xattr operation interface and exported symbols.
- **Important symbols/config**: `struct XattrOperations`; declarations for mapped/passthrough/none handlers and dispatcher APIs.
- **Dependencies**: `qemu/xattr.h`, 9p core types.
- **Integration role**: Contract between backend xattr policy modules and core 9p request path.
- **Risks**: Signature consistency is critical across modules.
- **Study notes**: Good map of xattr extension points.

### `sources/virtualization-containers/qemu/hw/9pfs/9p.c`
- **Purpose**: Main 9p server engine for virtio-9p: protocol decode/encode, fid lifecycle, operation dispatch, path/qid/stat translation, request coroutines.
- **Important symbols/config**: `pdu_submit()/pdu_complete()`, handler table `pdu_co_handlers`, fid ops (`alloc_fid/get_fid/clunk/put/free`), inode remap machinery (`qpd/qpp/qpf` tables, `affixForIndex`, `qid_path_suffixmap/fullmap`), request handlers (`v9fs_walk/open/read/write/...`), read-only export gating, migration blocker on attach, fd reclaim thresholds (`open_fd_hw/open_fd_rc`).
- **Dependencies**: `9p.h`, `9p-xattr.h`, `9p-util.h`, fsdev layer, coroutine/worker model, hash tables, transport callbacks.
- **Integration role**: Orchestrates all backends through `FileOperations`; central bridge from virtio transport to host FS operations.
- **Risks**: Very high complexity and concurrency surface (cancel/flush, reclaim/reopen, rename path fixups, mixed protocol variants); subtle correctness/perf interplay in directory and inode remap paths.
- **Study notes**: Best read path: session setup (`v9fs_version`/`attach`) → fid management → `walk/open/read/write` → mutating ops (`rename/unlink/remove`) → xattr flows.

### `sources/virtualization-containers/qemu/hw/9pfs/9p.h`
- **Purpose**: Core protocol constants, state structures, and API declarations for 9p server.
- **Important symbols/config**: message IDs, proto versions (`2000.u`, `2000.L`), fid types/flags, `V9fsState`, `V9fsFidState`, `V9fsPDU`, readdir locking helpers, inode remap support structs, open/lock/xattr flag constants.
- **Dependencies**: fsdev marshal/types, coroutine/thread/qht infrastructure.
- **Integration role**: Shared backbone header for all 9p source files.
- **Risks**: Structure/flag changes ripple broadly; lock helpers rely on `V9FS_PATHNAME_FSCONTEXT` semantics.
- **Study notes**: Use this as glossary before diving into per-file implementations.

### `sources/virtualization-containers/qemu/hw/9pfs/Kconfig`
- **Purpose**: Build-time feature toggles for 9p fsdev and virtio-9p.
- **Important symbols/config**: `FSDEV_9P` depends on `VIRTFS`; `VIRTIO_9P` default `y`, depends on `VIRTFS && VIRTIO`, selects `FSDEV_9P`.
- **Dependencies**: QEMU Kconfig system.
- **Integration role**: Controls whether this backend stack is compiled/enabled.
- **Risks**: Misconfigured dependencies can silently exclude feature.
- **Study notes**: Simple but important for build troubleshooting.

### `sources/virtualization-containers/qemu/hw/9pfs/codir.c`
- **Purpose**: Coroutine wrappers for directory-oriented backend operations, with worker-thread batching for readdir.
- **Important symbols/config**: `v9fs_co_readdir_many()`, internal `do_readdir_many()`, directory lock usage, response-size bounding via `v9fs_readdir_response_size()`, cancellation checks.
- **Dependencies**: `FileOperations` callbacks from active backend, `9p-util.h` (`qemu_dirent_dup`), coroutine worker infrastructure.
- **Integration role**: Performance-critical bridge used by `9p.c` readdir handlers.
- **Risks**: Iterator/state correctness under cancellation and offset restore; potential memory leaks if entry chains not freed by caller.
- **Study notes**: Key optimization file; compare old single-entry path vs batched path comments.

### `sources/virtualization-containers/qemu/hw/9pfs/cofile.c`
- **Purpose**: Coroutine wrappers for file-oriented backend operations (stat/open/read/write/fsync/link/etc.).
- **Important symbols/config**: `v9fs_co_*` family, path lock scoping, cancellation handling, fd counting/reclaim trigger (`total_open_fd`, `open_fd_hw`), fallback `fstat`→`lstat` on `-EOPNOTSUPP`.
- **Dependencies**: `FileOperations` backend, throttle hooks (`fsdev_co_throttle_request`), worker thread execution.
- **Integration role**: Main execution layer invoked by request handlers in `9p.c`.
- **Risks**: Correct lock level (read vs write) is critical for rename/path consistency; cancellation timing can expose partial-progress behavior.
- **Study notes**: Good place to understand separation of protocol handling (`9p.c`) from backend syscall execution.

