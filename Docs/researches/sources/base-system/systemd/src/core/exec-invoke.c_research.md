# Research: sources/base-system/systemd/src/core/exec-invoke.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/src/core/exec-invoke.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/src/core/exec-invoke.c/chunk-ef565a7f097d-00001-of-00002_research.md` |
| 2 | 262144-284486 | `Docs/researches/chunks/sources/base-system/systemd/src/core/exec-invoke.c/chunk-ef565a7f097d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ef565a7f097d-00001-of-00002`

## `sources/base-system/systemd/src/core/exec-invoke.c` (chunk `00001/00002`)

### Purpose
This chunk contains most of systemd’s service process setup pipeline before `execve()`: stdio wiring, identity/group handling, environment construction, namespace/sandbox preparation, filesystem/runtime directory setup, PAM/keyring integration, and early execution policy application.

### Important symbols and configuration
- Core entrypoint in this chunk: `exec_invoke(...)` (partial; ends mid-function).
- Stdio/logging helpers:
  - `setup_input()`, `setup_output()`, `connect_logger_as()`, `connect_journal_socket()`, `maybe_inherit_stdout_from_stdin()`.
  - Handles `ExecInput`/`ExecOutput` modes (`TTY`, `FILE`, `SOCKET`, `NAMED_FD`, `JOURNAL`, etc.).
- Spawn confirmation path:
  - `ask_for_confirmation()`, `setup_confirm_stdio()`, `confirm_spawn_disabled()`.
- Identity/group/cap bits:
  - `get_supplementary_groups()`, `enforce_groups()`, `enforce_user()`, `set_securebits()`.
- PAM path (`#if HAVE_PAM`):
  - `setup_pam()` plus PAM conversation callback `ask_password_conv()`.
- Seccomp/sandbox toggles (`#if HAVE_SECCOMP`):
  - `context_has_seccomp()`, `context_has_no_new_privileges()`, and many `apply_*` filters.
- Filesystem and namespace setup:
  - `setup_exec_directory()`, `apply_exec_quotas()`, `compile_bind_mounts()`, `compile_symlinks()`, `apply_mount_namespace()`.
  - Namespace orchestration in `setup_delegated_namespaces()` and userns logic in `setup_private_users()`.
- Env construction:
  - `build_environment()`, `build_pass_environment()`, `setup_term_environment()`.
- Constants/macros worth tracking:
  - `IDLE_TIMEOUT_USEC`, `SNDBUF_SIZE`.
  - Project quota ID range: `PROJ_ID_MIN/MAX`, `PROJ_ID_CLAMP_INTO_QUOTA_RANGE`.
  - `exec_directory_env_name_table` mapping directory types to env vars (`STATE_DIRECTORY`, `CACHE_DIRECTORY`, etc.).

### Dependencies
Heavy cross-subsystem coupling to:
- cgroup management (`cgroup*.h`, pressure/PSI paths),
- namespace/mount tooling (`namespace-util.h`, `mount-util.h`, `setup_namespace()`),
- LSM/MAC backends (SELinux/SMACK/AppArmor),
- PAM, seccomp, libbpf, keyring, dynamic-user, credentials, journald stream protocol,
- filesystem quota/project-ID helpers.

Most behavior is compile-time gated by `HAVE_PAM`, `HAVE_SECCOMP`, `HAVE_LIBBPF`, `ENABLE_SMACK`, `HAVE_SELINUX`, `HAVE_APPARMOR`, `ENABLE_UTMP`.

### Integration role
`exec_invoke()` is the central per-command launcher path used by systemd core execution. It assembles runtime state (`ExecContext`, `ExecParameters`, `ExecRuntime`, `CGroupContext`), applies policy/sandboxing, then transitions to executable lookup and final process handoff. This chunk reaches executable resolution and fd hygiene stages but is truncated before the final tail of execution.

### Risks and sharp edges
- Ordering-sensitive privilege transitions (groups, UID/GID, caps, securebits, PAM side effects).
- Complex fallback behavior (e.g., seccomp unavailable, namespace permission limits) can silently degrade isolation in some branches.
- FD lifecycle is intricate (`add_shifted_fd`, repeated close passes, helper subprocesses); leak/double-close regressions are easy.
- DynamicUser/private directory migration and idmapped ownership logic are subtle and stateful.
- Quota setup uses project IDs with collision/retry logic; quota/accounting toggles have edge-case behavior.
- Namespace delegation split into two passes (`delegate=false/true`) is easy to misread and break.

### Study notes
- This is only chunk 1/2; final exec path and cleanup/error unwind are incomplete here.
- For full understanding, read alongside:
  - `src/core/execute.[ch]` (types/flags consumed here),
  - `src/core/namespace.c` (`setup_namespace()` behavior),
  - `src/shared/seccomp-util.c`, `cgroup-setup.c`, `dynamic-user.c`, `exec-credential.c`.
