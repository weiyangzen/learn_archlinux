# Research: sources/base-system/shadow/tests/chsh/08_chsh_myuser_to_restricted_shell/data/passwd

Source group: `group-004803-0359b7b450fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/08_chsh_myuser_to_restricted_shell/data/passwd`

**Purpose**
- Test fixture for `chsh` behavior, providing a controlled `/etc/passwd`-style user database for scenario `08_chsh_myuser_to_restricted_shell`.
- Supplies baseline accounts plus test principals (`myuser`, `myuser2`) to validate shell-change rules.

**Important Symbols / Configuration**
- Standard passwd schema per line: `name:passwd:uid:gid:gecos:home:shell`.
- Key test accounts:
  - `myuser:x:424242:424242::/home:/bin/sh`
  - `myuser2:x:424243:424242::/home:/bin/sh`
- Service account example with non-login shell:
  - `Debian-exim ... /bin/false`
- Most system users use `/bin/sh`; `root` uses `/bin/bash`.

**Dependencies**
- Consumed by shadow `chsh` test harness (likely via injected/passwd mock environment).
- Semantics depend on `chsh` policy logic and companion fixtures (e.g., allowed/restricted shells list, group files, test driver scripts), not present in this snippet.

**Integration Role**
- Establishes identity and shell starting state before executing `chsh` in this test case.
- Shared GID between `myuser` and `myuser2` can support permission/group-related checks while keeping users distinct by UID.

**Risks / Fragility**
- Hardcoded shell paths (`/bin/sh`, `/bin/bash`, `/bin/false`) can break if test environment path assumptions differ.
- If companion fixtures disagree on valid/restricted shells, expected outcomes may become ambiguous.
- Non-unique home (`/home` for both test users) may cause side effects if tests unexpectedly touch home directories.

**Study Notes**
- Focus on how the test harness maps this file into runtime (`$CHROOT`, temp rootfs, or NSS override).
- Compare with expected output/assertions for this case to determine what “restricted shell” means in this suite.
- Check whether `myuser` is the acting user and whether root/non-root context is part of the scenario logic.

