# Research: sources/base-system/shadow/tests/usertools/usermod/46_usermod-u_checks_mailbox_owner/config/etc/default/useradd

Source group: `group-008198-8dd9ce36524c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/46_usermod-u_checks_mailbox_owner/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` test (`46_usermod-u_checks_mailbox_owner`) that overrides `/etc/default/useradd` defaults to force deterministic account metadata (shell/home/group/inactive/expire) during test setup. It helps validate mailbox-owner behavior under nonstandard account defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell to verify logic does not assume a valid/common shell.
- `GROUP=10`: fixed default group when `useradd -n` path is used.
- `HOME=/tmp`: redirects default home creation/location away from normal `/home`.
- `INACTIVE=12`: password inactivity lock window (days) after expiry.
- `EXPIRE=2007-12-02`: hard default account expiry date (historical/past date).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, leaving behavior to tool defaults/runtime flags.

### Dependencies
- Consumed by Shadow `useradd(8)` defaults parser in test environment.
- Indirectly affects `usermod` mailbox-owner checks because created test users/mailboxes inherit these defaults.
- Depends on test harness correctly bind-mounting or injecting this file as `/etc/default/useradd`.

### Integration role
- Acts as controlled baseline config for user creation in this specific test scenario.
- Ensures mailbox ownership assertions are evaluated with predictable uid/gid/home/shell/account-state inputs.
- Supports regression coverage for interactions between account metadata and mailbox handling.

### Risks / edge cases
- `EXPIRE` in the past can make accounts immediately expired; tests must explicitly handle/expect this.
- Nonexistent shell path (`/bin/foobar`) may break environments that validate shell existence.
- `HOME=/tmp` can cause collisions or cleanup issues if tests run in parallel/shared tmp.
- Commented `CREATE_MAIL_SPOOL` means distro/build defaults may influence spool creation unless test forces it elsewhere.

### Study notes
- Check the paired test script for whether it uses `useradd -n`, `-m`, or explicit shell/home overrides; these determine which defaults actually matter.
- Verify if mailbox creation is expected from `useradd` default policy or from separate setup steps.
- If porting tests across distros, pay attention to differing default mail spool and shell validation behavior.

