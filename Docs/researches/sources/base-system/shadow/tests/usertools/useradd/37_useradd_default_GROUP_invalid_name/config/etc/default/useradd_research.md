# Research: sources/base-system/shadow/tests/usertools/useradd/37_useradd_default_GROUP_invalid_name/config/etc/default/useradd

Source group: `group-007843-ce3f29498018`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/37_useradd_default_GROUP_invalid_name/config/etc/default/useradd`

### Purpose
Fixture `useradd` defaults file for a shadow test case focused on an **invalid default `GROUP` name** (inferred from directory name `37_useradd_default_GROUP_invalid_name`).

### Important symbols / configuration
- `GROUP=invalidgroup`: central test input; non-numeric/nonexistent-style group token meant to exercise validation/error handling.
- `SHELL=/bin/foobar`: intentionally unusual shell path; likely ensures test is about parsing defaults, not normal system assumptions.
- `HOME=/tmp`: controlled default home base.
- `INACTIVE=12`: default post-expiry disable window.
- `EXPIRE=2007-12-02`: explicit account expiry date (old, deterministic value).
- Comments document behavior: default `GROUP` is used when `-n` is specified; without `-n`/`-g`, `useradd` creates a user-private primary group.

### Dependencies
- `useradd(8)` must read `/etc/default/useradd`.
- Group name resolution depends on system/group database (e.g., `/etc/group`, NSS stack in test environment).
- Test harness likely injects this file into an isolated root/config path.

### Integration role
- Acts as per-test configuration input for usertools `useradd` tests.
- Drives code path where default group handling is evaluated against an invalid group identifier.

### Risks
- If run outside isolation, values like `/tmp`, fake shell, and expired date can create misleading side effects.
- Hardcoded historical `EXPIRE` date may couple behavior to date-handling logic.
- Ambiguity risk: if `invalidgroup` accidentally exists in environment, test intent could be weakened.

### Study notes
- Keep focus on interaction between `GROUP` default and `-n`/`-g` semantics.
- Compare expected behavior when `GROUP` is invalid vs when omitted.
- Verify whether failure occurs at parse time, lookup time, or account creation path.

