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
