# Research: sources/base-system/shadow/tests/subids/15_useradd_invalid_subgid_configuration1/config/etc/default/useradd

Source group: `group-007036-b964af61a260`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/15_useradd_invalid_subgid_configuration1/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults in a Shadow test scenario (`15_useradd_invalid_subgid_configuration1`).  
It provides a controlled `/etc/default/useradd` baseline so the test can observe behavior under nonstandard defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual/nonexistent shell path candidate.
- `GROUP=10`: default primary group when `-n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical/expired).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as comments (inactive).

### Dependencies
- Parsed by `useradd(8)` during account creation.
- Interacts with CLI flags (`-n`, `-g`) and system account/group state.
- Test harness must stage this file at `config/etc/default/useradd` for runtime isolation.

### Integration role
- Serves as deterministic config input for the subids test suite.
- Helps isolate test behavior from host distro defaults by overriding login-shell/group/home/expiry defaults.

### Risks / edge cases
- `SHELL=/bin/foobar` can trigger shell validation/creation-path differences.
- `EXPIRE=2007-12-02` may force immediate-expired account semantics, affecting assertions if test is not scoped carefully.
- `GROUP=10` assumes group ID meaning; behavior may differ across environments if not sandboxed.
- Because this file does not show subgid keys itself, subgid-invalid behavior likely depends on additional files in the same test case.

### Study notes
- Verify where the test injects this file and whether `useradd -D` or direct user creation paths are used.
- Cross-check sibling fixture files for actual `SUB_GID_*` values to understand why this case is named `invalid_subgid_configuration1`.
- Confirm whether the test expects warnings, hard failure, or fallback behavior when defaults are inconsistent.

