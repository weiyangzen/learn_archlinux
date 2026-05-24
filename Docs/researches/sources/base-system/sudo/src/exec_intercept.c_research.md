# Research: sources/base-system/sudo/src/exec_intercept.c

Source group: `group-008395-485217fbff9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/src/Makefile.in`
- **Purpose:** Autoconf-generated build/install orchestration for `sudo`, `sesh`, preload modules (`sudo_intercept.so`, `sudo_noexec.so`), tests, static analysis, and cleanup.
- **Important symbols/config:** `PROGS`, `OBJS`, `SESH_OBJS`, `INTERCEPT_OBJS`; hardening flags (`ASAN_*`, `PIE_*`, `HARDENING_*`); module toggles (`PRELOAD_MODULE`, `shlib_enable`); install paths/owners; `DEVEL`-gated protobuf regeneration.
- **Dependencies:** libtool workflow, `libsudo_util`, `libprotobuf-c`, generated `intercept.pb-c.{c,h}`, `sudo_usage.h`, autoconf substitution vars.
- **Integration role:** Central glue between configure output and compiled artifacts; wires feature-dependent binaries/modules and regression checks.
- **Risks:** Strongly platform/feature dependent; rule exceptions (e.g., `sudo_noexec.lo` intentionally skips ASAN) can diverge behavior; install/uninstall paths include distro-specific tmpfiles/init logic.
- **Study notes:** Track `@...@` substitutions and feature macros first; then follow `sudo`, `sesh`, `sudo_intercept.la`, `sudo_noexec.la` targets for execution path mapping.

## `sources/base-system/sudo/src/apparmor.c`
- **Purpose:** AppArmor helpers for runtime enablement check and pre-exec profile transition.
- **Important symbols/config:** `HAVE_APPARMOR`; `apparmor_is_enabled()`, `apparmor_prepare()`, `aa_getcon()`, `aa_change_onexec()`.
- **Dependencies:** `libapparmor` API, `/sys/module/apparmor/parameters/enabled`, sudo debug/warn infrastructure.
- **Integration role:** Called from exec setup paths when policy wants AppArmor confinement changes.
- **Risks:** Runtime dependence on sysfs visibility; profile transition failure aborts prep path.
- **Study notes:** Note memory ownership contract from `aa_getcon` (free profile, not mode).

## `sources/base-system/sudo/src/conversation.c`
- **Purpose:** Implements plugin-facing conversation/prompt/printf UX layer (password, info/error messages).
- **Important symbols/config:** `sudo_conversation()`, `sudo_conversation_printf()`, `tgetpass_flags`, message types (`SUDO_CONV_*`), `SUDO_CONV_PREFER_TTY`.
- **Dependencies:** terminal helpers (`sudo_term_is_raw`), password input (`tgetpass`), debug instance switching, libc I/O.
- **Integration role:** Shared callback path for authentication prompts and plugin/user messaging.
- **Risks:** TTY fallback/write-path complexity; interactive expectations in non-tty contexts; careful secret handling required (explicit zeroing present).
- **Study notes:** Error path scrubs and frees accumulated replies; raw-mode newline conversion appears in both message and printf paths.

## `sources/base-system/sudo/src/copy_file.c`
- **Purpose:** Safe file overwrite/truncate helper for sudoedit workflows plus temp-file validation.
- **Important symbols/config:** `sudo_copy_file()`, `sudo_extend_file()`, `sudo_check_temp_file()`.
- **Dependencies:** low-level file APIs (`read/write/lseek/ftruncate/fstat`), sudo warnings/debug.
- **Integration role:** Core data-copy step when copying edited temp content back to original files.
- **Risks:** Interactive truncate prompt can block automation; disk-extension logic is failure-sensitive; requires strict temp-file mode/owner correctness.
- **Study notes:** Extension-before-overwrite prevents truncation-then-ENOSPC failure class.

