# Research: sources/virtualization-containers/crun/src/libcrun/seccomp_notify_plugin.h

Source group: `group-029463-310707900803`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/src/libcrun/net_device.c`
- **Purpose:** Moves a host network interface into a target network namespace, restores selected IP addresses, and brings the interface up via netlink.
- **Important symbols/config:** `move_network_device`, `get_ip_addresses`, `configure_ip_addresses`, `do_move_link_to_ns_and_wait`; netlink helpers (`reset_request`, `append_rtattr`, `wait_for_ack`); `atomic_uint nl_seq_counter`; filters to copy only `IFA_F_PERMANENT` + `RT_SCOPE_UNIVERSE` addresses.
- **Dependencies:** Linux netlink (`NETLINK_ROUTE`, `RTM_*`, `IFLA_*`), namespace APIs (`setns`, `CLONE_NEWNET`), process APIs (`vfork`, `waitpid`), and libcrun error/util helpers.
- **Integration role:** Core runtime plumbing for OCI network setup when devices are moved into container netns with name change and address replay.
- **Risks:** Single recv-buffer parsing assumptions can miss multi-message complexity; `vfork` child shares address space (careful code path); only permanent/global IPs are restored (intentional but may surprise users).
- **Study notes:** Read as a 3-phase flow: resolve/capture on source ns -> move link -> re-enter target ns and reconfigure by index.

## `sources/virtualization-containers/crun/src/libcrun/net_device.h`
- **Purpose:** Public declaration for net device move operation.
- **Important symbols/config:** `int move_network_device(const char *ifname, const char *newifname, int netns_fd, libcrun_error_t *err);`
- **Dependencies:** `error.h`, OCI schema include chain.
- **Integration role:** Interface used by higher-level container setup code.
- **Risks:** Header pulls OCI schema include even though function signature does not require schema types.
- **Study notes:** Thin API boundary; behavior details are entirely in `.c`.

## `sources/virtualization-containers/crun/src/libcrun/ring_buffer.c`
- **Purpose:** Non-thread-safe circular buffer with vectored I/O (`readv`/`writev`) for efficient fd-to-fd streaming.
- **Important symbols/config:** `struct ring_buffer {buffer,size,head,tail}`; reserved extra byte to distinguish full vs empty; `ring_buffer_get_read_iov`, `ring_buffer_get_write_iov`, `ring_buffer_read`, `ring_buffer_write`.
- **Dependencies:** `sys/uio.h`, libcrun error/util macros.
- **Integration role:** Used by channel forwarding logic in `utils.c` (`channel_fd_pair`) for nonblocking transport.
- **Risks:** Caller must ensure external synchronization; EIO treated as EOF-like condition; correctness depends on reserved-byte invariant.
- **Study notes:** Focus on head/tail math and two-region iovec layout when wrap-around occurs.

## `sources/virtualization-containers/crun/src/libcrun/ring_buffer.h`
- **Purpose:** Opaque ring buffer API.
- **Important symbols/config:** creation/destruction, read/write, size/space queries; `cleanup_ring_buffer` cleanup attribute helper.
- **Dependencies:** `error.h`, `utils.h` for bool/macros.
- **Integration role:** Shared utility contract for stream-copy subsystems.
- **Risks:** API does not expose thread-safety guarantees; implicit nonblocking fd assumptions come from callers.
- **Study notes:** Keep in mind `ring_buffer_get_size()` returns user-capacity (`size-1` internally).

## `sources/virtualization-containers/crun/src/libcrun/scheduler.c`
- **Purpose:** Applies OCI process scheduler policy/flags and CPU affinity to a pid.
- **Important symbols/config:** `libcrun_set_scheduler`, `libcrun_set_cpu_affinity_from_string`, `libcrun_reset_cpu_affinity_mask`; custom `sched_attr_s`; `syscall_sched_setattr`; scheduler flag mapping (`SCHED_FLAG_*`).
- **Dependencies:** Linux scheduler syscalls/APIs, OCI process schema, cpuset parsing from utils.
- **Integration role:** Runtime process setup after fork/clone, aligning container execution with spec scheduler and cpuset settings.
- **Risks:** String policy/flag parsing failures are hard errors; `SCHED_DEADLINE` requires strict value constraints and privileges; affinity allocation uses dynamic `CPU_ALLOC`.
- **Study notes:** `diagnose_scheduler_failure` is valuable for user-facing validation diagnostics.

## `sources/virtualization-containers/crun/src/libcrun/scheduler.h`
- **Purpose:** Exposes scheduler/affinity setup APIs.
- **Important symbols/config:** `libcrun_set_scheduler`, `libcrun_set_cpu_affinity_from_string`, `libcrun_reset_cpu_affinity_mask`.
- **Dependencies:** `error.h`, `container.h`, `status.h`.
- **Integration role:** Imported by container lifecycle code.
- **Risks:** Header includes more modules than strictly required by function signatures.
- **Study notes:** Public surface is small; behavior complexity is in `.c`.

## `sources/virtualization-containers/crun/src/libcrun/seccomp.c`
- **Purpose:** Generates seccomp BPF from OCI seccomp config, caches filters, opens/copies BPF files, and applies seccomp (including listener fd handoff).
- **Important symbols/config:** `libcrun_generate_seccomp`, `libcrun_apply_seccomp`, `libcrun_open_seccomp_bpf`, `libcrun_copy_seccomp`; checksum cache (`calculate_seccomp_checksum`, `SECCOMP_CACHE_DIR`), cache eviction by directory inode size, seccomp action/operator parsers.
- **Dependencies:** libseccomp (optional), raw seccomp syscall, BLAKE3, filesystem/linkat operations, shared memory (`memfd`+`mmap`) for listener helper coordination, OCI seccomp schema.
- **Integration role:** Security policy pipeline: OCI JSON -> compiled BPF -> cached state dir artifact -> process filter install.
- **Risks:** Feature-gated behavior differs by kernel/libseccomp availability; listener helper logic depends on atomic shared state and timing; cache validity tied to checksum inputs and environment heuristics.
- **Study notes:** Separate mentally into 4 concerns: policy parsing, BPF generation, cache management, runtime installation.

## `sources/virtualization-containers/crun/src/libcrun/seccomp.h`
- **Purpose:** Declares seccomp generation/apply APIs and generation context struct.
- **Important symbols/config:** `libcrun_seccomp_gen_ctx_s` (`container`, `checksum`, `options`, `create`, `from_cache`, `fd`), flags `LIBCRUN_SECCOMP_FAIL_UNKNOWN_SYSCALL`, `LIBCRUN_SECCOMP_SKIP_CACHE`.
- **Dependencies:** OCI schema, container/error types.
- **Integration role:** Common contract across create/start/load flows.
- **Risks:** `fd` ownership explicitly external; misuse can leak descriptors.
- **Study notes:** `libcrun_seccomp_gen_ctx_init` encodes expected init pattern.

## `sources/virtualization-containers/crun/src/libcrun/seccomp_notify.c`
- **Purpose:** Dynamic plugin framework for handling seccomp user notifications.
- **Important symbols/config:** `libcrun_load_seccomp_notify_plugins`, `libcrun_seccomp_notify_plugins`, `libcrun_free_seccomp_notify_plugins`; plugin ABI callbacks (`start`, `handle_request`, `stop`, optional `version`).
- **Dependencies:** `dlopen/dlsym`, seccomp notif ioctls (`SECCOMP_IOCTL_NOTIF_RECV/SEND`), kernel notif size query.
- **Integration role:** Extends runtime with out-of-tree policy handling for trapped syscalls.
- **Risks:** Runtime plugin loading and ABI mismatch; path validation only blocks relative-with-slash, so dlopen search-path semantics matter; plugin return codes must be correct.
- **Study notes:** Request dispatch is sequential across plugins; first handler deciding response controls behavior.

## `sources/virtualization-containers/crun/src/libcrun/seccomp_notify.h`
- **Purpose:** Public seccomp-notify plugin manager API.
- **Important symbols/config:** context forward decl; load/process/free functions; cleanup attribute wrapper.
- **Dependencies:** compile-time feature macros from `config.h`, plugin ABI header.
- **Integration role:** Wiring point for commands that activate seccomp notify handling loops.
- **Risks:** Availability is compile-time dependent (`ENOTSUP` paths at runtime).
- **Study notes:** Header intentionally hides internal context layout.

## `sources/virtualization-containers/crun/src/libcrun/seccomp_notify_plugin.h`
- **Purpose:** Defines plugin ABI and callback typedefs for seccomp notify modules.
- **Important symbols/config:** `libcrun_load_seccomp_notify_conf_s`; handled-state constants (`NOT_HANDLED`, `SEND_RESPONSE`, `DELAYED_RESPONSE`, `SEND_RESPONSE_AND_CONTINUE`); callback typedef signatures.
- **Dependencies:** `linux/seccomp.h`.
- **Integration role:** Contract consumed by both crun and external plugins.
- **Risks:** Include guard name appears unusual (`SECCOMP_NOTIFY_PLUGINPLUGIN_H`), but still functions; ABI version fixed to `1`.
- **Study notes:** Plugins must export `run_oci_seccomp_notify_handle_request`; version callback optional but enforced if present.

## `sources/virtualization-containers/crun/src/libcrun/signals.c`
- **Purpose:** Generated perfect-hash lookup from signal name to numeric signal plus fallback numeric parsing (`str2sig`).
- **Important symbols/config:** `libcrun_signal_in_word_set`, `wordlist` mapping names (including RT ranges), `str2sig`.
- **Dependencies:** gperf-generated table, `utils.h` helpers.
- **Integration role:** Parses CLI/spec signal inputs consistently and fast.
- **Risks:** Generated artifact should not be hand-edited; table depends on expected character set assumptions.
- **Study notes:** Source-of-truth is `.perf`; regenerate with gperf when mapping changes.

## `sources/virtualization-containers/crun/src/libcrun/signals.perf`
- **Purpose:** gperf input definition for signal name/value map and `str2sig` function body template.
- **Important symbols/config:** signal keyword list (standard + RTMIN/RTMAX offsets).
- **Dependencies:** gperf tool in build workflow.
- **Integration role:** Maintained definition used to produce `signals.c`.
- **Risks:** Drift if `.perf` edited without regenerating `.c`.
- **Study notes:** Treat this as canonical mapping data file.

## `sources/virtualization-containers/crun/src/libcrun/status.c`
- **Purpose:** Manages container state directory, `status` JSON read/write, lifecycle cleanup, pid validity checks, and exec fifo synchronization.
- **Important symbols/config:** `get_run_directory`, `libcrun_get_state_directory`, `libcrun_write_container_status`, `libcrun_read_container_status`, `libcrun_container_delete_status`, `libcrun_is_container_running`, `libcrun_check_pid_valid`, fifo helpers.
- **Dependencies:** JSON-C + ocispec json generator, `/proc/<pid>/stat` parsing, filesystem ops (`openat`, `unlinkat`, `mkfifo`, `rename`), util/path helpers.
- **Integration role:** Central persistence and liveness backbone for `create/start/state/delete/exec` operations.
- **Risks:** Manual `/proc/stat` parsing is format-sensitive; recursive delete (`rmdirfd`) handles mounts/EBUSY but is complex; status schema compatibility handled partly via fallbacks.
- **Study notes:** Distinguish persisted metadata correctness from runtime pid validation (start-time guard prevents PID reuse confusion).

## `sources/virtualization-containers/crun/src/libcrun/status.h`
- **Purpose:** Public definitions for container status structs and status management APIs.
- **Important symbols/config:** `libcrun_container_status_t`, `libcrun_container_list_t`; read/write/delete/list/run-check APIs; cleanup macros.
- **Dependencies:** OCI schema include chain, `container.h`, `error.h`.
- **Integration role:** Shared contract across command handlers and runtime internals.
- **Risks:** Consumers must free heap-owned string fields via provided free helpers.
- **Study notes:** API mixes exported/public and internal helpers (`get_run_directory`, fifo functions).

## `sources/virtualization-containers/crun/src/libcrun/string_map.c`
- **Purpose:** Internal string-to-string map abstraction from OCI JSON maps with lookup optimization.
- **Important symbols/config:** `make_string_map_from_json`, `find_string_map_value`, `string_map_get_at`, `string_map_size`, `free_string_map`; optional `hsearch_r` acceleration; sorted+bsearch fallback.
- **Dependencies:** libc search APIs (`hcreate_r/hsearch_r`) when available; OCI `json_map_string_string`.
- **Integration role:** Used for fast annotation/property lookups (e.g., `find_annotation` in utils).
- **Risks:** Map mutability assumptions: sorting/hash init happen lazily, so external mutation would break invariants; no duplicate-key conflict resolution beyond insertion behavior.
- **Study notes:** For small maps (<8), code intentionally skips hash table setup.

## `sources/virtualization-containers/crun/src/libcrun/string_map.h`
- **Purpose:** Opaque string map API declaration.
- **Important symbols/config:** constructor from OCI json map, lookup, indexed access, size, free.
- **Dependencies:** optional `search.h`, OCI schema.
- **Integration role:** Shared utility interface for modules that consume config maps.
- **Risks:** Lifetime ownership on returned pointers tied to map instance.
- **Study notes:** Keep map opaque; no direct mutation API by design.

## `sources/virtualization-containers/crun/src/libcrun/syscalls.h`
- **Purpose:** Compatibility wrappers/constants for newer Linux syscalls and mount APIs.
- **Important symbols/config:** wrappers for `fsopen/fsmount/fsconfig`, `openat2`, `close_range`, `clone3`, `open_tree`, `move_mount`, `mount_setattr`; fallback constants (`RESOLVE_IN_ROOT`, `MOUNT_ATTR_*`, etc.).
- **Dependencies:** kernel syscall numbers/headers with compile-time guards.
- **Integration role:** Single portability layer used by utils and mount/process setup code.
- **Risks:** Runtime `ENOSYS`/`EINVAL` branches must be correctly handled by callers; struct layout must match kernel ABI.
- **Study notes:** Read alongside caller fallbacks (`safe_openat`, proc-opening paths) to understand behavior on older kernels.

## `sources/virtualization-containers/crun/src/libcrun/terminal.c`
- **Purpose:** PTY allocation and terminal mode/size setup for interactive containers.
- **Important symbols/config:** `libcrun_new_terminal`, `libcrun_set_raw`, `libcrun_set_stdio`, `libcrun_terminal_setup_size`, `cleanup_terminalp`.
- **Dependencies:** ptmx/pty APIs (`ptsname_r`, `unlockpt`), termios, ioctl (`TIOCSCTTY`, `TIOCGWINSZ`, `TIOCSWINSZ`).
- **Integration role:** Hooks for `--tty` style execution and attach flows.
- **Risks:** Raw-mode restoration depends on cleanup object lifetime; `libcrun_set_stdio` assumes valid slave pty path.
- **Study notes:** Sequence is allocate pty -> set stdio in child/session -> optionally set raw/size from client side.

## `sources/virtualization-containers/crun/src/libcrun/terminal.h`
- **Purpose:** Terminal helper API declarations.
- **Important symbols/config:** terminal setup functions; `cleanup_terminal` macro.
- **Dependencies:** `termios.h`, container/error include chain.
- **Integration role:** Shared interface for runtime/CLI attach paths.
- **Risks:** `libcrun_set_raw` uses opaque saved status pointer; misuse can leak or skip restore.
- **Study notes:** Cleanup macro is key ergonomic/safety primitive for callers.

## `sources/virtualization-containers/crun/src/libcrun/utils.c`
- **Purpose:** Broad core utility implementation: path safety, file/dir operations, proc access, fd passing, epoll helpers, process execution, security label setup, data copy, base64, id mapping, cpuset parsing, channel forwarding, and misc helpers.
- **Important symbols/config:** high-impact functions include `safe_openat` (+ fallback), `crun_safe_ensure_*`, `mark_or_close_fds_ge_than`, `run_process_with_stdin_timeout_envp`, `libcrun_open_proc_file`, `append_paths`, `cpuset_string_to_bitmask`, `channel_fd_pair_process`, SELinux/AppArmor setters.
- **Dependencies:** extensive Linux syscalls/fs/proc/security interfaces, `syscalls.h` wrapper layer, ring buffer module, json-c parser, passwd/group APIs.
- **Integration role:** Foundational substrate used by nearly all higher-level libcrun modules.
- **Risks:** Large surface area and many conditional fallbacks increase edge-case complexity; security-sensitive path resolution and fd handling are correctness-critical; static cached globals (SELinux/AppArmor/pagesize/openat2 support) are process-wide assumptions.
- **Study notes:** Best studied by domains: filesystem safety, process/fd lifecycle, security label handling, IPC/socket helpers, and buffering/epoll transport.

## `sources/virtualization-containers/crun/src/libcrun/utils.h`
- **Purpose:** Central utility header exposing macros, cleanup attributes, inline helpers, and public utility APIs.
- **Important symbols/config:** memory wrappers (`xmalloc/xrealloc`), cleanup macros, error-path helpers, proc fd path helpers, process status helpers, path/string helpers, channel/ring abstractions, function declarations matching `utils.c`.
- **Dependencies:** core libc/sys headers, OCI schema, container/error types.
- **Integration role:** Ubiquitous include providing common idioms and contracts across libcrun.
- **Risks:** Very broad header couples many modules; inline helpers/macros can hide side effects if misused.
- **Study notes:** Learn cleanup attribute conventions first (`cleanup_close`, `cleanup_free`, etc.); they shape most control-flow/resource patterns in this codebase.

