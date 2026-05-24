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
