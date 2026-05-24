# Research: sources/base-system/util-linux/lsfd-cmd/decode-file-flags.h

Source group: `group-009277-4612ab8259ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/lsfd-cmd/Makemodule.am`
- **Purpose:** Autotools build wiring for `lsfd` when `BUILD_LSFD` is enabled.
- **Important symbols/config:** `bin_PROGRAMS += lsfd`, `lsfd_SOURCES`, `lsfd_LDADD` (`libsmartcols.la`, `libcommon.la`, `$(MQ_LIBS)`), manpage distribution rules.
- **Dependencies:** Generated `errnos.h` dependency for `error.c`; include path to smartcols headers via `lsfd_CFLAGS`.
- **Integration role:** Defines compilation/link composition for the `lsfd-cmd` feature set.
- **Risks/study notes:** Source-list drift risk vs Meson file; verify both build systems stay in sync when adding/removing files.

### `sources/base-system/util-linux/lsfd-cmd/bdev.c`
- **Purpose:** File-class implementation for block-device descriptors (`BLK`).
- **Important symbols/config:** `bdev_class`, `bdev_fill_column()`, partition cache (`struct partition`, global `partitions`), `get_partition()`.
- **Dependencies:** `/proc/partitions`, `get_blkdrv()` from core, `libscols` output APIs, list/xalloc helpers.
- **Integration role:** Supplies `COL_TYPE`, `COL_BLKDRV`, `COL_DEVTYPE`, `COL_SOURCE`, `COL_PARTITION`, `COL_MAJMIN` for block-device-backed FDs.
- **Risks/study notes:** Relies on text parsing of `/proc/partitions`; stale/missing proc data degrades to numeric fallback. Study alongside `decode_source()` in `file.c`.

### `sources/base-system/util-linux/lsfd-cmd/cdev.c`
- **Purpose:** Character-device handler with subtype dispatch (generic, misc, tun, tty/pty).
- **Important symbols/config:** `struct cdev_ops` virtual method table chain; `cdev_ops[]` probe order; `cdev_class`; caches from `/proc/misc` and `/proc/tty/drivers`.
- **Dependencies:** `pidfd-utils.h` (`get_netns_from_socket`, `load_fdsk_xinfo`), `ioctl(TUNGETDEVNETNS)`, IPC framework (`get_ipc/add_endpoint`), fdinfo parsing hooks.
- **Integration role:** Produces rich per-device columns (`CHRDRV`, `MISCDEV`, TUN namespace/interface fields, PTY endpoints and tty-index correlation).
- **Risks/study notes:** Probe ordering is correctness-critical; namespace/ioctl availability is kernel-config dependent; cross-process target-fd inspection may fail under permissions.

### `sources/base-system/util-linux/lsfd-cmd/decode-file-flags.c`
- **Purpose:** Decodes `/proc/*/fdinfo` open flags bitmask into comma-separated symbolic names.
- **Important symbols/config:** `lsfd_decode_file_flags()`, `SET_FLAG` macros, uses Linux `O_*`/`FASYNC` constants.
- **Dependencies:** Explicitly includes `<linux/fcntl.h>` (not glibc `fcntl.h`) to match kernel fdinfo bit definitions; `ul_buffer`.
- **Integration role:** Backing logic for `COL_FLAGS` in `file.c`.
- **Risks/study notes:** Output depends on build-time kernel headers; unknown/new flags are silently omitted.

### `sources/base-system/util-linux/lsfd-cmd/decode-file-flags.h`
- **Purpose:** Public interface for flag decoding helper.
- **Important symbols/config:** `lsfd_decode_file_flags(struct ul_buffer*, int)`.
- **Dependencies:** `buffer.h`.
- **Integration role:** Lightweight contract consumed by `file.c`.
- **Risks/study notes:** Narrow API; behavior entirely in `.c`, so header stability is high.

