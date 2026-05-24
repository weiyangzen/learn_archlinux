# Research: sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config/etc/default/useradd

Source group: `group-004746-076ec5c75b46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults inside the `--root` chroot test scenario. It supplies a controlled `/etc/default/useradd` so test behavior is deterministic.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell for created users.
- `GROUP=10`: default primary group only when `-n` is used (per inline comment).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented (inactive) options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Parsed by `useradd` from Shadow utilities.
- Effective only when the test invokes `useradd` against this chroot root.
- Semantics interact with useradd flags (`-n`, `-g`, etc.) as documented in comments.

### Integration role
Located under a chroot test config path, so it likely gets copied/mounted as `etc/default/useradd` in the test root for `01_useradd--root`. It validates that `useradd --root` reads target-root defaults rather than host defaults.

### Risks / edge cases
- `SHELL=/bin/foobar` may not exist in runtime root; likely intentional for assertion, but would be invalid in real systems.
- `EXPIRE=2007-12-02` is long past, so created accounts may be immediately expired unless test expects that.
- `GROUP=10` assumes GID 10 meaning/availability in the chroot passwd/group database.
- `HOME=/tmp` is unusual and can mask normal home-directory behavior.

### Study notes
- This file is intentionally “non-production” in values; read it as a behavioral probe, not a recommended default policy.
- To understand expected outcomes, pair this file with the corresponding test script/assertions in the same `01_useradd--root` case.

