# Research: sources/base-system/shadow/tests/grouptools/groupmod/01_groupmod_change_gid/config/etc/default/useradd

Source group: `group-006163-4dcbc11ba066`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/01_groupmod_change_gid/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults used inside the `groupmod` test scenario `01_groupmod_change_gid`.
- Provides deterministic, non-host defaults so tests do not depend on system `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify config reading rather than runtime shell validity assumptions.
- `GROUP=10`: default primary group id when `useradd -n` path is used.
- `HOME=/tmp`: default home base directory for test-created users.
- `INACTIVE=12`: password-expiry grace period before account disablement.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date, deterministic for assertions).
- Commented options:
  - `SKEL` (skeleton dir behavior reference).
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle).

**Dependencies**
- Consumed by Shadow tools/tests that parse `/etc/default/useradd` semantics (primarily `useradd`; indirectly relevant when group/user lifecycle is exercised in group tool tests).
- Depends on test harness mounting/redirecting config root so this file is read instead of host config.

**Integration role**
- Acts as environment control input under `tests/grouptools/groupmod/.../config/...`.
- Supports reproducible user/group state transitions during `groupmod`-focused testing by stabilizing defaults that may affect account creation side effects.

**Risks / edge cases**
- `EXPIRE` is in the past; if code path enforces expiration strictly, created accounts may be immediately expired (could be intentional in tests).
- `SHELL` points to likely nonexistent binary; tests must avoid login-shell execution paths or explicitly expect failure behavior.
- `GROUP=10` may collide with assumptions if test environment has different gid semantics unless fully isolated.

**Study notes**
- Confirm in adjacent test scripts whether `useradd` is invoked with/without `-n`/`-g`, since that determines whether `GROUP=10` is actually exercised.
- Check whether assertions validate parsing only or downstream account state (expiry/shell/home effects).

