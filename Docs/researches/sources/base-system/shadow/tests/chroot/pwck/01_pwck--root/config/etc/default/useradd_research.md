# Research: sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config/etc/default/useradd

Source group: `group-004731-de5255c52d1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` chroot/pwck scenario: provides `/etc/default/useradd` defaults used by `useradd(8)` during account creation.
- Intentionally uses nonstandard values to exercise behavior under unusual defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell (deliberately unusual/nonstandard path).
- `GROUP=10`: default primary group only when `-n` is specified; comments note normal behavior otherwise is per-user private group.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out (inactive in this fixture).

**Dependencies**
- Consumed by `useradd` from the `shadow` suite.
- Effective behavior depends on command flags (`-n`, `-g`) and system/group database present in the chroot test environment.

**Integration role**
- Part of `tests/chroot/pwck/01_pwck--root` test data, likely paired with root/chroot validation flows where account metadata influences passwd/shadow consistency checks.

**Risks / edge cases**
- `SHELL=/bin/foobar` may not exist; this can trigger validation or warning paths.
- `EXPIRE=2007-12-02` is in the past, forcing immediate-expiry semantics in modern test runs.
- `GROUP=10` assumes group ID/name mapping exists in fixture DB.
- `HOME=/tmp` can blur expected per-user home isolation behavior.

**Study notes**
- Comments embed key behavioral rules (notably `-n` interaction and default private-group creation), making this file useful for understanding `useradd` default precedence.
- When analyzing test outcomes, distinguish between active keys and commented guidance (`SKEL`, mail spool).

