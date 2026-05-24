# Research: sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/config/etc/default/useradd

Source group: `group-007064-5c0d6c484f79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/config/etc/default/useradd`

### Purpose
Test fixture for `shadow`’s subids/usermod scenario (`22_usermod_create_subgid_range`) that overrides `useradd` defaults in an isolated test config tree. It provides deterministic account-creation defaults so test behavior is reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard default shell to verify config consumption.
- `GROUP=10`: default primary group only when `useradd -n` is used (per inline comment).
- `HOME=/tmp`: default base/home location.
- `INACTIVE=12`: account disable window after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options (not active).

### Dependencies
- Parsed by `useradd(8)` from `/etc/default/useradd` (here, a test-local equivalent path).
- Behavioral coupling to account-management tools in `shadow` tests (`useradd`, likely `usermod` flows that rely on created account state).

### Integration role
- Acts as input data for the test harness under `tests/subids/.../config`.
- Helps validate that user creation attributes are controlled while testing subgid range creation logic, reducing host-environment variance.

### Risks / gotchas
- `EXPIRE` is a historical date; if applied literally, created accounts may be immediately expired/disabled, which can affect unrelated assertions.
- `SHELL=/bin/foobar` may be intentionally invalid; tests must not assume executable shell existence.
- `HOME=/tmp` can cause collisions or cleanup sensitivity if test isolation is weak.
- Semantics of `GROUP` depend on `-n`; easy to misread as unconditional default group behavior.

### Study notes
- Distinguish defaults used at `useradd` time from later `usermod` operations.
- Track which test steps actually consume these defaults versus explicitly overriding via CLI flags.
- If debugging failures, check whether test harness redirects config lookup to this fixture (vs host `/etc/default/useradd`).

