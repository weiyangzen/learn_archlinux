# Research: sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/config/etc/default/useradd

Source group: `group-007739-372b7ba70429`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults in scenario `11_useradd_usage-d_invalid2`.
- Provides controlled `/etc/default/useradd` values so the test can verify `useradd -d` behavior under non-standard defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; likely used to ensure shell default handling does not mask `-d` test behavior.
- `GROUP=10`: fixed default group ID when `-n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: password inactivity lockout days.
- `EXPIRE=2007-12-02`: fixed account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, leaving default program behavior for those settings.

**Dependencies**
- Consumed by `useradd` from shadow-utils test environment (not host system) via test harness config injection.
- Behavior depends on parser support for `/etc/default/useradd` keys and date format.

**Integration role**
- Acts as deterministic input for a specific useradd usage test case.
- Helps isolate command-line `-d` validation from ambient system defaults by pinning baseline defaults.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail or trigger warnings if code validates shell executability/path.
- `EXPIRE` is a historical date; can force immediate expiration semantics and may affect unrelated assertions if not isolated.
- `GROUP=10` assumes fixture-controlled group database; mismatch could cause noisy failures.
- If harness accidentally uses host `/etc/default/useradd`, test becomes nondeterministic.

**Study notes**
- Confirm test harness bind-mounts or redirects `/etc/default/useradd` correctly.
- Check whether this case expects failure specifically from invalid `-d` input versus side effects from `SHELL`/`EXPIRE`.
- Compare with sibling test fixtures to see which defaults are intentionally varied versus inherited baseline.

