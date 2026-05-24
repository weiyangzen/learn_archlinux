# Research: sources/security/libcap/progs/old/setpcaps.c

Source group: `group-026773-7a4eadf0c87c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/progs/old/README`
- **Purpose**: Declares the `old/` program set as not relevant to the release.
- **Important symbols/config**: None.
- **Dependencies**: None.
- **Integration role**: Serves as an explicit deprecation/ignore marker for release packaging or maintenance scope.
- **Risks**: If build scripts still include `old/`, stale utilities may be shipped or tested unintentionally.
- **Study notes**: Treat this directory as historical reference unless another part of the tree explicitly wires it in.

### `sources/security/libcap/progs/old/execcap.c`
- **Purpose**: Wrapper that sets process capabilities from text (`<caps>`) and then `execvp()`s a target command.
- **Important symbols/configuration**:
  - `usage()`: prints constraints and exits.
  - `cap_from_text(argv[1])`: parses requested capability set.
  - `cap_set_proc(new_caps)`: applies capabilities to current process before exec.
  - Guard: refuses likely setuid-root misuse via `if (getuid() && !geteuid())`.
- **Dependencies**:
  - libcap APIs: `cap_from_text`, `cap_set_proc`.
  - POSIX/runtime: `execvp`, `getuid/geteuid`, `strerror`, `errno`.
- **Integration role**: Transitional launcher for environments lacking filesystem capability attributes, passing full environment through to child.
- **Risks**:
  - Inherits all environment variables; no sanitization.
  - `usage()` used for operational failures collapses error handling into generic exit path.
  - No `cap_free(new_caps)` before `exec` failure path (minor leak on failure-only path).
  - Semantics rely on kernel/libcap behavior at runtime; no explicit capability bounding checks.
- **Study notes**: Useful to understand legacy “capabilities-at-launch” patterns vs modern file capabilities and ambient capability flows.

### `sources/security/libcap/progs/old/setpcaps.c`
- **Purpose**: Sets capabilities on running processes (`capsetp(pid, cap_d)`) using textual capability specs.
- **Important symbols/configuration**:
  - CLI grammar supports repeated pairs: `(-|<caps>) <pid> ...`, optional `-q`.
  - `read_caps()` reads capability text from stdin when `-` is used.
  - `MAXCAP 2048`: static input buffer limit.
  - Debug/verbosity controlled by `#ifndef DEBUG` blocks printing capability text and target PID confirmations.
- **Dependencies**:
  - libcap APIs: `cap_from_text`, `cap_to_text`, `capsetp`, `cap_free`.
  - libc/POSIX: `read`, `atoi`, `strerror`, `errno`.
- **Integration role**: Example/admin utility for process capability manipulation, primarily demonstrative rather than production-safe.
- **Risks**:
  - Uses `atoi` without strict validation; malformed PID handling is weak.
  - Privilege-sensitive operation; requires `CAP_SETPCAP` and only grants subset of caller’s effective set.
  - Reads raw stdin chunks; simplistic parsing can accept unintended text forms.
  - Legacy API usage (`capsetp`) may not map cleanly to modern capability management expectations.
- **Study notes**: Highlights historical process-capability delegation constraints and why CAP_SETPCAP workflows are considered hard to secure.

### `sources/security/libcap/progs/old/sucap.c`
- **Purpose**: `su`-like wrapper intended to switch user/group while preserving/restoring privileges via a helper child.
- **Important symbols/configuration**:
  - Resolves identities with `getpwnam(argv[1])` and `getgrnam(argv[2])`.
  - Captures original caps via `capgetp(0, old_caps)`.
  - Fork/pipe coordination:
    - Parent drops to target uid/gid (`setregid`, `setreuid`).
    - Child waits on pipe (`wait_on_fd`) then applies saved caps back to parent via `capsetp(parent_pid, old_caps)`.
  - Process-group manipulation: `setpgid(0, getpid())`.
  - Includes multiple debug prints of capability state and UIDs.
- **Dependencies**:
  - libcap APIs: `cap_init`, `capgetp`, `capsetp`, `cap_to_text`.
  - Identity/group APIs: `getpwnam`, `getgrnam`, `setgroups`, `setreuid`, `setregid`.
  - Process control: `fork`, `pipe`, `wait`, `execvp`.
- **Integration role**: Experimental legacy mechanism to retain elevated capabilities across UID transition when filesystem capabilities were unavailable.
- **Risks**:
  - Complex privilege choreography across processes is fragile and security-sensitive.
  - Race/logic sensitivity around parent-child synchronization and cross-process cap setting.
  - No robust error checking for `setreuid/setregid` return values before proceeding.
  - Environment inherited unchanged into executed command.
  - Debug output may leak privilege/capability state in logs/stdout.
- **Study notes**: Good case study in pre-modern capability workflows and why contemporary designs prefer simpler, auditable privilege boundaries.

