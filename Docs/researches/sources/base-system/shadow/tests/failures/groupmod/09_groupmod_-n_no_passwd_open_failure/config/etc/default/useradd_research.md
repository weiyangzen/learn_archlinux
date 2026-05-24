# Research: sources/base-system/shadow/tests/failures/groupmod/09_groupmod_-n_no_passwd_open_failure/config/etc/default/useradd

Source group: `group-005321-439e461fd226`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/groupmod/09_groupmod_-n_no_passwd_open_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure-case test `groupmod -n no_passwd_open_failure`.
- Provides a controlled `/etc/default/useradd` input so behavior is deterministic under this scenario.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful to ensure test does not depend on valid login shell defaults.
- `GROUP=10`: default primary group ID when `useradd -n` is used (explicitly noted in comments).
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical value).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options, documenting optional knobs not active in this fixture.

**Dependencies**
- Parsed by Shadow tooling (`useradd` family defaults parser); comments indicate expected semantics from `useradd(8)`.
- Depends on test harness mounting/using this file as `/etc/default/useradd` in the test environment.

**Integration role**
- Supports a `groupmod` failure test indirectly by defining baseline account-default config in the test root.
- Helps isolate the targeted failure (`no_passwd_open_failure`) from host-machine defaults.

**Risks / edge considerations**
- Nonexistent shell path (`/bin/foobar`) could cause unrelated failures if any step unexpectedly validates or executes default shell.
- Hardcoded legacy date (`2007-12-02`) can trigger expiry-related paths if user creation is involved.
- `GROUP=10` assumes test environment semantics for GID 10; portability risk across distros if not fully sandboxed.

**Study notes**
- For this test family, confirm whether `groupmod` code path actually reads `useradd` defaults or the file is only part of a shared fixture layout.
- Compare with neighboring failure-test fixtures to identify which keys are intentionally varied vs. boilerplate.

