# Research: sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config/etc/default/useradd

Source group: `group-004779-0ad69e126ab6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` chroot-based `usermod`/`useradd` behavior.  
It defines non-default `useradd(8)` defaults so tests can verify that account creation/modification logic honors `/etc/default/useradd` values inside the test root.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell for newly created users in this fixture.
- `GROUP=10`: default group ID used when `-n` behavior applies (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date.
- Optional but commented:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd`/related `shadow` tools during test execution.
- Relies on parser semantics of `/etc/default/useradd` key/value format.
- Effective only when test commands run against this chroot config tree (`--root` style tests).

### Integration role
- Acts as deterministic input data for chroot test case `01_usermod--root`.
- Lets tests assert config precedence and propagation into created user attributes (shell, group, home, expiry policies).

### Risks / edge cases
- `SHELL=/bin/foobar` is likely non-existent: good for parser/default tests, but can break flows that require executable shells.
- `EXPIRE=2007-12-02` is intentionally in the past; may trigger immediate-expiry behavior and time-sensitive assertions.
- `GROUP=10` assumes a specific GID mapping in fixture passwd/group data; brittle if fixture group database changes.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) are not active; tests must not assume those behaviors.

### Study notes
- This file is a **test fixture**, not production baseline.
- Focus review on how test scripts/assertions consume these defaults rather than whether values are “sane” for real systems.
- When debugging failures, verify chroot path resolution first (whether tools actually read this file under `--root`).

