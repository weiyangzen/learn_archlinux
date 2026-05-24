# Research: sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/config/etc/default/useradd

Source group: `group-006919-044e9ec89054`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/config/etc/default/useradd`

### Purpose
Test fixture for `shadow`’s `useradd` behavior, providing a controlled `/etc/default/useradd` baseline in the `split_groups/04_useradd_split_group_already_full` scenario. It defines default account-creation policy inputs so test outcomes are deterministic.

### Important symbols / configuration
- `SHELL=/bin/sh`: default login shell for new users.
- `GROUP=100`: fallback default primary group only when `useradd -n` is used (per inline comments); otherwise normal behavior is user-private-group creation unless overridden by `-g`.
- `HOME=/home`: base home directory path.
- `INACTIVE=-1`: disable automatic account lock after password expiry (no inactivity timeout).
- `EXPIRE=`: no default account expiration date.
- `SKEL=/etc/skel`: skeleton content source for new home directories.
- `CREATE_MAIL_SPOOL=no`: do not create mail spool by default.

### Dependencies
- Parsed by `useradd(8)` from `shadow` tools.
- Assumes presence of standard filesystem paths: `/bin/sh`, `/home`, `/etc/skel`.
- Depends on system/group database containing GID `100` for expected semantics in this fixture.

### Integration role in this test
- Acts as environment/config input for the split-group edge case (“group already full”).
- Especially relevant: fixed `GROUP=100` may influence group-assignment behavior when options like `-n` are exercised in the test, helping isolate split-group handling from distro defaults.

### Risks / edge considerations
- `GROUP=100` is distro-conventional, not universal; if fixture is run in an environment without expected GID mapping, behavior may diverge.
- `CREATE_MAIL_SPOOL=no` and `EXPIRE=` can hide side effects that some real systems enable by default.
- Comments describe behavior assumptions; if `useradd` semantics change across versions, fixture intent may drift.

### Study notes
- For this case, cross-check where the test invokes `useradd` flags (`-n`, `-g`, group-related options) to understand whether `GROUP=100` is actually consumed.
- Verify how split-group logic is configured elsewhere (e.g., `login.defs` values such as group-member limits), since this file alone does not define split-group thresholds.

