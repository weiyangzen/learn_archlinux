# Research: sources/base-system/sudo/src/intercept.exp.in

Source group: `group-008396-7da93123e901`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/src/exec_ptrace.c`

- **Purpose**: Linux ptrace+seccomp implementation for exec interception and subcommand control. It traps `execve`/`execveat`, reads target args/env from tracee memory, runs policy checks, optionally rewrites syscall arguments, and can deny by forcing syscall failure.
- **Important symbols/config**: `set_exec_filter()`, `exec_ptrace_seize()`, `exec_ptrace_stopped()`, `ptrace_intercept_execve()`, `exec_ptrace_fix_flags()`, `exec_ptrace_intercept_supported()`. Compile-time gates: `HAVE_PTRACE_INTERCEPT`, `SECCOMP_AUDIT_ARCH_COMPAT`, `HAVE_PROCESS_VM_READV`, arch-specific syscall/register macros from `exec_ptrace.h`.
- **Dependencies**: Kernel ptrace/seccomp/prctl/waitpid APIs, `/proc/<pid>` links/files, intercept policy flow (`intercept_check_policy`, `intercept_closure`), sudo debug/logging and command flags.
- **Integration role**: Called by PTY monitor path when child stops with ptrace events; enforces `CD_INTERCEPT` / `CD_LOG_SUBCMDS` behavior and handles fallback when tracing unavailable/already occupied.
- **Risks**: Arch/ABI edge cases (compat 32-on-64, MIPS special handling), brittle memory rewriting near stack pointer/red-zone assumptions, TOCTOU between pre/post-exec verification, dependence on `/proc` and kernel seccomp action support.
- **Study notes**: Follow flow `PTRACE_EVENT_SECCOMP -> ptrace_intercept_execve -> policy -> optional rewrite -> continue/deny`; separately track “read/write tracee memory” helpers and compat packing logic for argv pointers.

## FILE: `sources/base-system/sudo/src/exec_ptrace.h`

- **Purpose**: Architecture abstraction layer for ptrace register access and seccomp syscall matching.
- **Important symbols/config**: `struct sudo_ptrace_regs`, `reg_*`/`compat_reg_*` getters/setters, `SECCOMP_AUDIT_ARCH*`, `COMPAT_execve*`, `WORDALIGN`, `LONGALIGN`.
- **Dependencies**: Linux kernel/user headers (`ptrace`, `audit`, `seccomp`, `asm/unistd`, arch register structs).
- **Integration role**: Provides all low-level register/syscall portability needed by `exec_ptrace.c`.
- **Risks**: Heavy macro complexity; duplicated default setter blocks (maintenance smell); architecture-specific assumptions can silently break interception semantics.
- **Study notes**: Read per-arch blocks first (x86_64/aarch64/mips/powerpc/s390), then compat sections, then fallback setter macros.

## FILE: `sources/base-system/sudo/src/exec_pty.c`

- **Purpose**: Main PTY execution engine: forks monitor, shuttles I/O between user tty and command pty, handles job-control signals, logging, and backchannel coordination.
- **Important symbols/config**: `exec_pty()`, `pty_setup()/pty_finish()/pty_cleanup()`, `read_callback()/write_callback()`, `signal_cb_pty()`, `handle_sigchld_pty()`, backchannel `CMD_*` message flow.
- **Dependencies**: Event framework (`sudo_ev_*`), PTY allocator (`get_pty`), monitor (`exec_monitor`), plugin logging hooks (`log_ttyin/out/std*`), ptrace module (`exec_ptrace_seize`, `exec_ptrace_stopped`).
- **Integration role**: Central runtime path for interactive commands and I/O logging; bridges front-end sudo state with monitor child and optional intercept subsystem.
- **Risks**: Signal/job-control race windows, terminal mode restoration correctness, revoked tty handling, complex state transitions when monitor/command stop/exit.
- **Study notes**: Track three channels separately: data path (pty/user pipes), control path (backchannel CMD messages), and signal path (evented forwarding/suspension logic).

## FILE: `sources/base-system/sudo/src/get_pty.c`

- **Purpose**: Cross-platform PTY allocation helper with multiple backend strategies.
- **Important symbols/config**: `get_pty()` variants under `HAVE_OPENPTY`, `HAVE__GETPTY`, `HAVE_GRANTPT`, legacy BSD scanning.
- **Dependencies**: libc/PTTY APIs (`openpty`, `_getpty`, `grantpt`, `unlockpt`, `ptsname`), ownership/perms (`chown`, `chmod`, optional `revoke`).
- **Integration role**: Supplies leader/follower fds and pty path used by `exec_pty`.
- **Risks**: Platform divergence, permission/group ownership differences (`tty` group may not exist), legacy path probing complexity.
- **Study notes**: Behavior is compile-time selected; runtime semantics in `exec_pty` assume successful leader/follower pair and path ownership update.

## FILE: `sources/base-system/sudo/src/hooks.c`

- **Purpose**: In-process hook registry/dispatcher for env operations (`setenv`, `putenv`, `getenv`, `unsetenv`) used by plugins.
- **Important symbols/config**: `register_hook()`, `deregister_hook()`, `process_hooks_*()`; per-hook SLISTs; return protocol `SUDO_HOOK_RET_*`.
- **Dependencies**: Plugin ABI types from `sudo_plugin.h` and internal plugin glue.
- **Integration role**: Lets policy/io/audit plugins intercept environment mutation/lookups consistently.
- **Risks**: No locking (assumes safe call context), hook ordering is LIFO insert-at-head, callbacks must avoid recursion into same env API (explicit comments warn).
- **Study notes**: Version-gates only major hook API; unknown hook types return nonfatal code (`1`) vs hard error (`-1`) for version mismatch.

## FILE: `sources/base-system/sudo/src/intercept.exp.in`

- **Purpose**: Export list template for intercept shared object symbols.
- **Important symbols/config**: exec-family intercept targets: `execl`, `execle`, `execlp`, `execv`, `execve`, `execvp`, `system`.
- **Dependencies**: Build substitution `@INTERCEPT_EXP@`.
- **Integration role**: Controls symbol visibility/override behavior for intercept preload library.
- **Risks**: Missing/extra exported wrappers directly affect interception coverage.
- **Study notes**: Keep aligned with actual wrapper implementations and platform linker export mechanisms.

## FILE: `sources/base-system/sudo/src/intercept.pb-c.c`

- **Purpose**: Generated protobuf-c runtime bindings/descriptors for intercept protocol.
- **Important symbols/config**: `*_init`, `*_pack`, `*_unpack`, `*_free_unpacked`, and descriptors for `InterceptRequest/Response`, hello, policy check/accept/reject/error.
- **Dependencies**: `protobuf-c` library and generated header.
- **Integration role**: Serialization layer for IPC between `sudo_intercept.so` and sudo core.
- **Risks**: Generated artifact drift if `.proto` changes without regeneration; oneof field handling correctness depends on protoc/protobuf-c compatibility.
- **Study notes**: Do not hand-edit; inspect descriptors to confirm wire field numbers and oneof mapping.

## FILE: `sources/base-system/sudo/src/intercept.proto`

- **Purpose**: Canonical wire protocol definition for intercept handshake and policy checks.
- **Important symbols/config**: `InterceptHello` -> `HelloResponse` (token, port, `log_only`), `PolicyCheckRequest` (command/cwd/argv/envp/intercept_fd), `InterceptResponse` oneof accept/reject/error.
- **Dependencies**: protobuf v3 syntax and codegen toolchain.
- **Integration role**: Contract between injected intercept client and sudo policy server path.
- **Risks**: Field-number stability is critical; comments note host-byte-order size prefix outside protobuf payload.
- **Study notes**: Distinguish transport framing (external 32-bit length) from protobuf body.

## FILE: `sources/base-system/sudo/src/limits.c`

- **Purpose**: Resource-limit lifecycle management for sudo and executed commands (unlimit/restoration/policy overrides/core-dump controls).
- **Important symbols/config**: `unlimit_sudo()`, `restore_limits()`, `disable_coredump()`, `unlimit_nproc()/restore_nproc()`, `parse_policy_rlimit()`, `set_policy_rlimits()`, `serialize_rlimits()`.
- **Dependencies**: `getrlimit/setrlimit`, Linux `prctl(PR_SET_DUMPABLE)`, policy-provided rlimit strings.
- **Integration role**: Protects sudo runtime from restrictive user limits; reapplies intended limits before exec/session finalization.
- **Risks**: Complex fallback behavior across OSes/containers, potential limit clamping surprises, Linux-specific nproc/coredump semantics.
- **Study notes**: `saved_limits[]` is the core table; most behavior is data-driven via per-resource override/min/fallback/policy flags.

## FILE: `sources/base-system/sudo/src/load_plugins.c`

- **Purpose**: Load/qualify/validate/register sudo plugins from config, including default sudoers fallback and hook/event wiring.
- **Important symbols/config**: `sudo_load_plugins()`, `sudo_load_plugin()`, `sudo_qualify_plugin()`, `sudo_insert_plugin()`, `sudo_plugin_try_to_clone()`, `sudo_register_hooks()`, `sudo_init_event_alloc()`.
- **Dependencies**: `sudo_conf` plugin list/dirs/debug config, DSO loader (`sudo_dso_*`), plugin ABI structures/version checks.
- **Integration role**: Bootstraps policy/io/audit/approval plugin graph used by the rest of sudo execution flow.
- **Risks**: Duplicate plugin handling relies on optional `_clone` symbol; only one policy plugin permitted; partial load failures can change operational mode.
- **Study notes**: Pay attention to fallback logic when no policy plugin is configured and to sudoers_policy/sudoers_audit option handoff.

## FILE: `sources/base-system/sudo/src/net_ifs.c`

- **Purpose**: Collect local network interface address/netmask pairs for policy context.
- **Important symbols/config**: `get_net_ifs(char **addrinfo_out)` with multiple implementations (`getifaddrs`, `SIOCGLIFCONF`, `SIOCGIFCONF`, stub).
- **Dependencies**: platform socket/ioctl interface inventory APIs; `sudo_conf_probe_interfaces()` gate.
- **Integration role**: Supplies serialized network identity string used by command settings/policy evaluation.
- **Risks**: High platform branching complexity; buffer sizing and ioctl semantics vary; ignores down/loopback/unspecified addresses by design.
- **Study notes**: Each backend converges to same output format: space-separated `addr/mask` entries.

## FILE: `sources/base-system/sudo/src/openbsd.c`

- **Purpose**: OpenBSD-specific OS init shim.
- **Important symbols/config**: `os_init()` sets `malloc_options = "S"` under `SUDO_DEVEL`, then calls `os_init_common()`.
- **Dependencies**: OpenBSD malloc behavior and common init path.
- **Integration role**: Minimal platform hook for startup hardening/debug behavior.
- **Risks**: Very low; mainly dev-mode allocator behavior differences.
- **Study notes**: Tiny file, mostly compile-time specialization.

## FILE: `sources/base-system/sudo/src/parse_args.c`

- **Purpose**: CLI parser and mode resolver for sudo/sudoedit; builds settings/env additions and normalized command argv.
- **Important symbols/config**: `parse_args()`, `sudo_settings[]` mapping (indexes tied to `ARG_*`), mode/flag constants, long/short option tables, shell/sudoedit argv rewrite logic, help/usage handlers.
- **Dependencies**: getopt long support, network interface discovery (`get_net_ifs`), config (`sudo_conf_max_groups`, plugin dir), ptrace capability probes.
- **Integration role**: Entry-point normalization feeding policy plugin and execution layer with parsed settings, env, target command, and operational mode.
- **Risks**: Complex mutual-exclusion rules, optional-arg `-h` ambiguity handling, mode-dependent validity checks, shell escaping behavior may differ from user expectations.
- **Study notes**: Read in phases: option scan (with env interleaving), mode resolution/validation, argv rewrites (`MODE_SHELL`, `MODE_EDIT`), final settings export.

## FILE: `sources/base-system/sudo/src/preload.c`

- **Purpose**: Registers statically linked symbol tables for DSO lookup when using static sudoers plugin build.
- **Important symbols/config**: `preload_static_symbols()`, preload tables for `SUDO_DSO_DEFAULT` and `_PATH_SUDOERS_PLUGIN`, optional GSS symbol preload.
- **Dependencies**: `STATIC_SUDOERS_PLUGIN`, `sudo_dso_preload_table()`, static plugin symbol exports.
- **Integration role**: Enables plugin/symbol resolution without dynamic shared-object loading in static builds.
- **Risks**: Symbol table drift if plugin exports change; static-only path may receive less runtime coverage.
- **Study notes**: Keep preload symbol names aligned with plugin struct symbols and optional Kerberos entrypoints.