## `sources/base-system/sudo/src/edit_open.c`
- **Purpose:** Hardened open/dir-check logic for `sudoedit`, including anti-symlink and writable-dir protections.
- **Important symbols/config:** `sudo_edit_open()`, `sudo_edit_open_nonwritable()`, `dir_is_writable()`, `sudo_edit_parent_valid()`, `CD_SUDOEDIT_*` flags.
- **Dependencies:** credential switching (`seteuid/setegid/setgroups`), `openat/faccessat`, `O_NOFOLLOW` capability, stat/lstat checks.
- **Integration role:** Enforces sudoedit security invariants before editing or creating target files.
- **Risks:** Fallback path without `O_NOFOLLOW` is explicitly race-prone (mitigated post-open checks); path mutation in-place (`*slash='\0'`) requires caller discipline.
- **Study notes:** Behavior splits significantly by compile-time availability of `O_NOFOLLOW` and `AT_EACCESS`.

## `sources/base-system/sudo/src/env_hooks.c`
- **Purpose:** Hookable wrappers for `getenv/putenv/setenv/unsetenv`, with fallback replacements if libc symbols unavailable.
- **Important symbols/config:** `process_hooks_*`, `getenv_unhooked`, `rpl_putenv/setenv/unsetenv`, `sudo_dso_findsym(SUDO_DSO_NEXT, ...)`, `priv_environ`.
- **Dependencies:** plugin hook framework, dynamic symbol resolution, global `environ`.
- **Integration role:** Lets plugins intercept environment mutations/lookups safely within sudo process.
- **Risks:** Global environment mutation is not thread-safe; memory ownership for `putenv` strings is subtle; duplicate-pruning behavior may surprise.
- **Study notes:** Avoids direct `dlsym` for `getenv` due to allocator recursion concerns noted in comments.

## `sources/base-system/sudo/src/exec.c`
- **Purpose:** High-level command execution orchestration (setup, pty/non-pty selection, direct-exec fast path, termination helpers).
- **Important symbols/config:** `exec_setup()`, `exec_cmnd()`, `sudo_execute()`, `direct_exec_allowed()`, `sudo_terminated()`, `terminate_command()`.
- **Dependencies:** policy/plugin globals, OS privilege APIs (`setresuid`, login class, project/priv sets), event-loop/exec submodules.
- **Integration role:** Main bridge from policy-approved command details to actual process execution strategy.
- **Risks:** Order-sensitive privilege and fd transitions; platform ifdef complexity; signal-state interactions before exec.
- **Study notes:** Decision tree is: background handling -> restore limits -> pty path if needed -> direct exec if safe -> fallback `exec_nopty`.

## `sources/base-system/sudo/src/exec_common.c`
- **Purpose:** Shared exec helpers for noexec/intercept environment setup and `execve` fallback behavior.
- **Important symbols/config:** `disable_execute()`, `enable_intercept()`, `sudo_execve()`, flags `CD_NOEXEC/CD_INTERCEPT/CD_LOG_SUBCMDS/CD_USE_PTRACE`.
- **Dependencies:** preload helper (`sudo_preload_dso`), optional privilege sets, `fexecve/execve`.
- **Integration role:** Final pre-exec environment mutation layer used by multiple execution modes.
- **Risks:** Preload-based controls depend on runtime loader semantics; ptrace mode bypasses preload intercept injection.
- **Study notes:** ENOEXEC fallback builds `sh path ...` argv (execvp-like behavior).

## `sources/base-system/sudo/src/exec_intercept.c`
- **Purpose:** Intercept IPC engine (protobuf over sockets) for subcommand policy checks and/or logging.
- **Important symbols/config:** state machine (`RECV_*`, `POLICY_*`), token handshake, `intercept_setup()`, `intercept_check_policy()`, `intercept_read()/write()`, hello/policy request-response formatting.
- **Dependencies:** protobuf-c (`intercept.pb-c`), event API, policy/approval/audit plugin interfaces, socket APIs.
- **Integration role:** Enables runtime control of descendant execs via `sudo_intercept.so` (or ptrace path integration).
- **Risks:** Complex async state transitions; partial I/O/message framing correctness is critical; cwd switching/restoration during policy checks can fail.
- **Study notes:** Two modes: strict intercept (`CD_INTERCEPT`) vs log-only (`CD_LOG_SUBCMDS`) with different acceptance/rejection semantics.

