# Research: sources/base-system/e2fsprogs/misc/mke2fs-hurd.conf

Source group: `group-001545-a6a672b14a19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/misc/fuse2fs.c`
- **Purpose:** Userspace FUSE server that mounts ext2/3/4 images/devices via libext2fs, mapping FUSE VFS calls to ext2fs operations.
- **Important symbols/config:**
  - `struct fuse2fs` global runtime context (FS handle, mount options, op state, locking, logging, cache, MMP thread, timing).
  - `enum fuse2fs_opstate` (`READONLY`, `WRITABLE`, `SHUTDOWN`) gates mutating operations.
  - `struct fuse2fs_file_handle` stores inode/open flags instead of `ext2_file_t`.
  - `FUSE2FS_CHECK_CONTEXT`, `FUSE2FS_CHECK_HANDLE` guard in-memory integrity (`magic` checks).
  - Central errno mapping and error policy in `__translate_error()`; updates ext4 superblock error fields and applies `errors=` behavior (`continue`, `remount-ro`, `panic`).
  - FUSE op table `fs_ops` wires a large set of handlers (`create`, `rename`, xattr, ioctl, fallocate, etc.).
- **Dependencies:**
  - Heavy on `libext2fs`/`e2p` internals (`ext2fs_*`, inode/xattr/extent/punch/journal helpers).
  - `libfuse` v2/v3 conditionals.
  - Linux-specific ioctls/xattr/fallocate/fitrim/mount behavior; portability shims for BSD/macOS.
  - Optional MMP background thread (`support/bthread.h`) and NLS.
- **Integration role:** Bridge between kernel FUSE requests and ext filesystem metadata/data manipulation, including mount/open/recovery flow in `main()` + `fuse2fs_open/mount`.
- **Risks / caveats:**
  - Single global mutex (`bfl`) serializes most filesystem work; correctness-focused but limits concurrency.
  - Writes on journaled filesystems are explicitly warned as non-journaled safety path (risk on crash/unclean unmount).
  - Multiple feature gaps hard-fail (`quota`, `verity`, `encrypt`, `casefold` unsupported).
  - Forced read-only in some layouts (`shared_blocks`, problematic `bigalloc` cluster cases).
  - Complex rename/unlink/xattr/punch logic has many edge/error paths; correctness depends on ext2fs semantics.
  - `EXT4_CLAMP_TIMESTAMP` contains duplicated min-check line (likely harmless but notable).
- **Study notes:** Read in this order for comprehension: `main()` -> option parsing (`fuse2fs_opt_proc`) -> `fuse2fs_open/mount` -> common helpers (`check_inum_access`, timestamp helpers, `translate_error`) -> mutating ops (`create/unlink/rename/write/fallocate`) -> teardown (`op_destroy`, `fuse2fs_unmount`).

## FILE: `sources/base-system/e2fsprogs/misc/ismounted.c`
- **Purpose:** Utility logic to detect whether a given device/file is mounted.
- **Important symbols/config:**
  - `check_mntent_file()` parses mount table files (`/proc/mounts`, `/etc/mtab`) and matches by path, rdev, or dev+ino.
  - `is_mounted()` checks `/proc/mounts` first on Linux, then `/etc/mtab`.
  - Uses `MF_MOUNTED` flag as internal result marker.
- **Dependencies:** libc mount-entry APIs (`setmntent`, `endmntent`), `stat`, conditional GNU/Hurd behavior.
- **Integration role:** Shared helper for fsck/mkfs-style tools to avoid unsafe operations on mounted targets.
- **Risks / caveats:** Parser is simple token splitting; unusual whitespace/escaping in mtab-like files may be fragile. There is explicit handling for stale/bogus mtab entries.

## FILE: `sources/base-system/e2fsprogs/misc/logsave.8.in`
- **Purpose:** Man page template for `logsave`.
- **Important symbols/config:** Documents `-a` append, `-s` control-A/control-B suppression in logfile, `-v` verbose; supports command execution or stdin passthrough (`cmd_prog = "-"`).
- **Dependencies:** Autoconf substitution tokens (`@E2FSPROGS_*@`) for release metadata.
- **Integration role:** User-facing behavior contract for `logsave`.
- **Risks / caveats:** Documentation must track implementation details (buffering fallback, background retry behavior).

## FILE: `sources/base-system/e2fsprogs/misc/logsave.c`
- **Purpose:** Capture a command’s stdout/stderr (or stdin stream) to logfile and optionally console; resilient when logfile path is temporarily unavailable.
- **Important symbols/config:**
  - `write_all()` handles partial writes/EINTR/EAGAIN robustly.
  - `send_output()` routes to console/log and buffers in-memory if `open()` fails.
  - `do_skip`/`skip_mode` implement `-s` filtering between ASCII `\001` and `\002`.
  - `run_program()` forks child, pipes output, forwards SIGINT/SIGTERM to child.
  - If buffered output exists at end, process backgrounds and retries opening logfile until writable.
