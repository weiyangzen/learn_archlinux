# Research: sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/config/etc/default/useradd

Source group: `group-007520-309ee11d26ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/config/etc/default/useradd`

- **Purpose**
  - Test fixture for Shadow’s usertools test case `53_userdel_delete_user_no_shadow_file`.
  - Provides a non-default `/etc/default/useradd` so the test can run with controlled account-creation defaults while validating `userdel` behavior when `/etc/shadow` is absent.

- **Important symbols / configuration**
  - `SHELL=/bin/foobar`: intentionally unusual default shell value; useful for checking tooling does not assume common shells.
  - `GROUP=10`: fixed default group when `useradd -n` is used.
  - `HOME=/tmp`: default base home directory.
  - `INACTIVE=12`: password inactivity grace period before account disable.
  - `EXPIRE=2007-12-02`: explicit account expiration default (historical date, likely deliberate for deterministic behavior).
  - `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults for those remain implicit.

- **Dependencies**
  - Consumed by `useradd(8)` behavior in Shadow test environment.
  - Depends on test harness wiring that maps `config/etc/default/useradd` into the runtime root for this case.
  - Semantics rely on Shadow’s parser for `/etc/default/useradd`.

- **Integration role**
  - Part of per-test config overlay under `tests/usertools/.../config`.
  - Helps isolate test behavior from host distro defaults by pinning key useradd defaults.
  - Supports reproducibility for user lifecycle tests adjacent to `userdel` scenarios.

- **Risks / edge cases**
  - If this fixture leaks into non-test runtime, values are unsafe/unrealistic (`/bin/foobar`, expired `EXPIRE` date).
  - Historical `EXPIRE` can cause immediate-expiry behavior if test assumptions change.
  - Commented keys mean behavior may vary if upstream default handling changes.

- **Study notes**
  - In this case, the file is a control input, not production policy.
  - For deeper analysis, correlate with the corresponding test script/assertions in `53_userdel_delete_user_no_shadow_file` to see which defaults are actually exercised versus incidental.

