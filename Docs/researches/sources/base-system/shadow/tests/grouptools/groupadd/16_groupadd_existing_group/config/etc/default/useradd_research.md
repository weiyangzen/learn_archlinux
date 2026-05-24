# Research: sources/base-system/shadow/tests/grouptools/groupadd/16_groupadd_existing_group/config/etc/default/useradd

Source group: `group-006072-dc94d3bb12b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/16_groupadd_existing_group/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `/etc/default/useradd` in the `groupadd` test scenario (`16_groupadd_existing_group`). It provides explicit non-default values so test runs can detect whether tools incorrectly read or depend on useradd defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual shell path, useful to expose accidental reliance on login-shell defaults.
- `GROUP=10`: default primary group id used by `useradd` when `-n` behavior applies.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: password-expiry grace period before account disable.
- `EXPIRE=2007-12-02`: fixed account expiration date (old, deterministic test value).
- Commented knobs:
  - `SKEL` (skeleton directory copy source)
  - `CREATE_MAIL_SPOOL` (mail spool creation policy)

### Dependencies
- Parsed by Shadow user-management tooling that reads `/etc/default/useradd` (primarily `useradd` paths).
- Depends on test harness mounting this file at `config/etc/default/useradd` for isolated test environment behavior.

### Integration role
Although located in a `groupadd` test case, this fixture helps define the full passwd/group tooling environment. It guards against cross-tool side effects (e.g., `groupadd` test should not be affected by unrelated `useradd` defaults unless explicitly intended by harness logic).

### Risks / gotchas
- If test code accidentally invokes user creation, `EXPIRE=2007-12-02` and fake `SHELL` may cause failures unrelated to target behavior.
- `GROUP=10` may conflict with assumptions in environments where gid mappings differ, if isolation is incomplete.
- Comment-only options (`SKEL`, `CREATE_MAIL_SPOOL`) mean defaults come from compiled/runtime defaults, not this fixture.

### Study notes
- In this case, unusual values are likely deliberate “tripwires” for unintended config coupling.
- To understand real impact, inspect the specific `16_groupadd_existing_group` driver to see whether `useradd` is called or this file is only environmental ballast.