- **Dependencies:** POSIX process/signal/pipe/wait I/O primitives.
- **Integration role:** Early-boot and maintenance script wrapper (capture logs before `/var` is mounted).
- **Risks / caveats:** Unbounded memory growth if logfile remains unavailable while output is large; polling loop with `waitpid(..., WNOHANG)` + reads is simple but not multiplexed.

## FILE: `sources/base-system/e2fsprogs/misc/lsattr.1.in`
- **Purpose:** Man page template for `lsattr` file-attribute listing tool.
- **Important symbols/config:** Documents recursive/listing flags (`-R`, `-a`, `-d`, `-l`, `-p`, `-v`, `-V`) and ext attribute context.
- **Dependencies:** Substitution variables for version/date.
- **Integration role:** CLI contract corresponding to `lsattr.c`.
- **Risks / caveats:** Mentions ext2/3/4 scope; behavior depends on kernel/ioctl support via e2p helpers.

## FILE: `sources/base-system/e2fsprogs/misc/lsattr.c`
- **Purpose:** CLI utility to read and print inode flags (and optionally project ID/version) for files/dirs.
- **Important symbols/config:**
  - Global option flags: `all`, `dirs_opt`, `recursive`, `generation_opt`, `project_opt`, `pf_options`.
  - `list_attributes()` calls `fgetflags`, optional `fgetproject`/`fgetversion`, output via `print_flags`.
  - `lsattr_args()` and `lsattr_dir_proc()` implement recursive directory traversal with `iterate_on_dir`.
  - LFS compatibility via `lstat64`/`stat64` conditional macros.
- **Dependencies:** `e2p` attribute APIs, com_err, ext2 flag definitions, NLS support.
- **Integration role:** User tool paired with `chattr`; surfaces ext inode attribute state.
- **Risks / caveats:** Recursive traversal is path-string based; very deep trees and permission errors report per-entry but continue.

## FILE: `sources/base-system/e2fsprogs/misc/mk_hugefiles.c`
- **Purpose:** mke2fs helper that pre-creates large contiguous “hugefiles” according to profile configuration.
- **Important symbols/config:**
  - Profile-driven knobs: `make_hugefiles`, `hugefiles_size`, `num_hugefiles`, `hugefiles_slack`, `hugefiles_align`, `hugefiles_align_disk`, `zero_hugefiles`, naming/uid/gid/dir settings.
  - `create_directory()` builds destination path in FS image.
  - `mk_hugefile()` allocates inode + extents manually (not `fallocate`) to favor physical contiguity.
  - `calc_overhead()`, `get_start_block()`, `round_up_align()` compute extent-tree and placement slack.
  - `get_partition_start()` (Linux sysfs) supports disk-aligned placement.
- **Dependencies:** libext2fs internals (extent APIs, block bitmap scans, inode accounting), mke2fs profile/util layers.
- **Integration role:** Called from mke2fs workflow to reserve/prepare large files for specialized workloads/layout goals.
- **Risks / caveats:** Depends on free-space topology; can fail late with ENOSPC. Zeroing large ranges may be expensive unless disabled. Extent split overhead heuristics are approximate and acknowledged as inefficient.

## FILE: `sources/base-system/e2fsprogs/misc/mke2fs-hurd.conf`
- **Purpose:** GNU Hurd-specific mke2fs defaults/profile.
- **Important symbols/config:**
  - Defaults include `inode_size=128`, `blocksize=4096`, `enable_periodic_fsck=0`.
  - `fs_types` presets for ext3/ext4 plus size classes and explicit `hurd` stanza.
- **Dependencies:** Consumed by mke2fs profile parser.
- **Integration role:** Ensures generated filesystems stay compatible with Hurd constraints (notably inode size).
- **Risks / caveats:** `inode_size=128` limits extended timestamp/features compared to 256-byte inode defaults on Linux.

## FILE: `sources/base-system/e2fsprogs/misc/mke2fs.8.in`
- **Purpose:** Primary man page template for `mke2fs` (ext2/3/4 creation tool).
- **Important symbols/config:** Extensive option contract for block/cluster sizing, features (`-O`), extended opts (`-E`), journal (`-j/-J`), ownership/SELinux, discard/lazy init, RAID stride hints, UUID/labels, undo files.
- **Dependencies:** Autoconf substitutions (`@E2FSPROGS_*@`, `@JDEV@`) for build-specific rendering.
- **Integration role:** Canonical user/operator documentation that must match `mke2fs` parser and profile semantics.
- **Risks / caveats:** Large surface area; implementation/docs drift is a persistent risk, especially around extended options and feature interactions.