- When reviewing changes, validate invariants around:
  - `needs_sandboxing`, `needs_setuid`, namespace delegation decisions,
  - `user_lookup_fd` signaling back to PID 1,
  - stdio mode interactions with journal stream detection (`JOURNAL_STREAM=`).

### Chunk 2: `chunk-ef565a7f097d-00002-of-00002`

## File: [sources/base-system/systemd/src/core/exec-invoke.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/core/exec-invoke.c) (chunk `ef565a7f097d-00002-of-00002`)

### Purpose in this chunk
This tail section is the final pre-`execve()` pipeline. It hardens process state (FDs, caps, MAC, seccomp/BPF, env, argv), signals readiness to the manager (`exec_fd` hot + handoff timestamp), then performs `fexecve_or_execve()` and maps failures to specific `EXIT_*` codes.

### Important symbols and configuration flow
- `close_all_fds()`, `pack_fds()`, `flag_fds()`: canonicalize inherited/passed FDs before launch.
- `needs_sandboxing`, `needs_setuid`: major control gates for security and identity transitions.
- `context->restrict_realtime` + `context->rlimit[RLIMIT_RTPRIO]`: conditional forced `RLIMIT_RTPRIO=0`.
- Capability state:
  - `context->capability_bounding_set` (`bset`)
  - `capability_bounding_set_drop()`
  - `capability_ambient_set_apply(..., also_inherit)`
  - seccomp privilege bridge via `PR_SET_KEEPCAPS`, temporary `CAP_SYS_ADMIN`/`CAP_SETPCAP`.
- Identity transition: `enforce_user(context, uid, capability_ambient_set)`.
- Root/cwd:
  - `apply_root_directory(...)` before losing privilege.
  - `apply_working_directory(...)` after namespace rearrangements.
- MAC/LSM hooks (compile-time and runtime gated):
  - SMACK: `setup_smack(...)`
  - SELinux: `sym_setexeccon_raw(...)`
  - AppArmor: `sym_aa_change_onexec(...)`
- Secure execution toggles:
  - securebits via `prctl(PR_GET_SECUREBITS/PR_SET_SECUREBITS)`
  - `PR_SET_NO_NEW_PRIVS`
- Seccomp/BPF hardening sequence:
  - address families, W^X, realtime, suid/sgid, namespaces, sysctl, kernel modules/logs, clock, devices, syscall arch, personality lock, syscall log
  - filesystem restriction (`apply_restrict_filesystems`) under `HAVE_LIBBPF`
  - syscall filter (`apply_syscall_filter`) kept very late.
- Env/argv shaping:
  - `strv_env_delete()` for `unset_environment`
  - `replace_env_argv()` unless `EXEC_COMMAND_NO_ENV_EXPAND`
  - optional shell wrapping via `EXEC_COMMAND_VIA_SHELL` + `-c`.
- Manager handoff:
  - `exec_fd_mark_hot(..., true)` then `send_handoff_timestamp(...)`
  - rollback hot mark on failure paths.
- Final exec: `fexecve_or_execve(...)`; on failure set `EXIT_EXEC`.

### Dependencies and external interfaces
- Linux kernel APIs: `prctl`, `setrlimit`, capability semantics, `execve`.
- LSM integrations: SELinux/AppArmor/SMACK (feature-flagged with `#if`).
- Seccomp/libbpf optional subsystems (`HAVE_SECCOMP`, `HAVE_LIBBPF`).
- systemd internal exec/sandbox helpers (`apply_*`, capability helpers, env/strv utilities, logging, exit-status mapping).

### Integration role
This code is the last-mile boundary between systemd’s unit execution policy model (`context`, `params`, command flags) and the launched payload process. It enforces unit-level sandbox/capability settings and provides parent-process synchronization semantics around successful `execve`.

### Risks and fragile points
- Ordering-sensitive security logic: wrong ordering can retain excess privileges or break launch.
- Temporary privilege retention for seccomp setup is subtle; cleanup paths must always run.
- Ambient capability behavior across UID changes is easy to regress.
- `EXEC_COMMAND_VIA_SHELL` uses joined command text; behavior depends on shell parsing expectations.
- Many conditional branches (`HAVE_*`, runtime `use_*`) mean security posture varies by build/runtime environment.
- Hot-mark/handoff rollback correctness is critical to avoid manager false positives.

### Study notes
- Verify this chunk alongside earlier setup code for full invariants (`needs_sandboxing`, `capability_ambient_set` derivation, fd lists).
- Map each `EXIT_*` to user-visible unit failure diagnostics.
- Build a sequence diagram of: caps/UID transitions, MAC application, seccomp finalization, manager handoff, exec.
- For audits, focus on “privilege gained temporarily” and “must-run cleanup” edges.
