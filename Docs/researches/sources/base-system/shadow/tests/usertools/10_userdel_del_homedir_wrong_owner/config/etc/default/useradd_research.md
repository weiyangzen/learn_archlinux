# Research: sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/config/etc/default/useradd

Source group: `group-007348-1836e0e150a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults inside the Shadow test scenario `10_userdel_del_homedir_wrong_owner`.  
It defines deterministic account-creation defaults in the test environment so user state is predictable before `userdel` behavior is validated.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful as a sentinel to ensure fixture defaults are being read rather than host defaults.
- `GROUP=10`: fixed default group when `useradd -n` behavior is relevant.
- `HOME=/tmp`: default home base path in tests.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: fixed absolute expiry date (static legacy value).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so those features rely on tool defaults unless explicitly set elsewhere.

### Dependencies
- Consumed by Shadow’s `useradd` implementation via `/etc/default/useradd` semantics.
- Indirectly affects `userdel` test outcomes because users created with these defaults determine home path/metadata later used in deletion checks.
- Depends on the test harness mounting/copying this file into the test root as `etc/default/useradd`.

### Integration role
This file is part of per-test configuration under `tests/usertools/.../config/`, indicating isolation from system-wide config.  
It helps make the `userdel` “wrong owner home directory” scenario reproducible by controlling how test users are initially provisioned.

### Risks
- If test logic implicitly assumes a valid shell exists, `/bin/foobar` could trigger failures unrelated to `userdel`.
- `EXPIRE=2007-12-02` is permanently in the past; if expiry state leaks into test flow, it can create side effects not directly tied to home-dir ownership.
- `HOME=/tmp` may interact with shared temp paths if test isolation is weak.

### Study notes
- Cross-check the corresponding test script for whether it invokes `useradd` with overrides (`-d`, `-s`, `-g`) that bypass these defaults.
- Verify whether the test explicitly asserts ownership/path under `/tmp`, since that is driven here.
- Confirm whether account expiry/shell are intentionally irrelevant or are part of negative-path coverage.

