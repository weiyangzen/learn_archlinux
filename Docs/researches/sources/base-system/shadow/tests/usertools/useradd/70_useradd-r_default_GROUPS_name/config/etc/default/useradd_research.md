# Research: sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/config/etc/default/useradd

Source group: `group-007975-3abad06fd246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults (`/etc/default/useradd`) in a Shadow test case focused on default supplementary groups (`GROUPS`) when group names are used.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell value, likely used to verify config loading rather than real login behavior.
- `GROUP=10`: numeric default primary group only when `-n` is used (per inline comment).
- `GROUPS=bin,adm,man,cdrom`: key test input; supplementary groups are specified by **names**.
- `HOME=/tmp`: default home base path override.
- `INACTIVE=12`: default inactivity lockout window after password expiry.
- `EXPIRE=2007-12-02`: explicit account expiry default (date format handling is relevant).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented examples, not active.

### Dependencies
- Consumed by Shadow `useradd(8)` test harness via expected config path semantics.
- Depends on system/group database containing named groups (`bin`, `adm`, `man`, `cdrom`) for successful group resolution.
- Behavior also depends on CLI flags (`-r`, `-n`, `-g`) that can override/default-interact with these values.

### Integration role
- Acts as deterministic input under `tests/usertools/useradd/.../config/etc/default/useradd`.
- Supports repository-wide verification that `useradd` correctly parses and applies default values, especially supplementary group names in this scenario.

### Risks / edge cases
- Group-name lookup may fail on minimal environments lacking listed groups.
- Invalid shell path (`/bin/foobar`) can trigger environment-specific failures if shell validity is enforced in the code path.
- Hardcoded past expiry date may cause brittle outcomes if test expectations are not tightly scoped to parsing behavior.

### Study notes
- This file is intentionally “non-production-like”; treat it as a parser/behavior probe.
- For this case, prioritize tracing how `GROUPS` names are transformed/resolved during `useradd` execution, and how `-r` affects/does not affect default-group application.

