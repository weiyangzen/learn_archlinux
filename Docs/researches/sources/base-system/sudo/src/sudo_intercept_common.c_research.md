# Research: sources/base-system/sudo/src/sudo_intercept_common.c

Source group: `group-008397-e7cd704e2027`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/src/preserve_fds.c`
- **Purpose:** Manage a list of file descriptors that must survive bulk `closefrom()` cleanup.
- **Key symbols/config:** `add_preserved_fd()`, `closefrom_except()`, `parse_preserved_fds()`, `struct preserved_fd{lowfd,highfd,flags}`.
- **Dependencies:** `fcntl`, `dup/dup2`, `closefrom`, `TAILQ`, sudo bit helpers (`sudo_setbit`, `sudo_isset`), debug/fatal helpers.
- **Integration role:** Used from command setup (`command_details.preserved_fds`) so policy-provided or internal FDs (e.g., execfd) are preserved safely across exec preparation.
- **Risks:** Complex FD relocation logic; Apple path sets `FD_CLOEXEC` instead of closing (intentional workaround); malformed preserve list parsing logs errors and may partially apply.
- **Study notes:** Reverse traversal + temporary relocation is core to avoiding collisions before restoring original FD numbers.

### `sources/base-system/sudo/src/selinux.c`
- **Purpose:** SELinux role/type transition support, tty relabel/restore, and SELinux-aware command exec via `sesh`.
- **Key symbols/config:** `se_state` global, `selinux_getexeccon()`, `selinux_setexeccon()`, `selinux_relabel_tty()`, `selinux_restore_tty()`, `selinux_execve()`, optional `HAVE_LINUX_AUDIT`.
- **Dependencies:** libselinux context APIs, optional libaudit, sudo exec/config helpers.
- **Integration role:** Activated when policy supplies SELinux role/type; feeds into command launch and sudoedit SELinux path.
- **Risks:** Global mutable state (not thread-safe); many enforcement/permissive branches are easy to regress; some error paths in argv construction are cleanup-sensitive.
- **Study notes:** Distinguish three context flows: process exec context, tty label context, and audit role-change reporting.

### `sources/base-system/sudo/src/sesh.c`
- **Purpose:** Privileged helper binary for SELinux command exec and sudoedit file staging/install operations.
- **Key symbols/config:** Modes `SESH_RUN_COMMAND`, `SESH_EDIT_CREATE`, `SESH_EDIT_INSTALL`; options `-c/-i/-h/-w/-d/-e/-n`; exit codes `SESH_ERR_*`.
- **Dependencies:** `sudo_execve`, `sudo_edit_open`, `sudo_copy_file`, `sudo_check_temp_file`, gid parsing helpers.
- **Integration role:** Called by SELinux execution path and SELinux sudoedit helpers to perform file operations in correct security context.
- **Risks:** Command-line mode/argument validation is strict but fragile; partial copy/install returns mixed-result codes that callers must interpret correctly.
- **Study notes:** `-w uid:gid:groups` parsing is central for secure directory checks in edit mode.

### `sources/base-system/sudo/src/signal.c`
- **Purpose:** Save/install/restore signal handlers around sudo front-end and exec transitions.
- **Key symbols/config:** `saved_signals[]`, `pending_signals[]`, `save_signals()`, `init_signals()`, `restore_signals()`, `sudo_sigaction()`.
- **Dependencies:** `sigaction`, `sig_atomic_t`, constants in `sudo_exec.h` (`SAVED_SIG*` indexes).
- **Integration role:** Prevents premature termination before policy/plugin cleanup and tracks deferred signals for exec layer handling.
- **Risks:** `pending_signals` indexed by signo assumes valid range from callers; behavior differs per signal (ignored vs trapped).
- **Study notes:** `restore` flags preserve original ignored/default semantics at exec boundary.

### `sources/base-system/sudo/src/solaris.c`
- **Purpose:** Solaris-specific init and project/resource-pool integration.
- **Key symbols/config:** `os_init()`, `set_project()` under `HAVE_PROJECT_H`.
- **Dependencies:** Solaris `project.h`, `setproject`, `sudo_dso_load`.
- **Integration role:** OS shim called early from `sudo.c`; joins default Solaris project for runas user.
- **Risks:** Platform-conditional code paths are hard to test off-Solaris; warning-only handling may mask degraded project assignment.
- **Study notes:** Locale DSO preload is a compatibility workaround for old Solaris 11 behavior.

### `sources/base-system/sudo/src/sudo.c`
- **Purpose:** Main sudo front-end control plane: init, parse, plugin lifecycle, policy/approval/audit orchestration, command execution.
- **Key symbols/config:** `main()`, plugin containers (`policy_plugin`, `io_plugins`, `audit_plugins`, `approval_plugins`), `command_info_to_details()`, `run_command()`, `policy_*`, `audit_*`, `approval_*`.
- **Dependencies:** parse/config/debug subsystems, plugin ABI, exec/sudoedit subsystems, SELinux/AppArmor hooks.
- **Integration role:** Central integrator linking CLI + policy decision + audit + execution.
- **Risks:** Very large module with many conditional API compatibility branches; plugin-returned `command_info` parsing is safety-critical; several `XXX` comments indicate known cleanup/maintainability debt.
- **Study notes:** Follow lifecycle order: init -> load/open plugins -> policy check -> approval -> iolog/audit accept -> execute -> close/audit final status.

### `sources/base-system/sudo/src/sudo.h`
- **Purpose:** Core front-end public header: flags, data structures, and cross-module prototypes.
- **Key symbols/config:** `MODE_*`, `CD_*`, `struct sudo_cred`, `struct user_details`, `struct command_details`, `struct command_status`, preserved-fd list types.
- **Dependencies:** sudo utility/conf/debug/event headers; OS feature macros.
- **Integration role:** Shared contract across sudo front-end modules and selected helper code.
- **Risks:** Flag-space growth and dual semantics (`MODE_*` vs `CD_*`) can cause subtle mismatches.
- **Study notes:** Map `command_details.flags` to actual behavior in `sudo.c`, `exec*`, `sudo_edit.c`, and SELinux/AppArmor glue.

### `sources/base-system/sudo/src/sudo_edit.c`
- **Purpose:** Implements `sudoedit` secure workflow: temp-file creation, user editor execution, verified copy-back.
- **Key symbols/config:** `set_tmpdir()`, `sudo_edit_mktemp()`, `sudo_edit_create_tfiles()`, `sudo_edit_copy_tfiles()`, SELinux helper variants, `sudo_edit()`.
- **Dependencies:** `sudo_edit_open`, temp-file validators, `run_command()`, credential switching, optional SELinux `sesh`.
- **Integration role:** Called from `sudo.c` when policy sets `CD_SUDOEDIT`.
- **Risks:** Credential switching and temp-file handling are sensitive; unchanged-file heuristic depends on mtime/size/time granularity; partial failures intentionally leave temp files.
- **Study notes:** Two paths exist: native copy path and SELinux helper path (`sesh -c/-i`).

### `sources/base-system/sudo/src/sudo_edit.h`
- **Purpose:** Shared interfaces/macros for sudoedit safety primitives.
- **Key symbols/config:** `DIR_OPEN_FLAGS`, `sudo_copy_file()`, `sudo_check_temp_file()`, `switch_user()`, `sudo_edit_open()`, `sudo_edit_parent_valid()`.
- **Dependencies:** `openat`-style flag availability, `struct sudo_cred`.
- **Integration role:** Contract between `sudo_edit.c`, `sesh.c`, and edit-open/copy helpers.
- **Risks:** Platform-specific `DIR_OPEN_FLAGS` differences may affect security posture on older systems.
- **Study notes:** Header is small but security-critical; callers rely on it to enforce non-symlink and writable-dir checks.

### `sources/base-system/sudo/src/sudo_exec.h`
- **Purpose:** Execution subsystem interface/types/constants.
- **Key symbols/config:** `struct exec_closure`, `struct io_buffer`, `SESH_ERR_*`, signal index constants, intercept constants (`INTERCEPT_FD_MIN`, `MESSAGE_SIZE_MAX`).
- **Dependencies:** sudo event framework, ptrace/seccomp feature macros.
- **Integration role:** Connects front-end with pty/nopty/monitor/intercept/noexec paths.
- **Risks:** Many compile-time feature forks; mismatched constants across modules would break runtime protocol assumptions.
- **Study notes:** Use as the authoritative map of exec pipeline components and IPC status types.

### `sources/base-system/sudo/src/sudo_intercept.c`
- **Purpose:** LD_PRELOAD interposer that wraps exec/system calls and asks sudo whether subcommands are allowed.
- **Key symbols/config:** `exec_wrapper()`, `resolve_path()`, `system_wrapper()`, wrapper exports for `exec*`/`system`/`execl*`.
- **Dependencies:** dynamic symbol lookup (`dlsym`/`shl`/interpose), mmap alloc helpers, `command_allowed()` from intercept common module.
- **Integration role:** Enforces/logs subcommand policy (`intercept` and `log_subcmds`) inside executed process trees.
- **Risks:** Interposition can be bypassed by direct syscalls in some contexts; path resolution relies on current `PATH`; memory cleanup around transformed argv/env is subtle.
- **Study notes:** Distinguish behavior for `execvp`-style calls (PATH search + shell fallback on `ENOEXEC`) versus direct path calls.

### `sources/base-system/sudo/src/sudo_intercept_common.c`
- **Purpose:** Shared client-side protocol for intercept library: handshake, token auth, policy-check RPC over localhost TCP.
- **Key symbols/config:** constructor `sudo_interposer_init()`, `send_client_hello()`, `send_policy_check_req()`, `recv_intercept_response()`, `command_allowed()`.
- **Dependencies:** protobuf-c (`intercept.pb-c.h`), sockets, preload-env helpers.
- **Integration role:** Runtime bridge from interposed exec calls back to parent sudo policy/audit engine.
- **Risks:** IPC robustness/security depends on token handling and socket lifecycle; protocol size limits (`MESSAGE_SIZE_MAX`) must stay consistent.
- **Study notes:** `log_only` mode short-circuits policy denial and only preserves logging chain by re-preloading intercept DSO.

### `sources/base-system/sudo/src/sudo_noexec.c`
- **Purpose:** No-exec enforcement library that blocks process-spawning APIs.
- **Key symbols/config:** macro-generated wrappers for `exec*`, `posix_spawn*`, `system`, `popen`; `wordexp` hardening (`WRDE_NOCMD`); optional seccomp constructor.
- **Dependencies:** interposition mechanisms (`__interpose`, `dlsym`, `shl`), Linux seccomp/prctl optionally.
- **Integration role:** Activated via `CD_NOEXEC` / preload path to prevent command escape from allowed programs.
- **Risks:** Not absolute against raw syscall-level bypasses; function coverage varies by platform/libc.
- **Study notes:** Linux seccomp filter adds kernel-level denial of `execve/execveat`, stronger than pure symbol interposition.

### `sources/base-system/sudo/src/sudo_plugin_int.h`
- **Purpose:** Internal plugin ABI glue and compatibility structs for older plugin API versions.
- **Key symbols/config:** `generic_plugin`, `policy_plugin_1_0`, `io_plugin_1_0/1_1`, `plugin_container`, `sudo_plugin_event_int`.
- **Dependencies:** public plugin API types + sudo queue/debug infra.
- **Integration role:** Used by `sudo.c` plugin loader/open/close/version compatibility dispatch.
- **Risks:** ABI/version branching complexity; wrong union member use would be catastrophic.
- **Study notes:** Keep in sync with version checks in `sudo.c` (`SUDO_API_MKVERSION` switches).

### `sources/base-system/sudo/src/sudo_usage.h.in`
- **Purpose:** Template usage text arrays for `sudo` and `sudoedit`.
- **Key symbols/config:** `sudo_usage*`, `sudoedit_usage*`, configure placeholders (`@SELINUX_USAGE@`, etc.).
- **Dependencies:** configure-time substitution.
- **Integration role:** Parsed by usage display logic in argument parser/front-end.
- **Risks:** Placeholder drift can silently produce incorrect CLI help.
- **Study notes:** Distinct usage sets reflect mode differences (`sudo -e` vs `sudoedit`).

### `sources/base-system/sudo/src/suspend_parent.c`
- **Purpose:** Handles suspending/resuming sudo parent process while managing controlling terminal process groups safely.
- **Key symbols/config:** `tcsetpgrp_nobg()`, `sudo_suspend_parent()`, `got_sigttou`.
- **Dependencies:** terminal control (`tcsetpgrp`, `tcgetpgrp`), signal handlers, `_PATH_TTY`.
- **Integration role:** Used by exec path when child job-control signals occur (SIGTSTP/SIGTTIN/SIGTTOU).
- **Risks:** Job-control race conditions are subtle; correctness depends on shell behavior and pgrp ownership checks.
- **Study notes:** `tcsetpgrp_nobg()` avoids a classic TOCTOU by detecting SIGTTOU via handler rather than pre-checking foreground state.

### `sources/base-system/sudo/src/tgetpass.c`
- **Purpose:** Secure password input with tty/raw-mode handling, masking, timeout, suspension/restart logic, and askpass fallback.
- **Key symbols/config:** `tgetpass()`, `getln()`, `sudo_askpass()`, `sudo_askpass_cred()`, `TGP_*` flags, `signo[]`.
- **Dependencies:** terminal helpers (`sudo_term_*`), signal APIs, askpass child exec path, resource/group restoration helpers.
- **Integration role:** Authentication prompt mechanism used by policy/plugin conversation flows.
- **Risks:** Static password buffer and signal state are process-global; complex restart-after-suspend path can be regression-prone.
- **Study notes:** UTF-8-aware erase handling (`last_chunk_len`) is important for pwfeedback correctness.

### `sources/base-system/sudo/src/ttyname.c`
- **Purpose:** Resolve controlling tty device number/name across many OS-specific mechanisms.
- **Key symbols/config:** `get_process_ttyname()` with platform branches (`sysctl`, `/proc/self/stat`, `psinfo`, `pstat`, fallback `ttyname`).
- **Dependencies:** platform kernel/process APIs, `sudo_ttyname_dev`, major/minor macros.
- **Integration role:** Supplies tty metadata for user info, logging, and policy context.
- **Risks:** Platform parsing (notably Linux `/proc/self/stat`) is brittle; fallback paths may lose device-name mapping even when device number exists.
- **Study notes:** Resolution prioritizes process-level tty association (works even when stdio redirected), then fd-based fallback.

### `sources/base-system/sudo/src/utmp.c`
- **Purpose:** Update utmp/utmpx records for login/logout when sudo allocates/uses tty sessions.
- **Key symbols/config:** `utmp_login()`, `utmp_logout()`, compatibility macros for API variants, `utmp_fill()`.
- **Dependencies:** utmp/utmpx/utmps APIs or legacy direct file access, time/wait status macros.
- **Integration role:** Session/accounting integration for `CD_SET_UTMP` paths in exec subsystem.
- **Risks:** Legacy file-update path is inherently delicate; structure differences across platforms complicate correctness.
- **Study notes:** Line normalization strips `/dev/`; logout records encode termination/exit status when struct fields exist.

