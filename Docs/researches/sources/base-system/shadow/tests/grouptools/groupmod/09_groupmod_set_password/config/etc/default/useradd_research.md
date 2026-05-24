# Research: sources/base-system/shadow/tests/grouptools/groupmod/09_groupmod_set_password/config/etc/default/useradd

Source group: `group-006195-c1967674fb03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/09_groupmod_set_password/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `groupmod` test scenario `09_groupmod_set_password`.
- Provides a deterministic `/etc/default/useradd` so account-creation defaults are controlled during test execution.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: overrides default login shell to a nonstandard path (likely intentional to verify config handling, not shell validity).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for created users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Consumed by Shadow tooling behavior tied to `useradd(8)` defaults.
- Semantics depend on `useradd` option interactions (`-n`, `-g`, and default user-group creation behavior noted in comments).

**Integration role**
- Acts as environment/config input in test harness, not production runtime config.
- Helps ensure test coverage around account/group defaults while exercising group tools (`groupmod` suite context).

**Risks / edge cases**
- `EXPIRE` is a fixed historical date; if interpreted strictly, created accounts may be immediately expired, potentially affecting unrelated assertions.
- `SHELL` points to likely nonexistent binary (`/bin/foobar`), which can expose validation-path behavior but may break flows that assume executable shell.
- `GROUP=10` is distro-dependent; comments mention Debian conventions, so portability assumptions are explicit but fragile.

**Study notes**
- Distinguish between values that are intentionally “odd” for negative/edge testing vs realistic defaults.
- For debugging failures, check whether failures stem from config side effects (`EXPIRE`, invalid `SHELL`) rather than the target `groupmod` password-setting logic.
- Comments document expected `useradd` precedence rules; useful for mapping test intent to command-line invocation patterns.

