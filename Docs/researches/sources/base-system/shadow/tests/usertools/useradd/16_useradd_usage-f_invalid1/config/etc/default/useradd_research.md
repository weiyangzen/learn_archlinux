# Research: sources/base-system/shadow/tests/usertools/useradd/16_useradd_usage-f_invalid1/config/etc/default/useradd

Source group: `group-007759-a3b907e9fc3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/16_useradd_usage-f_invalid1/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults used in the `16_useradd_usage-f_invalid1` scenario.
- Provides a controlled `/etc/default/useradd` so behavior is deterministic during the test.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard login shell path.
- `GROUP=10`: default primary group id when `-n` behavior uses configured group.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: default inactivity days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented options: `SKEL`, `CREATE_MAIL_SPOOL` (documented but not active in this fixture).

**Dependencies**
- Parsed by Shadow’s `useradd(8)` default-config reader (`/etc/default/useradd` semantics).
- Depends on the test harness mounting/copying this file into test-local `etc/default/useradd`.
- Interacts with account creation logic (shell/home/group/expiry defaults).

**Integration role**
- Acts as environment input for this specific useradd test case, isolating defaults from host system values.
- Supports validating CLI/error-path behavior (here likely tied to `-f` invalid-usage coverage) without external config drift.

**Risks / edge observations**
- Nonexistent shell (`/bin/foobar`) could trigger validation or side effects in code paths not central to `-f` testing.
- Historical `EXPIRE` date is already in the past; if the tested flow reads expiry defaults, it may force immediate-expired-account behavior.
- `GROUP=10` and `HOME=/tmp` are distro/environment-sensitive assumptions if test isolation is incomplete.

**Study notes**
- Correlate this fixture with the case’s command invocation and expected stderr/exit code to confirm whether defaults are meant to be read before argument validation.
- Check whether `useradd` in this test path validates `SHELL` existence or defers validation, as that can affect failure attribution.

