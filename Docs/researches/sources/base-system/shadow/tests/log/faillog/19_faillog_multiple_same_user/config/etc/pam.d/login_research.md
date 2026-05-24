# Research: sources/base-system/shadow/tests/log/faillog/19_faillog_multiple_same_user/config/etc/pam.d/login

Source group: `group-006367-301615896db0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/19_faillog_multiple_same_user/config/etc/pam.d/login`

### Purpose
PAM stack fixture for Shadow `login` service used in a faillog-focused test scenario.  
It models a realistic `/etc/pam.d/login` while explicitly enabling per-user failed-login counting via `pam_tally.so per_user`.

### Important Symbols / Configuration
- `auth optional pam_faildelay.so delay=3000000`: failure delay (3s) to slow brute force.
- `auth ... pam_securetty.so`: root login restricted to secure TTYs with custom control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key test-relevant rule; tracks failed auth attempts per user.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: delegates core auth/account/session/password behavior to shared PAM includes.
- `session ... pam_selinux.so close/open`: SELinux context cleanup/open around session lifecycle.
- Session usability modules:
  - `pam_env.so` (environment + locale),
  - `pam_limits.so`,
  - `pam_lastlog.so`,
  - `pam_motd.so`,
  - `pam_mail.so`.

### Dependencies
- PAM modules present on system: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, shared `common-*` PAM include files, optional `/etc/security/*` policy files.
- SELinux availability affects `pam_selinux` behavior but stack tolerates module absence (`module_unknown=ignore`).

### Integration Role
This file is a test input/config fixture under Shadow test tree, not just generic distro config.  
Its critical integration point for this test group is the `pam_tally.so per_user` auth hook, which feeds faillog-related behavior under repeated login attempts for the same user.

### Risks / Edge Cases
- Behavior depends heavily on host PAM module set and versions; missing/renamed modules can alter test outcomes.
- `@include common-*` introduces non-local variability from shared PAM policy.
- `pam_securetty` control semantics are security-sensitive; small control-flag changes can affect prompt/deny behavior and user-enumeration characteristics.
- SELinux rules are order-sensitive (`close` early, `open` late); reordering can cause context issues.

### Study Notes
- For this work item, prioritize understanding how `pam_tally.so per_user` interacts with `common-auth` outcome paths and failure counting boundaries.
- Confirm whether tests assume tally state persistence/reset across attempts and how that maps to this stack ordering.
- Keep in mind comments in file are part of intended semantics (legacy option replacements from `login.defs`).

