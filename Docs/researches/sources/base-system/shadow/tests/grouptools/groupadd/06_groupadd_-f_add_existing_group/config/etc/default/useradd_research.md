# Research: sources/base-system/shadow/tests/grouptools/groupadd/06_groupadd_-f_add_existing_group/config/etc/default/useradd

Source group: `group-006033-20aa349a06f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/06_groupadd_-f_add_existing_group/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a `shadow` test case around `groupadd -f` with an existing group.  
It provides deterministic non-default `useradd` settings so tests can verify behavior under explicit defaults rather than host machine defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell to make config consumption visible.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: password-expiry grace period before account disable.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date for reproducibility).
- Commented options:
- `SKEL` (skeleton directory) and `CREATE_MAIL_SPOOL` indicate supported knobs but are disabled in this fixture.

### Dependencies
- Consumed by `useradd(8)` logic in `shadow` tools/tests.
- Relies on parser semantics of `/etc/default/useradd` (key-value lines plus comments).
- Interacts indirectly with group/user creation tests where defaults matter.

### Integration role
- Lives under a specific test scenario directory, so it is likely mounted/copied into an isolated test root.
- Supports validating that group/user tooling behavior is stable even with custom defaults.
- Helps decouple test outcomes from distro/system `/etc/default/useradd`.

### Risks / edge cases
- `EXPIRE` is in the past; if a test unexpectedly creates users from this config, accounts may be immediately expired.
- `SHELL=/bin/foobar` may be nonexistent, which is useful for detection but can break flows that assume valid shells.
- `GROUP=10` assumes that GID mapping is controlled in the test environment.
- If test harness accidentally reads host config instead of this fixture, results can silently drift.

### Study notes
- Compare this fixture with expected outputs in the same test directory to identify which fields are actually asserted.
- Check whether the `groupadd -f` test directly or indirectly triggers `useradd`; if indirect, this file may be a regression guard.
- For broader understanding, map all `/etc/default/useradd` fixtures across shadow tests to see which defaults are most behavior-critical.

