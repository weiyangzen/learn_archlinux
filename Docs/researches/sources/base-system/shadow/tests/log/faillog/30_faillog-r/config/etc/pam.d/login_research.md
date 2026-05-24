# Research: sources/base-system/shadow/tests/log/faillog/30_faillog-r/config/etc/pam.d/login

Source group: `group-006411-791a5087f74e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/30_faillog-r/config/etc/pam.d/login`

### Purpose
Test fixture PAM policy for the `login` service in Shadow’s `faillog` test area. It models a realistic `/etc/pam.d/login` stack, with explicit inclusion of failure counting (`pam_tally.so per_user`) to support faillog-related behavior.

### Important symbols / configuration
- `auth optional pam_faildelay.so delay=3000000`: sets auth failure delay (3s).
- `auth [...] pam_securetty.so`: root login restrictions on insecure TTYs with custom control flags.
- `auth requisite pam_nologin.so`: blocks non-root login when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: per-user auth failure tallying (key for faillog test intent).
- `session ... pam_selinux.so close/open`: SELinux context teardown/setup around session lifecycle.
- `session required pam_env.so ...`: loads environment from `/etc/environment` and `/etc/default/locale`.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: defers core auth/account/session/password policy to shared PAM includes.
- Optional session modules:
  - `pam_limits.so` (limits),
  - `pam_lastlog.so` (last login output),
  - `pam_motd.so` (MOTD),
  - `pam_mail.so standard` (mail status + `MAIL` env).

### Dependencies
- PAM framework and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- Referenced config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, shared `common-*` PAM include files.
- SELinux presence is optional but handled via tolerant control syntax (`module_unknown=ignore`).

### Integration role
- Acts as a login-policy input under test data for Shadow’s faillog-related test scenario (`30_faillog-r`).
- Ensures auth path includes both standard auth includes and explicit tallying behavior, so tests can observe/validate failure logging semantics in a near-realistic PAM chain.

### Risks / edge cases
- Heavily environment-dependent: behavior changes if any included `common-*` file differs.
- `pam_tally.so` availability/semantics can vary by distro/module set; missing module would alter expected test behavior.
- Control-flag complexity (`[success=ok ... default=die]`) can produce non-obvious auth flow outcomes.
- SELinux branches may be no-ops or hard failures depending on module presence and return codes.

### Study notes
- For understanding faillog test outcomes, trace auth order first: `faildelay -> securetty -> nologin -> pam_tally -> common-auth`.
- Treat `@include common-*` as the major hidden variable; inspect those files when reproducing or debugging.
- Distinguish policy comments (“replaces login.defs setting”) from enforced behavior; only uncommented lines are active.

