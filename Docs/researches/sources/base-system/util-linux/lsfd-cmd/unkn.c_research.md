# Research: sources/base-system/util-linux/lsfd-cmd/unkn.c

Source group: `group-009278-41abc72a930a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/lsfd-cmd/unkn.c`

- **Purpose**: Implements `lsfd` handling for “unknown”/anonymous file descriptors, especially `anon_inode:*`, by dispatching to subtype-specific handlers (`pidfd`, `eventfd`, `eventpoll`, `timerfd`, `signalfd`, `inotify`, `bpf-prog`, `bpf-map`).
- **Core architecture**:  
  - `struct unkn` extends `struct file` with `anon_ops` vtable and subtype state (`anon_data`).  
  - `struct anon_ops` defines probe/init/free/fdinfo parsing/column rendering/xinfo/IPC hooks.  
  - `anon_probe()` picks subtype ops; otherwise `anon_generic_ops` fallback.
- **Important symbols/configuration**:
  - Generic path: `unkn_init_content`, `unkn_fill_column`, `unkn_handle_fdinfo`, `unkn_attach_xinfo`, `unkn_get_ipc_class`.
  - Output columns are subtype-aware via `fill_column` implementations (`COL_*` switches).
  - IPC integration: `eventfd` defines `anon_eventfd_ipc_class`, endpoint linking via `add_endpoint`.
  - Multiplexing helper: `is_multiplexed_by_eventpoll()` checks whether fd appears in collected epoll target fds (`bsearch` on sorted list).
  - Kernel-facing decoding tables: `bpf_prog_type_table`, `bpf_map_type_table`; `timerfd` clockid decode.
  - Inotify uses kernel-internal dev encoding macros (`ANON_INOTIFY_MAJOR/MINOR`), not libc `major()/minor()`.
- **Dependencies**:
  - Internal headers/helpers: `lsfd.h`, `pidfd.h`, `signames.h`, `timeutils.h`, IPC/list/string alloc helpers (`xasprintf`, `xstrappend`, etc.).
  - Kernel APIs: `SYS_bpf` syscalls (`BPF_*_GET_FD_BY_ID`, `BPF_OBJ_GET_INFO_BY_FD`), `linux/bpf.h`, `timerfd`/`timespec` types.
  - `/proc/*/fdinfo` key parsing contract is central for all subtype state extraction.
- **Integration role**:
  - This is the subtype-dispatch layer behind anon inode reporting in `lsfd`.
  - Feeds higher-level rendering (name/type/source/specialized columns), cross-fd relationships (eventfd endpoints), and process-level epoll context.
  - Exposes class via `const struct file_class unkn_class` for registration in the broader file-class hierarchy.
- **Risks / edge cases**:
  - `anon_signalfd_handle_fdinfo()` parses `sigmask` but always returns `0`, so caller treats it as unhandled; likely intentional compatibility path or a subtle bug candidate.
  - BPF “more info” lookup may fail due to permissions/capabilities; code silently degrades to partial metadata.
  - `eventpoll`/`inotify` parsing relies on strict fdinfo formats; kernel format drift can reduce fidelity.
  - Integer casts (`int64_t`/`unsigned long` to `int` etc.) assume values fit.
- **Study notes**:
  - Start from `unkn_class` lifecycle hooks, then trace one subtype end-to-end (`probe -> init -> handle_fdinfo -> get_name/fill_column -> attach_xinfo`).
  - Compare how each subtype maps fdinfo keys to `COL_*` output; this is the quickest way to understand lsfd’s table semantics.
  - For relationship modeling, focus on `eventfd` IPC endpoint linking and `eventpoll` sibling list usage.

### `sources/base-system/util-linux/lsfd-cmd/util.c`

- **Purpose**: Small utility wrapper to execute a callback against another process’s file descriptor using pidfd APIs.
- **Important symbols**:
  - `call_with_foreign_fd_via_pidfd(pidfd, target_fd, fn, data)`: obtains duplicated fd via `pidfd_getfd`, calls callback, closes temp fd.
  - `call_with_foreign_fd(target_pid, target_fd, fn, data)`: opens `pidfd` with `pidfd_open`, delegates to function above, closes pidfd.
- **Dependencies**:
  - Internal: `lsfd.h` (prototype), `pidfd-utils.h`.
  - Kernel/glibc pidfd operations: `pidfd_open`, `pidfd_getfd`, `close`.
- **Integration role**:
  - Central helper for “inspect foreign fd safely” workflows in `lsfd` codepaths that need fd-based syscalls without ptrace-style attachment.
  - Encapsulates acquisition/cleanup so feature code can focus on callback logic.
- **Risks / edge cases**:
  - Permission/LSM restrictions or process lifetime races can cause `pidfd_open`/`pidfd_getfd` failures; errors are returned directly.
  - Callback errors are propagated unchanged; caller must distinguish syscall vs callback failures.
- **Study notes**:
  - Treat this as a resource-safety helper pattern: acquire remote handle, run function, deterministic close in both layers.
  - When tracing callers, check whether they preserve negative errno-style returns versus app-level return codes from `fn`.

