# Research: sources/base-system/shadow/tests/subids/34_usermod_remove_overlapping_range_all/config/etc/default/useradd

Source group: `group-007112-8f0fde0f3021`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/34_usermod_remove_overlapping_range_all/config/etc/default/useradd`

**Purpose**
- Test-fixture version of `/etc/default/useradd` used by Shadow’s `subids` test scenario `34_usermod_remove_overlapping_range_all`.
- Provides deterministic `useradd(8)` defaults so account-creation side effects are controlled during the test run.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify config propagation without depending on host defaults.
- `GROUP=10`: fixed default group ID when `useradd -n` behavior is involved.
- `HOME=/tmp`: deterministic home base for created users.
- `INACTIVE=12`: password-expiry inactivity grace period.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical date, likely deliberate for reproducibility).
- Commented `SKEL` and `CREATE_MAIL_SPOOL`: documents optional knobs but leaves them inactive in this fixture.

**Dependencies**
- Consumed by Shadow tools that parse `/etc/default/useradd` (`useradd`, and indirectly flows touched by `usermod` test setup).
- Depends on test harness mounting/overlaying this file into an isolated root so host `/etc/default/useradd` is not used.

**Integration role**
- Part of the per-test `config/etc/...` tree; likely copied into test root before executing subid-related operations.
- Helps isolate subid-range logic from unrelated system defaults (shell/home/group/expiry).

**Risks / edge cases**
- `EXPIRE` in the past can cause account state differences if test unexpectedly validates login/expiry semantics.
- `SHELL=/bin/foobar` may fail if any step attempts shell execution rather than pure metadata checks.
- `GROUP=10` assumes fixture-local group database consistency; mismatch can cause nondeterministic failures.
- `HOME=/tmp` can increase cross-test contamination risk if cleanup is incomplete.

**Study notes**
- Confirm in harness scripts where this file is injected and whether `useradd -D` or account creation is exercised in this case.
- Check whether this test validates only subid overlap removal or also user metadata; if only subids, many fields are defensive noise.
- Review sibling test fixtures in `tests/subids/*/config/etc/default/useradd` to identify which keys are truly scenario-specific vs boilerplate.

