# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/default/useradd

Source group: `group-005744-e9c80ab83874`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in the `shadow` test scenario `32_chgpasswd_invalid_group`.  
It provides deterministic account-default settings in the test root so tools that consult `useradd` defaults behave predictably during the test.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to ensure tests do not rely on host defaults.
- `GROUP=10`: default primary group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date).
- `SKEL` and `CREATE_MAIL_SPOOL`: documented but commented out, so not active.
- File is largely comment-rich and mirrors upstream `useradd` default format expectations.

### Dependencies
- Parsed by `useradd`-related code paths from `shadow` tools.
- Depends on test harness mounting/redirecting config root so this file is read instead of host `/etc/default/useradd`.

### Integration role
- Sits under `tests/.../config/etc/default/`, indicating per-test configuration injection.
- Even though the test targets `chgpasswd` invalid-group behavior, this fixture helps isolate environment-wide account defaults to avoid host contamination and improve reproducibility across CI/local runs.

### Risks / edge cases
- `EXPIRE=2007-12-02` could trigger immediate-expiry behavior if code path unexpectedly creates users during test setup.
- `SHELL=/bin/foobar` may break flows that validate shell existence.
- `GROUP=10` assumes test environment semantics around GID 10; could differ from distro conventions if not fully isolated.
- Comment typo (`DHSELL`) is harmless but may confuse readers.

### Study notes
- This file is configuration data, not executable logic; behavior understanding requires tracing where test harness feeds this config into shadow tools.
- For debugging failures, verify which binaries in the scenario actually read `/etc/default/useradd` and whether they run under the test root/chroot.

