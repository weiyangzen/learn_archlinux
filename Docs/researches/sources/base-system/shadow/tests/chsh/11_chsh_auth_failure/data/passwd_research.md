# Research: sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/data/passwd

Source group: `group-004812-91d9f2e51d03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/11_chsh_auth_failure/data/passwd`

**Purpose**
- Test fixture for `chsh` auth-failure scenario, providing deterministic `/etc/passwd` contents.
- Supplies account metadata (`name`, `uid/gid`, `home`, `shell`) while deferring password hashes to shadow (`x` in password field).

**Important symbols / configuration**
- Standard passwd format: `login:passwd:uid:gid:gecos:home:shell`.
- `x` marker indicates shadow-backed authentication.
- Key test principals:
  - `myuser` → UID/GID `424242`, shell `/bin/sh`
  - `myuser2` → UID `424243`, GID `424242`, shell `/bin/sh`
- Includes typical system accounts (`root`, `daemon`, `nobody`, etc.) to resemble a realistic base system.

**Dependencies**
- Consumed by test harness/components that parse passwd data (likely `chsh` + NSS/libc account lookup path).
- Implicitly paired with other fixture files in the same test case (for example shadow/auth config), since this file alone does not contain password material.

**Integration role**
- Provides user identity and shell baseline so the test can validate behavior when authentication fails (shell change should be denied/no state change).
- Realistic account list helps avoid edge behavior from overly minimal passwd files.

**Risks / fragility**
- Changing custom IDs (`424242/424243`) or usernames can break assumptions in test scripts.
- Modifying shell paths may invalidate expected pre/post conditions.
- Divergence from paired fixture files (e.g., missing corresponding shadow entries) can produce misleading failures.

**Study notes**
- Focus on how `myuser`/`myuser2` are referenced by the test driver and expected assertions.
- Verify whether failure criteria are exit code only, stderr text, and/or unchanged shell entry in passwd-related state.

