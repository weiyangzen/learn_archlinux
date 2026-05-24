# Research: sources/base-system/shadow/tests/subids/04_useradd_no_subuid/config/etc/default/useradd

Source group: `group-006992-d42343400657`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` default settings in the Shadow test scenario `04_useradd_no_subuid`.
- Provides deterministic nonstandard defaults so the test can verify behavior when `useradd` reads `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful to detect whether default shell assignment is taken from config.
- `GROUP=10`: default group ID when `-n` is specified (per comments).
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date (historical fixed date, likely for predictable assertions).
- Commented options indicate supported knobs not active in this fixture:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Consumed by Shadow’s `useradd` implementation/parser for `/etc/default/useradd`.
- Indirectly depends on test harness setup that binds this fixture path into the test environment.

**Integration role**
- Acts as input data for a subids-focused regression/behavior test; even though this file is not about subids directly, it stabilizes account-creation defaults so subid-related assertions are isolated from host defaults.
- Helps ensure tests do not rely on distro/system `/etc/default/useradd`.

**Risks / edge cases**
- `EXPIRE=2007-12-02` may force immediate expiration semantics; if assertions don’t account for that, it can cause side effects.
- `SHELL=/bin/foobar` may be invalid in real systems; safe for tests, but could break if test unexpectedly validates shell existence.
- `GROUP=10` is distro-sensitive in real environments, but acceptable in isolated test fixtures.

**Study notes**
- For understanding test outcomes, map each default here to corresponding `useradd` flags/fields in expected output.
- If test failures appear environment-dependent, verify this fixture is actually being loaded instead of host `/etc/default/useradd`.


