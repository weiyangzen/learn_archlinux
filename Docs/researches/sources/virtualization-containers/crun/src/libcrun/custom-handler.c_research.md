# Research: sources/virtualization-containers/crun/src/libcrun/custom-handler.c

Source group: `group-029461-87ca7e80d197`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/src/libcrun/container.c`

- **Purpose**
  - Core lifecycle engine for OCI containers in `crun`: load spec, create/run/start/exec/state/update/delete, process sync, hooks, cgroups, seccomp, terminal I/O, checkpoint/restore integration, and feature/spec reporting.

- **Important symbols/config**
  - `struct container_entrypoint_s`: per-container runtime wiring (sync socket, seccomp fds, console fds, hooks fds, custom handler).
  - Sync protocol: `SYNC_SOCKET_*` enums + `sync_socket_wait_sync()` / `sync_socket_send_sync()`.
  - Main flows:
    - `libcrun_container_run_internal()` (heavy orchestrator),
    - `container_init()` + `container_init_setup()` (child-side init + `execv`),
    - `wait_for_process()` (epoll/signalfd loop, terminal relay, notify socket, seccomp notify plugins).
  - Lifecycle APIs: `libcrun_container_run/create/start/exec/update/delete/pause/unpause/checkpoint/restore/state`.
  - Feature/spec APIs: `libcrun_container_get_features()`, `libcrun_container_spec()`.
  - Default OCI spec template: `spec_file` + `spec_*` fragments.
  - Security sequencing split by `no_new_privileges` in `apply_security_settings()` and `container_init()`.

- **Dependencies**
  - Internal modules: `linux.*`, `cgroup.*`, `status.*`, `terminal.*`, `seccomp.*`, `seccomp_notify.*`, `scheduler.*`, `mempolicy.*`, `custom-handler.*`, `io_priority.*`, `utils.*`.
  - External libs/syscalls: `json-c` generator/parser, optional `libseccomp`, `systemd sd_notify`, capabilities, epoll/signalfd, namespaces/cgroups.

- **Integration role**
  - Central coordination point binding parsed OCI spec + runtime context + low-level Linux primitives.
  - Calls handler plugins at configuration/run/exec points and emits lifecycle state used by CLI/API surfaces.

- **Risks**
  - Very high complexity and multi-phase sync ordering; handshake regressions can deadlock or desync parent/child.
  - Many best-effort error releases (especially around fd-close and post-seccomp paths) can hide secondary failures.
  - Security-sensitive ordering (caps, LSM labels, seccomp, chdir, uid/gid mapping) is brittle under refactors.
  - `cleanup_struct_features_free` counterpart in header does not free all allocated fields (possible leaks in feature output path).

- **Study notes**
  - Trace run path in this order: `libcrun_container_run[_internal]` → `libcrun_run_linux_container` → `container_init`.
  - Track sync phases (`sync 1..4`) alongside cgroup enter/finalize and hooks (`prestart/create/start/poststart/poststop`).
  - Compare `run` vs `create+start` vs `exec` for timing differences of hooks, seccomp, and notify behavior.

---

## `sources/virtualization-containers/crun/src/libcrun/container.h`

- **Purpose**
  - Public/internal API contract for container lifecycle and context structures.

- **Important symbols/config**
  - `libcrun_context_s`: runtime invocation settings (state root, id, bundle, logging callback, cgroup mode flags, handler, detach, fd preservation).
  - `libcrun_container_s`: parsed OCI spec + host/container uid/gid + annotations + config source.
  - Option flags:
    - `LIBCRUN_RUN_OPTIONS_PREFORK`, `LIBCRUN_RUN_OPTIONS_KEEP`
    - `LIBCRUN_CREATE_OPTIONS_PREFORK`
  - Feature schema structs: `features_info_s` and nested Linux/seccomp/cgroup/annotations info.
  - Exec options: `libcrun_container_exec_options_s`.
  - Checkpoint/restore options: `libcrun_checkpoint_restore_t`.

- **Dependencies**
  - Generated OCI schema types, `error.h`, `string_map.h`.

- **Integration role**
  - Defines ABI-facing signatures used across CLI command handlers and OS-specific implementation files.

- **Risks**
  - Manual cleanup helper `cleanup_struct_features_free()` is incomplete vs allocations done in `container.c` (potential memory leaks and asymmetry).
  - Public struct-size pattern (`struct_size`) in exec options requires strict caller correctness.

- **Study notes**
  - Useful as a map before reading `container.c`: nearly every major function there is declared here.
  - Pay attention to which APIs are public (`LIBCRUN_PUBLIC`) vs helper-only declarations.

---

## `sources/virtualization-containers/crun/src/libcrun/criu.c`

- **Purpose**
  - CRIU-backed checkpoint/restore implementation for Linux containers (compiled only with `HAVE_CRIU && HAVE_DLOPEN`).

- **Important symbols/config**
  - Dynamic wrapper `libcriu_wrapper_s` around `libcriu.so.2` symbols (`load_wrapper()`), with runtime optional APIs for compatibility.
  - Minimum version gate: `LIBCRIU_MIN_VERSION 31500`.
  - Checkpoint entry: `libcrun_container_checkpoint_linux_criu()`.
  - Restore entry: `libcrun_container_restore_linux_criu()`.
  - CRIU config selection: annotation `org.criu.config`, fallback `/etc/criu/crun.conf` then `/etc/criu/runc.conf`.
  - External namespace keys: `extRootNetNS`, `extRootPidNS`.
  - Descriptor persistence: `descriptors.json` for stdio reconnection.
  - Log helpers: `show_criu_log()` for error excerpts.

- **Dependencies**
  - CRIU C API via dynamic loading, container/status/cgroup helpers, mount/path utilities, namespace logic.

- **Integration role**
  - Invoked from container lifecycle checkpoint/restore calls in `container.c`.
  - Bridges OCI mount/ns/cgroup model into CRIU-specific configuration.

- **Risks**
  - Restore/checkpoint only for root (`geteuid()==0`), strict environmental assumptions.
  - Heavy mount/ns/cgroup path rewriting; mis-resolution can break restore correctness.
  - Runtime CRIU/library version/API drift handled partially; some capability gaps only fail at runtime.
  - Multiple filesystem side effects (bind mount temp root, descriptors/log files) increase cleanup failure surface.

- **Study notes**
  - Read in two passes: wrapper loading/version handling, then checkpoint/restore flow details.
  - Focus on how external bind mounts, masked paths, and shared namespaces are mapped to CRIU knobs.

---

## `sources/virtualization-containers/crun/src/libcrun/criu.h`

- **Purpose**
  - Thin declaration layer for CRIU checkpoint/restore hooks with compile-time fallback stubs.

- **Important symbols/config**
  - Real declarations under `HAVE_CRIU && HAVE_DLOPEN`.
  - Inline stub implementations otherwise return explicit “compiled without CRIU support” errors.

- **Dependencies**
  - `container.h`, `error.h`, `utils.h`, build-time feature macros.

- **Integration role**
  - Keeps callers buildable regardless of CRIU feature availability.

- **Risks**
  - Behavior differs by build flags; operational capabilities depend on packaging/build config, not just runtime arguments.

- **Study notes**
  - Check this first when checkpoint/restore commands are unexpectedly unavailable.

---

## `sources/virtualization-containers/crun/src/libcrun/custom-handler.c`

- **Purpose**
  - Plugin/handler manager for alternate container execution backends (e.g., wasm/libkrun/mono/spin) and dynamically loaded handler shared objects.

- **Important symbols/config**
  - `custom_handler_manager_s`: handler table + optional `dlopen` handles.
  - Static handler registry `static_handlers[]` gated by build flags (`HAVE_WASMTIME`, `HAVE_WASMEDGE`, etc.).
  - Loader paths:
    - `libcrun_handler_manager_create()`
    - `libcrun_handler_manager_load_directory()` + `handler_manager_add_so()`.
  - Selection logic:
    - explicit `run.oci.handler` / global `context->handler`,
    - automatic probing via `can_handle_container`.
  - Sandbox bypass: skips handlers for Kubernetes sandbox containers (`io.kubernetes.cri.container-type=sandbox`).

- **Dependencies**
  - `dlopen/dlsym` (optional), container annotations, utility alloc/path helpers.

- **Integration role**
  - Called by container run/exec/update paths to attach custom behavior and optional OCI config mutation.

- **Risks**
  - Dynamic plugin ABI mismatch can fail at load time.
  - Global handler override protection (`EACCES`) can surprise callers expecting per-spec override.
  - Auto-detection order depends on registration ordering.

- **Study notes**
  - Correlate with `custom-handler.h` vtable and `container.c` call sites (`modify_oci_configuration`, `run_func`, `exec_func`, `close_fds`).

---

## `sources/virtualization-containers/crun/src/libcrun/custom-handler.h`

- **Purpose**
  - Defines handler plugin vtable ABI and manager API.

- **Important symbols/config**
  - `struct custom_handler_s` function table:
    - lifecycle (`load/unload`),
    - execution (`run_func`, `exec_func`),
    - config hooks (`configure_container`, `modify_oci_configuration`),
    - detection (`can_handle_container`),
    - fd policy (`close_fds`).
  - `custom_handler_instance_s` wraps selected vtable + cookie.
  - Cleanup macro `cleanup_custom_handler_instance` auto-calls `unload`.

- **Dependencies**
  - Container context/types, error + utility macros.

- **Integration role**
  - Contract consumed by builtin and dynamically loaded handlers and by container lifecycle code.

- **Risks**
  - `cleanup_custom_handler_instancep` calls `vtable->unload` without NULL-check for the function pointer itself (assumes handlers always provide it).

- **Study notes**
  - Treat this as the plugin ABI spec; verify each handler implements required callbacks consistently.

---

## `sources/virtualization-containers/crun/src/libcrun/ebpf.c`

- **Purpose**
  - Builds/loads/queries eBPF cgroup-device programs for device access control.

- **Important symbols/config**
  - Program builder: `bpf_program_new/append/init_dev/append_dev/complete_dev`.
  - Load/attach path: `libcrun_ebpf_load()` → `ebpf_attach_program()` with replace/multi-attach handling.
  - Query/read helpers: `libcrun_ebpf_query_cgroup_progs()`, `libcrun_ebpf_read_program()`.
  - Compare helper: `libcrun_ebpf_cmp_programs()`.
  - Memory lock handling: `bump_memlock()` fallback for pre-5.11 kernels.
  - Conditional syscall shim when libc lacks `bpf()` wrapper.

- **Dependencies**
  - Linux `bpf` UAPI (`linux/bpf.h`), cgroup fd operations, resource limits, generic utils/error plumbing.

- **Integration role**
  - Lower-level primitive likely used by cgroup/device enforcement code to realize OCI Linux device rules.

- **Risks**
  - Kernel feature variance (`BPF_F_REPLACE`, attach semantics) creates compatibility branches.
  - Concurrency/race handling around replacing existing programs is best-effort with retry limits.
  - Silent no-op patterns when `HAVE_EBPF` is off become runtime “not supported” errors.

- **Study notes**
  - Understand instruction generation in `bpf_program_append_dev()` first; then inspect attach/replace logic.

---

## `sources/virtualization-containers/crun/src/libcrun/ebpf.h`

- **Purpose**
  - Public declarations for eBPF program construction and lifecycle APIs.

- **Important symbols/config**
  - Paths: `SYS_FS_BPF`, `CRUN_BPF_DIR`.
  - Opaque `struct bpf_program`.
  - API set mirrors `ebpf.c` (builder + load/read/query/compare).

- **Dependencies**
  - OCI schema types, error/container headers, stdlib headers.

- **Integration role**
  - Shared interface for whichever module composes/applies device cgroup filters.

- **Risks**
  - Header exposes functionality regardless of build support; callers must handle runtime errors from non-eBPF builds.

- **Study notes**
  - Pair with `ebpf.c` compile-time guards to understand actual availability.

---

## `sources/virtualization-containers/crun/src/libcrun/error.c`

- **Purpose**
  - Central error object lifecycle and logging subsystem (stderr/file/syslog/journald, text/json formats, verbosity control).

- **Important symbols/config**
  - Error APIs: `libcrun_make_error()`, `crun_error_wrap()`, `crun_error_release()`, `crun_error_get_errno()`.
  - Logging setup: `libcrun_init_logging()`, `libcrun_set_log_format()`, `libcrun_set_verbosity()`.
  - Output handlers: `log_write_to_stderr/stream/syslog/journald`.
  - Global output function pointer managed by `crun_set_output_handler()` (used by container sync logging redirection).
  - JSON log formatter: `make_json_error()`.

- **Dependencies**
  - `json-c` generator, optional `systemd` journald APIs, libc syslog/time/stdio.

- **Integration role**
  - Shared error propagation contract across libcrun; logging hooks are reused for parent/child sync messaging in container startup.

- **Risks**
  - Global mutable logger state (`output_handler`, `output_verbosity`, `log_format`) is process-wide and can be sensitive in multi-operation contexts.
  - `libcrun_make_error` return convention (`-status-1`) is nonstandard and easy to misuse by new contributors.

- **Study notes**
  - If debugging confusing startup failures, inspect how `container.c` temporarily redirects logs to sync socket using this module’s handler abstraction.

