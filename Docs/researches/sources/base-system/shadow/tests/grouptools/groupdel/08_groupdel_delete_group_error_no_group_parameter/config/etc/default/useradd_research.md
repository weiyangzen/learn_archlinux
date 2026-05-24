# Research: sources/base-system/shadow/tests/grouptools/groupdel/08_groupdel_delete_group_error_no_group_parameter/config/etc/default/useradd

Source group: `group-006147-8e41dd889475`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/08_groupdel_delete_group_error_no_group_parameter/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `groupdel` test scenario `08_groupdel_delete_group_error_no_group_parameter`.
- Provides a deterministic `/etc/default/useradd` config in the test environment, even though the primary behavior under test is `groupdel` argument validation.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful as a sentinel to detect accidental reliance on real system defaults.
- `GROUP=10`: default primary group ID used by `useradd` when relevant flags are used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented references (not active).

**Dependencies**
- Parsed by Shadow user-management tooling that reads `/etc/default/useradd` (primarily `useradd`-related paths).
- Indirect dependency in this test: the test harness likely stages this file into an isolated config root for command execution.

**Integration role**
- Acts as environment scaffolding for a grouptools test case, ensuring reproducible defaults across runs.
- Helps isolate test outcomes from host machine `/etc/default/useradd` values.

**Risks / edge cases**
- Nonexistent shell path (`/bin/foobar`) could break tests that accidentally invoke account creation/login shell checks.
- Historical `EXPIRE` date can cause immediate-expiry behavior if reused outside intended scope.
- Because this is in a `groupdel` test, stale/overbroad fixture reuse could hide coupling between grouptools and account defaults.

**Study notes**
- For this specific case (`no group parameter`), expected failure should be driven by CLI validation, not these defaults.
- Good file to keep in mind when debugging cross-test contamination: it signals “test fixture active” via clearly artificial values.

