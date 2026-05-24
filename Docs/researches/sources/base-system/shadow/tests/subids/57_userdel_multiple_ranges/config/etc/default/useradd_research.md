# Research: sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/config/etc/default/useradd

Source group: `group-007204-e70ab3daef97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/57_userdel_multiple_ranges/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `useradd(8)` default configuration, used inside the `subids/57_userdel_multiple_ranges` test scenario. It provides deterministic non-system defaults so test behavior is controlled and reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: overrides default login shell to a nonstandard path, likely to verify config parsing/propagation rather than shell validity.
- `GROUP=10`: default primary group when `-n` behavior applies (per comments); avoids distro-dependent group defaults.
- `HOME=/tmp`: default base home directory location.
- `INACTIVE=12`: password inactivity lock period (days) after expiration.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date for deterministic behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but intentionally unset/commented, preserving explicit “not configured” state for test coverage.

### Dependencies
- Consumed by Shadow tools that read `/etc/default/useradd` semantics, primarily `useradd`.
- Indirectly tied to test harness path remapping/chroot-style config injection in this specific test tree.

### Integration role
Acts as per-test config input under `tests/.../config/etc/default/useradd`, isolating this case from host `/etc/default/useradd` and enabling scenario-specific assertions in multi-range subid/user deletion workflows.

### Risks
- `EXPIRE` being in the past can cause account state side effects if the test unintentionally depends on active accounts.
- `SHELL=/bin/foobar` may fail if code path validates shell existence instead of just storing value.
- `HOME=/tmp` and `GROUP=10` can mask real-world defaults, so test outcomes may diverge from production distro behavior.

### Study notes
- Compare this fixture with sibling test fixtures to see which fields are varied for scenario targeting.
- Trace where the test harness binds `config/etc/default/useradd` into runtime (`useradd` invocation environment) to confirm precedence over system config.
- Check whether assertions in `57_userdel_multiple_ranges` rely on any of: shell, expire date, inactive days, or only on user/subid lifecycle.

