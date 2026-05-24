# Research: sources/base-system/shadow/tests/log/faillog/55_faillog_no_changes/config/etc/pam.d/login

Source group: `group-006506-41047a544596`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/55_faillog_no_changes/config/etc/pam.d/login`

### Purpose
PAM stack definition for the `login` service, used here as a test fixture under Shadow’s `faillog` tests. It models a realistic `/etc/pam.d/login` with explicit faillog-related auth accounting (`pam_tally.so per_user`) and standard Debian-style `@include` chains.

### Important symbols / configuration
- `auth optional pam_faildelay.so delay=3000000`: failure delay (3s) to slow brute force.
- `auth [...] pam_securetty.so`: root login restriction to secure TTYs with nuanced control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: per-user failure counting (key for faillog behavior).
- `session ... pam_selinux.so close/open`: SELinux context cleanup first, context setup last.
- `session required pam_env.so ...`: environment loading from `/etc/environment` and `/etc/default/locale`.
- `@include common-auth|common-account|common-session|common-password`: delegates core auth/account/session/password policies to shared PAM includes.
- Optional UX/accounting modules: `pam_lastlog`, `pam_motd`, `pam_mail`, `pam_limits`, `pam_group`.

### Dependencies
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced by modules:
  - `/etc/securetty`, `/etc/nologin`
  - `/etc/environment`, `/etc/default/locale`
  - `/etc/security/group.conf`, `/etc/security/limits.conf`
  - plus `common-*` include files in PAM config set.

### Integration role
This file is part of a test config tree for `55_faillog_no_changes`; it provides the `login` PAM path that drives auth failure accounting behavior. The presence and ordering of `pam_tally.so per_user` is likely central to asserting “no changes” in faillog-related outputs in this scenario.

### Risks / edge cases
- `pam_tally.so` is legacy on many modern systems (often replaced by `pam_tally2`/`pam_faillock`), so portability/version drift is a risk.
- PAM order is security-critical; moving `pam_selinux` or `pam_nologin` can change behavior significantly.
- `pam_securetty` control flags trade off between root UX and user-enumeration exposure (noted in comments).
- `@include common-*` means effective behavior depends heavily on external include contents, not just this file.

### Study notes
- For this test, verify how harness supplies `common-*` files and whether `pam_tally` state files are mocked/reset.
- Compare with sibling test fixtures to isolate what “no changes” specifically means (no counter increment vs no log output delta).
- If failures are unexpected, inspect module availability in test environment first; missing PAM module semantics can alter flow.

