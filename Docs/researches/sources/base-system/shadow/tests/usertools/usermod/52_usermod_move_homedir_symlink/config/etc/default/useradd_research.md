# Research: sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/config/etc/default/useradd

Source group: `group-008222-a4d1c0247f03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/52_usermod_move_homedir_symlink/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` test case (`52_usermod_move_homedir_symlink`) that provides a deterministic `/etc/default/useradd` baseline. It forces non-default account-creation settings so test behavior is explicit rather than host-dependent.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell to verify config loading paths rather than relying on system shell defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: password-expiry inactivity grace period.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults for those are not actively set by this fixture.

### Dependencies
- Consumed by Shadow user-management tooling (`useradd`, indirectly relevant to `usermod` scenario setup).
- Depends on parser semantics of `/etc/default/useradd` key-value format.
- Coupled to test harness layout under `.../config/etc/default/` (likely mounted/copied into isolated test root).

### Integration role
- Establishes predictable user defaults in the test environment before operations that involve home-directory movement and symlink handling.
- Helps ensure test outcomes are driven by fixture data, not distro/runtime host defaults.

### Risks / gotchas
- Hardcoded past `EXPIRE` date can make created accounts immediately expired; valid for testing, but hazardous if reused outside isolated tests.
- Nonexistent shell path (`/bin/foobar`) may break login/shell-dependent steps if a test unexpectedly validates executability.
- `GROUP=10` may map differently across environments unless test root has controlled `/etc/group`.

### Study notes
- In Shadow tests, files under `config/etc/default/` are typically environment overrides, not production recommendations.
- To understand impact fully, inspect sibling test scripts for which keys are asserted versus merely present.
- If debugging failures, compare behavior with and without this fixture to isolate config-driven effects.

