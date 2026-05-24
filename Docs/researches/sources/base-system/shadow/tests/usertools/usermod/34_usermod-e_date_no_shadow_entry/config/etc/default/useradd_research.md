# Research: sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/config/etc/default/useradd

Source group: `group-008148-3abea02cf19b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` tool tests: provides `/etc/default/useradd` values inside the case sandbox for `34_usermod-e_date_no_shadow_entry`.
- Forces deterministic defaults so `usermod`/related setup behavior can be validated without host-system defaults leaking in.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell, useful as a sentinel value in tests.
- `GROUP=10`: fixed default primary group when `-n` behavior is involved.
- `HOME=/tmp`: fixed default home base directory.
- `INACTIVE=12`: default inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (ISO-like format).
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional defaults but are inactive here.

**Dependencies**
- Parsed by `useradd(8)` defaults logic in `shadow` user management tooling.
- Indirectly affects `usermod` test setup/outcomes when accounts are created or interpreted in this fixture environment.
- Depends on test harness correctly mounting/copying this file as `/etc/default/useradd`.

**Integration role**
- Part of per-test config tree under `tests/usertools/usermod/.../config`.
- Helps isolate this usermod scenario (“no shadow entry”) by controlling baseline account defaults in the synthetic rootfs.

**Risks / edge cases**
- Date-sensitive behavior: `EXPIRE=2007-12-02` is in the past, which may intentionally trigger expired-account paths.
- Sentinel shell path (`/bin/foobar`) may break flows if test unexpectedly requires executable login shell.
- Behavior can vary if parser/date handling changes in `shadow` implementation.

**Study notes**
- In this case family, compare expected assertions against how `EXPIRE` and `INACTIVE` are consumed when shadow entries are missing.
- Track whether `usermod -e` updates account files directly vs. relying on defaults initialized by `useradd`.

