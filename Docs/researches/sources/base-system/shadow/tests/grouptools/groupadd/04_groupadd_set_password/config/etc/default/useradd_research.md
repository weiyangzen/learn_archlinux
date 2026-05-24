# Research: sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/config/etc/default/useradd

Source group: `group-006025-49ad777eedc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a Shadow test scenario (`groupadd` test suite path). It defines deterministic defaults for account-creation behavior so tools reading `useradd` defaults see known values.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path, likely intentional to make default-shell usage obvious in tests.
- `GROUP=10`: default primary group when `-n` behavior applies.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: lockout days after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date.
- Commented options:
  - `SKEL` (skeleton dir)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by Shadow account-management tooling that reads `/etc/default/useradd` semantics (`useradd(8)` defaults model).
- Depends on date/string parsing and key-value parsing behavior in the target binaries/tests.

### Integration role
- Acts as config input under `tests/.../config/etc/default/useradd`, likely mounted/copied into a test rootfs/chroot-like fixture.
- Supports reproducible behavior when testing account/group tooling interactions in the `groupadd` test family.

### Risks
- Hardcoded historical date (`2007-12-02`) can force immediate-expiry behavior; useful for tests but risky if reused outside fixtures.
- Invalid shell path (`/bin/foobar`) would break real logins if accidentally deployed as real system config.
- Semantic mismatch risk: file is in a `groupadd` test path, but contents target `useradd` defaults; test readers must confirm which binary actually consumes it.

### Study notes
- Treat this file as fixture data, not production defaults.
- When analyzing related tests, verify exactly which command reads this file and whether each key is asserted or just present for baseline environment shaping.

