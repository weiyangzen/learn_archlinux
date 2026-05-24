# Research: sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config/etc/default/useradd

Source group: `group-004674-74dd1e0348f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in the `shadow` chroot test scenario. It defines non-default account creation parameters so test flows can verify how tools behave when system defaults are overridden.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: Forces an unusual default shell value (useful for detecting whether defaults are read/applied).
- `GROUP=10`: Sets fallback primary group when `useradd -n` path is used.
- `HOME=/tmp`: Changes default home base directory for new users.
- `INACTIVE=12`: Sets days after password expiry before account disable.
- `EXPIRE=2007-12-02`: Fixed default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional behaviors not enabled in this fixture.

### Dependencies
- Consumed by `useradd(8)` behavior in the test environment.
- Indirectly relevant to `chpasswd` tests because account attributes can affect authentication/account-state outcomes in PAM-related flows.
- Depends on test chroot using this file as `/etc/default/useradd`.

### Integration Role
Provides deterministic account-creation defaults during the `02_chpasswd--root_pam` test setup/execution, helping isolate whether password/PAM behavior is influenced by account metadata derived from `useradd` defaults.

### Risks / Fragility
- `EXPIRE=2007-12-02` is always in the past now; accounts may be immediately expired, which can be intentional but brittle if test intent is unclear.
- `SHELL=/bin/foobar` may point to a non-existent shell; can trigger side effects in tools that validate shells.
- `HOME=/tmp` can create collisions or cleanup issues in shared test runs.
- Semantics around `GROUP` only apply in specific `useradd` flag combinations (`-n`), so test coverage may be narrower than expected.

### Study Notes
- Verify where this fixture is mounted/copied in the chroot and whether the test explicitly relies on each overridden field.
- Cross-check the test assertions for account expiry/lock behavior to confirm `EXPIRE` and `INACTIVE` are deliberate signal values.
- Confirm whether `/bin/foobar` existence is required or intentionally absent for negative-path validation.

