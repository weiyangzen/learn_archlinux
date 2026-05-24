# Research: sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/config/etc/default/useradd

Source group: `group-007008-2aee862bd293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults, used in shadow’s `tests/subids` scenario `08_useradd_no_more_subuids_start`.
- Provides deterministic non-default values so the test can verify behavior when `/etc/default/useradd` is present and parsed.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path to make default-shell usage visible in test outcomes.
- `GROUP=10`: default primary group when `-n` is used (per comments); differs from user-private-group default flow.
- `HOME=/tmp`: default base home directory for new accounts.
- `INACTIVE=12`: password-expiry grace period before permanent disable.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical date, useful for predictable expiry-path tests).
- Commented options:
- `SKEL` (skeleton files source).
- `CREATE_MAIL_SPOOL` (mail spool creation toggle).

**Dependencies**
- Consumed by shadow tools/tests that read `/etc/default/useradd` semantics.
- Coupled to `useradd` option handling and default-resolution logic, not to runtime system policy.

**Integration role**
- Lives under test config path (`config/etc/default/useradd`), indicating it is injected into an isolated test root/chroot or harness environment.
- Supports subid-focused test suite by controlling surrounding account-creation defaults, reducing environmental variance.

**Risks**
- If parser behavior changes (date format, unknown shell handling, group/home precedence), fixture may become misleading or brittle.
- Historical `EXPIRE` value can force immediate-expired-account branches; good for tests but risky if reused outside harness.
- Nonexistent shell (`/bin/foobar`) may fail in environments that now validate shell existence more strictly.

**Study notes**
- Compare this fixture against adjacent test cases in `tests/subids/*/config/etc/default/useradd` to understand what each scenario perturbs.
- When debugging failures, trace which defaults are overridden by CLI flags (`-n`, `-g`, `-d`, `-e`, etc.) versus taken from this file.
- Verify whether the specific subid test actually depends on these fields or just uses a shared baseline fixture.

