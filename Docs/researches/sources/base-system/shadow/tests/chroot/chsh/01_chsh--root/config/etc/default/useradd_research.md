# Research: sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config/etc/default/useradd

Source group: `group-004680-e44c0f957ed0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config/etc/default/useradd`

**Purpose**
This is a test fixture for `useradd(8)` defaults inside a chrooted `shadow` test (`chsh` root scenario). It provides deterministic account-creation defaults so the test can validate behavior under nonstandard settings.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for newly created users in this test environment.
- `GROUP=10`: default group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options indicate supported knobs but disabled in this fixture:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

**Dependencies**
- Parsed by `useradd` from `shadow` tooling.
- Effective only when this file is mounted/installed at `etc/default/useradd` in the test chroot.
- Interacts with account/group state and filesystem paths (`/tmp`, shell binary path).

**Integration role**
Within `tests/chroot/chsh/01_chsh--root`, this file shapes baseline user properties that downstream test steps (likely user creation + shell change checks) depend on. The intentionally unusual defaults help expose whether tools honor config vs hardcoded assumptions.

**Risks / edge cases**
- `/bin/foobar` likely does not exist: can trigger shell validation failures or expected negative-path behavior.
- `EXPIRE=2007-12-02` is in the past: may create immediately expired/disabled accounts, affecting unrelated assertions.
- `GROUP=10` assumes a specific GID mapping in the chroot; portability risk across distros/test images.
- `HOME=/tmp` may collide with cleanup/sandbox behavior in concurrent tests.

**Study notes**
- For this test family, verify exactly which commands read `etc/default/useradd` (`useradd`, not necessarily `chsh` directly).
- Check whether assertions expect failure or permissive behavior with invalid default shell.
- Compare with sibling fixture configs to identify which field changes are intentional for this case.

