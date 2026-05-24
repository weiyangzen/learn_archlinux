# Research: sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/config/etc/pam.d/login

Source group: `group-006383-7c92b0cee322`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/23_faillog-a_removed_user/config/etc/pam.d/login`

### Purpose
PAM service policy for `login` used in a Shadow test fixture (`faillog` / removed-user scenario). It defines the authentication/account/session/password stack behavior that the test environment will execute, including faillog tracking via PAM.

### Important symbols / configuration
- `auth optional pam_faildelay.so delay=3000000`: introduces 3s failure delay.
- `auth [...] pam_securetty.so`: restricts root login to secure TTYs with explicit control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog-related rule; tracks failures per user.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: delegates most standard policy to shared include files.
- `session ... pam_selinux.so close/open`: SELinux context close/open around session lifecycle.
- Session helpers: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, optional `pam_group`.

### Dependencies
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced by modules:
  - `/etc/securetty`, `/etc/nologin`
  - `/etc/environment`, `/etc/default/locale`
  - `/etc/security/*` (`group.conf`, `limits.conf`, optional `time.conf`, `access.conf`)
  - Shared PAM include targets: `common-*`.

### Integration role in this test
Acts as the login-path policy input for the `23_faillog-a_removed_user` test case. The `pam_tally.so per_user` line is the critical integration point for validating faillog/tally behavior when users are removed, while the rest of the stack makes the fixture resemble a realistic distro login PAM chain.

### Risks / edge cases
- `pam_tally.so` is legacy on many modern systems (often replaced by `pam_tally2`/`pam_faillock`), so portability may vary.
- Behavior depends on included `common-*` files not shown here; test outcomes can shift if those differ.
- Control-flag semantics on `pam_securetty` are subtle and can affect username probing vs root safety tradeoffs.
- SELinux module behavior is conditional (`module_unknown=ignore`); results differ by host capabilities.

### Study notes
- Focus review on auth stack ordering: `pam_securetty`/`pam_nologin` before `common-auth`, then `pam_tally`.
- For removed-user faillog analysis, correlate this file with test assertions and any tally/faillog database handling in the same test directory.
- Treat comments as part of expected policy rationale; they document intended replacements for `login.defs` knobs.