### `sources/base-system/util-linux/lsfd-cmd/error.c`
- **Purpose:** Models syscall-failure pseudo-files (readlink/stat errors) as file-class objects.
- **Important symbols/config:** `error_class`, `readlink_error_class`, `stat_error_class`, `is_error_object()`, errno table from generated `errnos.h`.
- **Dependencies:** `errnos.h` generation pipeline, `libscols`, core class inheritance.
- **Integration role:** Keeps failed probes visible in output with `TYPE=ERROR` and `SOURCE=syscall:errno`.
- **Risks/study notes:** Linear errno lookup; generated errno table correctness affects readability only, not core collection.

### `sources/base-system/util-linux/lsfd-cmd/fifo.c`
- **Purpose:** FIFO/pipe file-class and endpoint correlation across processes.
- **Important symbols/config:** `fifo_class`, `fifo_initialize_content()`, inode-keyed `fifo_ipc`, `COL_ENDPOINTS` formatter.
- **Dependencies:** IPC table helpers from `lsfd.c`, list APIs, file metadata (`st_ino`, `st_dev`).
- **Integration role:** Enables inter-process linkage for named pipes and anonymous `pipe:` objects.
- **Risks/study notes:** Correlation is inode-based within scanned process set only; partial PID filtering can miss peers.

### `sources/base-system/util-linux/lsfd-cmd/file.c`
- **Purpose:** Core abstract and concrete file handling: common columns, fdinfo parsing, mapping collection, nsfs/mqueue/pidfs specializations.
- **Important symbols/config:** `abst_class`, `file_class`, `nsfs_file_class`, `mqueue_file_class`, `pidfs_file_class`, `decode_source()`, `file_handle_fdinfo()`.
- **Dependencies:** procfs/path helpers, `decode-file-flags`, pidfd helpers, SysV SHM/mqueue probing, `statx` feature guards.
- **Integration role:** Central column population (`NAME`, `MODE`, `FLAGS`, `SOURCE`, etc.) and special filesystem detection (`nodev` minors).
- **Risks/study notes:** Many kernel/feature-dependent branches (`NS_GET_NSTYPE`, `STATX_MNT_ID`); temporary resource probes (shm/mqueue/pidfd) can fail under policy limits.

### `sources/base-system/util-linux/lsfd-cmd/lsfd.1.adoc`
- **Purpose:** Authoritative user/developer documentation for CLI behavior, filters, counters, and column semantics.
- **Important symbols/config:** Option specs (`--filter`, `--summary`, `--counter`, `--inet`), detailed `OUTPUT COLUMNS`, caveats.
- **Dependencies:** Asciidoc includes (`man-common/*`), release/version substitutions.
- **Integration role:** Contract for expected UX and scripting guidance.
- **Risks/study notes:** Docs explicitly mark column names/types as unstable; code/document drift is a key maintenance risk.

### `sources/base-system/util-linux/lsfd-cmd/lsfd.c`
- **Purpose:** Main program orchestration: CLI parse, process/file collection, class lifecycle, filtering, rendering, summary counters.
- **Important symbols/config:** `infos[]` column registry, default column sets, `lsfd_control`, `stat2class()`, `collect_processes()`, `convert()/emit()`, filter/counter builders.
- **Dependencies:** libsmartcols, util-linux proc/path/idcache/list helpers, optional `kcmp`, Linux syscalls (`process_vm_readv`, `setns`), class modules.
- **Integration role:** Integrates every class/module into a single collection pipeline from `/proc` to formatted table/JSON output.
- **Risks/study notes:** High complexity and many global tables/trees; namespace switching and syscall fallbacks can cause partial data; filter-hidden-column auto-add is subtle and worth tracing during debugging.

### `sources/base-system/util-linux/lsfd-cmd/lsfd.h`
- **Purpose:** Shared type system and contracts across all `lsfd` modules.
- **Important symbols/config:** Column enum (`COL_*`), association enum (`ASSOC_*`), `struct proc`, `struct file`, `struct file_class`, IPC interfaces/macros.
- **Dependencies:** util-linux core headers (`libsmartcols`, list, path, strutils, xalloc, debug/nls).
- **Integration role:** Defines inheritance model and callback surface used by `file.c`, `sock.c`, `cdev.c`, etc.
- **Risks/study notes:** Enum order and class ABI are tightly coupled with `infos[]` and filters; changes require broad synchronized updates.