## `sources/base-system/sudo/src/exec_intercept.h`
- **Purpose:** Public internal definitions for intercept state and closure structure.
- **Important symbols/config:** `enum intercept_state`, `struct intercept_closure`, declarations for reset/check-policy.
- **Dependencies:** `sudo_token_un`, event subsystem, command detail structs.
- **Integration role:** Shared contract between intercept implementation and other exec components.
- **Risks:** Manual memory ownership in closure fields (`command`, `run_argv`, `run_envp`, `buf`) must stay aligned with reset/free logic.
- **Study notes:** `initial_command` tracks ptrace bootstrap behavior (skip initial exec transitions).

## `sources/base-system/sudo/src/exec_iolog.c`
- **Purpose:** I/O logging buffer/event machinery and dispatch to I/O plugins for tty/stdin/stdout/stderr/suspend/winch events.
- **Important symbols/config:** `io_fds[]`, `io_buf_new()`, `add_io_events()`, `del_io_events()`, `log_*` callbacks, `ttyblock` signal mask.
- **Dependencies:** event base/events, plugin container lists, audit pipeline, nonblocking fd control.
- **Integration role:** Shared I/O transport/logging core used by pty and non-pty execution paths.
- **Risks:** Buffer/event lifecycle complexity; plugin rejection/error dynamically disables callbacks/output streams.
- **Study notes:** `safe_close()` intentionally avoids closing stdio and user tty fd sentinel.

## `sources/base-system/sudo/src/exec_monitor.c`
- **Purpose:** Pty monitor process: session leader, signal relay, command lifecycle tracking, status backchannel to parent.
- **Important symbols/config:** `exec_monitor()`, `deliver_signal()`, `mon_handle_sigchld()`, `mon_backchannel_cb()`, `exec_cmnd_pty()`.
- **Dependencies:** socketpair/backchannel IPC, event/signal framework, process group/tty control (`setsid`, `tcsetpgrp`), optional SELinux relabeling.
- **Integration role:** Core for pty-mode command supervision and job-control correctness.
- **Risks:** Race-sensitive pgrp/tty handoff; parent/child sync failures can leave command running until forced termination.
- **Study notes:** Uses dedicated err socket for exec failure errno and go-ahead synchronization.

## `sources/base-system/sudo/src/exec_nopty.c`
- **Purpose:** Non-pty execution path with signal forwarding, optional I/O interposition pipes, intercept socket setup, and child status handling.
- **Important symbols/config:** `exec_nopty()`, `signal_cb_nopty()`, `interpose_pipes()`, `handle_sigchld_nopty()`, `errpipe_cb()`.
- **Dependencies:** event loop, plugin I/O hooks, intercept subsystem, SELinux hooks, process/signals APIs.
- **Integration role:** Default runtime path when no pty monitor is required.
- **Risks:** Many concurrent channels (signals, pipes, intercept IPC); correctness depends on careful blocking/unblocking and event registration order.
- **Study notes:** Blocks all signals around fork/event setup to avoid missing early `SIGCHLD`.

## `sources/base-system/sudo/src/exec_preload.c`
- **Purpose:** Builds modified environment vectors for preload-based noexec/intercept DSOs across platform-specific loader vars.
- **Important symbols/config:** `sudo_preload_dso_alloc/path()`, `fmtstr()`, `sudo_preload_dso()`, `sudo_preload_dso_mmap()`, `SUDO_INTERCEPT_FD`.
- **Dependencies:** runtime loader env conventions (`RTLD_PRELOAD_VAR*`, optional enable var), allocation strategy abstraction (heap vs mmap).
- **Integration role:** Shared utility used before exec to inject interception/noexec DSOs safely.
- **Risks:** Environment duplication/ordering bugs can break loader behavior; platform-specific var combinations are fragile.
- **Study notes:** Handles duplicate preload entries, optional ASAN-first insertion, and 32/64-bit split preload paths.

