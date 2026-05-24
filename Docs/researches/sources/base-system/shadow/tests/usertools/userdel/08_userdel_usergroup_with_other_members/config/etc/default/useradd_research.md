# Research: sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/config/etc/default/useradd

Source group: `group-008007-65941161b8ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/config/etc/default/useradd`

- **Purpose**: Test fixture for `useradd(8)` defaults inside a `shadow` `userdel` test scenario. It forces deterministic account-creation defaults while the test prepares users/groups.
- **Important symbols/config**:
  - `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for verifying raw config application rather than relying on host defaults.
  - `GROUP=10`: default primary group when `-n` behavior is involved (per comments); avoids host-dependent group selection.
  - `HOME=/tmp`: deterministic home base for created test users.
  - `INACTIVE=12`: account disable delay after password expiry.
  - `EXPIRE=2007-12-02`: fixed absolute expiry date.
  - Commented `SKEL` and `CREATE_MAIL_SPOOL` show optional defaults deliberately not enabled in this fixture.
- **Dependencies**:
  - Parsed by `useradd` from `/etc/default/useradd`.
  - Behavior depends on `useradd` option precedence (`-n`, `-g`, etc.) versus file defaults.
  - Interacts with test harness filesystem layout under `config/etc/default/`.
- **Integration role in this test**:
  - Supports repeatable setup for users/groups before `userdel` is exercised in “usergroup with other members” logic.
  - Helps isolate group/home/shell defaults from distro-specific host configuration.
- **Risks / fragility**:
  - `EXPIRE` is in the past; if any flow checks account validity, it can introduce side effects.
  - `SHELL=/bin/foobar` may fail if code path validates shell existence.
  - `GROUP=10` assumes meaning of GID 10 in test environment; mismatches can skew expectations.
- **Study notes**:
  - Treat this as **test-local policy**, not production guidance.
  - Verify how the surrounding test invokes `useradd`; CLI flags may override these defaults and change effective behavior.

