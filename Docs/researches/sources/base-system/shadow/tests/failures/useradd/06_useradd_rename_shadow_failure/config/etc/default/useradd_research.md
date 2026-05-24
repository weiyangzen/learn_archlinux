# Research: sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/default/useradd

Source group: `group-005484-8bc6cfdda83d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config/etc/default/useradd`

**Purpose**
- Test-fixture version of `/etc/default/useradd` used by a failure scenario (`06_useradd_rename_shadow_failure`) in the shadow test suite.
- Provides deterministic `useradd` defaults so the test can exercise failure handling with controlled account attributes.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to test low-level acceptance of configured shell values.
- `GROUP=10`: default primary group when `-n` behavior applies; assumes numeric group semantics.
- `HOME=/tmp`: forces home base under `/tmp` for test isolation/cleanup convenience.
- `INACTIVE=12`: account disable window after password expiry.
- `EXPIRE=2007-12-02`: fixed absolute expiry date (historical/past date), making account-expiry behavior deterministic.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults come from built-in behavior rather than this file.

**Dependencies**
- Parsed by `useradd(8)` from shadow.
- Relies on test harness filesystem layout (`config/etc/default/useradd` overlay) to replace runtime defaults.
- Implicit dependency on group database containing GID `10` if group resolution is exercised.

**Integration role**
- Acts as environment control input for a *failure* test focused on shadow-file rename failure; this file constrains unrelated variability (shell/home/group/expiry defaults) during account creation paths.

**Risks**
- `GROUP=10` can be brittle across distros/test roots where GID 10 differs or is absent.
- `EXPIRE=2007-12-02` can unintentionally trigger expiry-related branches if test assertions are not tightly scoped.
- `HOME=/tmp` may collide with parallel test runs if usernames are reused.
- Nonexistent `/bin/foobar` may affect downstream login/shell validation expectations outside narrow `useradd` checks.

**Study notes**
- For this case, verify whether assertions target only rename/shadow failure status and error path, not side effects from expiry/group/shell defaults.
- Compare with sibling failure fixtures to see which fields are intentionally varied vs. inherited baseline.

