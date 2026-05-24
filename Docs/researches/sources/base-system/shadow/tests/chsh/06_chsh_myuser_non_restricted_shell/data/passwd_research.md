# Research: sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/data/passwd

Source group: `group-004797-eb27325e8366`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chsh/06_chsh_myuser_non_restricted_shell/data/passwd`

### Purpose
Static `/etc/passwd` fixture for a `chsh` test case named `myuser_non_restricted_shell`. It defines baseline users and login shells so the test can validate shell-change behavior for a normal (non-restricted) user context.

### Important Symbols / Configuration
- File format: standard 7-field passwd records (`name:passwd:uid:gid:gecos:home:shell`).
- Key test principals:
  - `myuser:x:424242:424242::/home:/bin/sh`
  - `myuser2:x:424243:424242::/home:/bin/sh`
- `myuser` and `myuser2` are high-UID synthetic accounts, avoiding collision with system IDs.
- Initial shell for both is `/bin/sh`, likely serving as pre-change state.
- Includes common system/service accounts (`root`, `daemon`, `www-data`, `nobody`, etc.) to resemble a realistic passwd database.
- `Debian-exim` uses `/bin/false`, providing at least one non-login shell example in fixture data.

### Dependencies
- Consumed by Shadow’s test harness for `chsh` (likely with companion fixture files such as `shells`, `group`, or expected outputs).
- Relies on `chsh` test logic parsing passwd entries exactly as written.
- Behavior may depend on how the test harness maps `UID/GID` and effective user identity during execution.

### Integration Role
- Acts as input state for scenario `06_chsh_myuser_non_restricted_shell`.
- Enables assertions around whether `myuser` can change shell under “non-restricted shell” policy conditions.
- Also allows cross-user checks (`myuser` vs `myuser2`) where test may verify ownership/permission boundaries.

### Risks
- Fragile to formatting drift (extra spaces, missing newline, field count changes).
- If UID/GID assumptions in harness change, this fixture may stop matching intended identity model.
- Realism risk: `/home` (not `/home/myuser`) is simplified; tests depending on per-user home semantics could mislead.
- Distribution-specific account set (e.g., `Debian-exim`) may confuse portability expectations if reused outside intended test scope.

### Study Notes
- Cross-read with test driver and expected-result files for this case to confirm exactly which passwd lines are mutated/validated.
- Check companion `/etc/shells` fixture for this test; “non-restricted shell” behavior is usually governed there.
- Verify whether `myuser2` is used for negative permission checks or just background realism.

