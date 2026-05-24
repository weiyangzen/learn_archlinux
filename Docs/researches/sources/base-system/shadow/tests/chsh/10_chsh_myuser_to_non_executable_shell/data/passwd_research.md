# Research: sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/data/passwd

Source group: `group-004809-352a0a6622a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/data/passwd`

### Purpose
Synthetic `/etc/passwd` fixture for a `shadow` `chsh` test case (`10_chsh_myuser_to_non_executable_shell`).  
It provides a controlled user database so the test can validate shell-change behavior without relying on host system accounts.

### Important symbols / configuration
- Standard passwd record format: `name:passwd:uid:gid:gecos:home:shell`.
- Target principals in this fixture:
- `myuser:x:424242:424242::/home:/bin/sh` (likely actor for `chsh` invocation).
- `myuser2:x:424243:424242::/home:/bin/sh` (secondary non-root user for permission/ownership edge checks).
- Includes many baseline system accounts (`root`, `daemon`, `nobody`, etc.) to resemble a realistic passwd file.
- Uses explicit shell paths (`/bin/bash`, `/bin/sh`, `/bin/false`) that downstream test logic may validate against executable/non-executable conditions.

### Dependencies
- Consumed by the `shadow` test harness for `chsh` (likely with isolated NSS/files backend or chroot-style data dir).
- Coupled with sibling test data in the same case (commonly `shells`, expected outputs, and command script) to enforce non-executable-shell rejection/handling.

### Integration role
- Acts as input state for account lookup and shell mutation checks.
- Enables deterministic testing of `chsh` authorization and shell validation rules by fixing UID/GID ownership and initial shell values.

### Risks
- Hardcoded shell paths assume filesystem layout (`/bin/sh`, `/bin/bash`) and may break in nonstandard roots.
- Realism vs portability tradeoff: included distro-style service users could become irrelevant noise if test logic accidentally depends on their presence.
- UID/GID constants (`424242`, `424243`) are stable for tests but can hide bugs tied to lower/privileged UID boundaries.

### Study notes
- For this specific case name, inspect accompanying `shells` fixture and test driver to see whether failure is expected because target shell is absent from `/etc/shells`, non-executable, or both.
- Verify whether `myuser2` is used for “user attempts to modify another user’s shell” paths; that distinction affects interpretation of expected exit codes/messages.

