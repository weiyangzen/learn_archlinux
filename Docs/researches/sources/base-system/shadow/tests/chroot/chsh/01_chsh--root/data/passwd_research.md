# Research: sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/data/passwd

Source group: `group-004683-a7ac3458bec0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/data/passwd`

**Purpose**
- Fixture `passwd` database used by the `shadow` test case `chroot/chsh/01_chsh--root`.
- Provides deterministic account records so `chsh` behavior can be validated inside a chroot without using host `/etc/passwd`.

**Important symbols / configuration**
- Standard 7-field `/etc/passwd` format: `name:passwd:uid:gid:gecos:home:shell`.
- `root` entry: UID/GID `0`, shell `/bin/dash` (likely baseline shell to be changed/checked by test).
- `myuser`: high UID/GID `424242`, shell `/bin/sh` (non-system test account).
- `testsuite`: UID/GID `424243`, empty password field, shell `/bin/bash` (explicit test identity).
- Many canonical system accounts (`daemon`, `www-data`, `nobody`, etc.) mimic Debian-like passwd layout for realism.

**Dependencies**
- Consumed by test harness/scripts under the same `chroot/chsh/01_chsh--root` tree.
- Behavior depends on `chsh` parsing rules and any NSS/passwd lookup done inside the chrooted test environment.

**Integration role**
- Acts as input state for root-targeted `chsh` test flow.
- Supports assertions around shell changes, permission checks, and account selection in a controlled passwd namespace.

**Risks / edge cases**
- Empty password fields (`testsuite`) are intentionally insecure for testing; unsafe outside isolated tests.
- Hardcoded shells (`/bin/dash`, `/bin/bash`, `/bin/false`) assume these paths exist in test rootfs.
- Debian-specific account set may reduce portability if tests implicitly depend on this exact distro-style fixture.

**Study notes**
- Compare pre/post `passwd` snapshots in related test steps to identify what `chsh` is expected to mutate.
- Check companion files (`shadow`, `group`, test script) to confirm which account (`root`, `myuser`, or `testsuite`) is actually targeted and asserted.