### `sources/base-system/util-linux/lsfd-cmd/meson.build`
- **Purpose:** Meson source/manpage declarations for `lsfd`.
- **Important symbols/config:** `lsfd_sources`, `lsfd_manadocs`.
- **Dependencies:** Meson build graph outside this snippet.
- **Integration role:** Parallel build-system definition to Autotools module.
- **Risks/study notes:** Must stay aligned with `Makemodule.am` to avoid build skew.

### `sources/base-system/util-linux/lsfd-cmd/pidfd.c`
- **Purpose:** Shared pidfd metadata parsing/rendering logic (used by anon_inode and pidfs representations).
- **Important symbols/config:** `pidfd_handle_fdinfo()`, `pidfd_get_name()`, `pidfd_fill_column()`.
- **Dependencies:** `get_proc()` lookup for target command, strutils/xalloc helpers.
- **Integration role:** Supplies `PIDFD.*` columns and cooked `NAME` text for pidfd objects.
- **Risks/study notes:** `NSpid` stored as raw string (no structural validation); target process lookup may be unavailable if not collected.

### `sources/base-system/util-linux/lsfd-cmd/pidfd.h`
- **Purpose:** pidfd data structure/API declaration.
- **Important symbols/config:** `struct pidfd_data { pid, nspid }`, `pidfd_free()` inline.
- **Dependencies:** libc types; `free()` expectation.
- **Integration role:** Common contract between `pidfd.c`, `file.c`, and unkn/pidfs paths.
- **Risks/study notes:** Minimal; memory ownership of `nspid` is the key invariant.

### `sources/base-system/util-linux/lsfd-cmd/sock-xinfo.c`
- **Purpose:** Builds socket extra-info database from `/proc/net/*` and `NETLINK_SOCK_DIAG` across network namespaces.
- **Important symbols/config:** `initialize_sock_xinfos()/finalize_sock_xinfos()`, `load_sock_xinfo*()`, protocol-specific `*_xinfo_class` handlers, `send_diag_request()`.
- **Dependencies:** Extensive Linux networking headers/APIs (`setns`, netlink diag, iface discovery), trees/lists, `add_nodev("nsfs")`.
- **Integration role:** Feeds `sock.c` with decoded protocol/state/address/endpoint data, including UNIX peer linkage and VSOCK/packet/netlink details.
- **Risks/study notes:** Most complex parser surface; format/kernel-version drift in `/proc/net/*` and netlink attrs can break decoding silently; namespace switching requires careful restoration and privileges.

### `sources/base-system/util-linux/lsfd-cmd/sock.c`
- **Purpose:** Socket file-class adapter between generic file objects and `sock_xinfo` database.
- **Important symbols/config:** `sock_class`, `sock_fill_column()`, `init_sock_content()`, `attach_sock_xinfo()`, `get_netns_from_socket()`.
- **Dependencies:** `sock-xinfo` DB, xattr `system.sockprotoname`, ioctl `SIOCGSKNS`, IPC framework.
- **Integration role:** Provides socket-facing columns (`TYPE`, `SOCK.*`, protocol name/state, source) and bridges endpoint IPC linking.
- **Risks/study notes:** Multiple data sources can disagree (`xinfo->netns_inode` vs ioctl fallback); relies on kernel exposing `system.sockprotoname` xattr.

### `sources/base-system/util-linux/lsfd-cmd/sock.h`
- **Purpose:** Declarations for socket classes and xinfo polymorphism.
- **Important symbols/config:** `struct sock_xinfo`, `struct sock`, `struct sock_xinfo_class`, init/finalize/get APIs.
- **Dependencies:** `lsfd` core types (`struct file`, IPC), `libsmartcols`.
- **Integration role:** Contract boundary between `sock.c` and protocol loaders in `sock-xinfo.c`.
- **Risks/study notes:** Class callback completeness determines column coverage; comments clarify dual netns inode sources, which is important when debugging namespace attribution.

