# Research: sources/base-system/shadow/tests/log/faillog/03_faillog_format/config/etc/pam.d/login

Source group: `group-006315-13c154aabf01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/03_faillog_format/config/etc/pam.d/login`

### Purpose
Defines the PAM stack for the `login` service in the shadow test fixture, with explicit support for faillog-style failure counting (`pam_tally.so per_user`) and standard auth/account/session behavior.

### Important symbols and configuration
- `auth optional pam_faildelay.so delay=3000000`: enforces 3s minimum failure delay.
- `auth [...] pam_securetty.so`: restricts root login to secure TTYs with custom control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog-related line; per-user failed-auth tallying.
- `session ... pam_selinux.so close` at session start and `pam_selinux.so open` at end: SELinux context cleanup/restore around session.
- `session required pam_env.so ...`: imports environment from `/etc/environment` and `/etc/default/locale`.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: defers core policy to shared Debian-style PAM includes.
- Optional UX/session modules: `pam_lastlog`, `pam_motd`, `pam_mail`, plus limits via `pam_limits`.

### Dependencies
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, and the `common-*` PAM include files.
- SELinux runtime behavior affects success/failure paths for `pam_selinux.so`.

### Integration role
- Acts as a test-controlled `login` PAM policy under `tests/log/faillog/...`, likely to validate formatting/behavior of failed-login logging/tally output.
- Bridges legacy `login.defs`-style behaviors (comments note replacements) into PAM module equivalents.
- Ensures both auth gating and session setup are represented, so faillog behavior is exercised in realistic login flow.

### Risks and edge cases
- `pam_tally.so` is legacy on many modern systems (often replaced by `pam_tally2`/`pam_faillock`), so portability of this fixture may vary.
- `pam_securetty.so` control semantics can influence user-enumeration vs root-password exposure tradeoffs (as comments note).
- Behavior depends heavily on included `common-*` stacks; test outcomes may drift if those files differ across environments.
- SELinux module ordering is sensitive; incorrect order can cause wrong-domain execution or unexpected auth/session failures.

### Study notes
- For faillog-focused analysis, center on `pam_tally.so per_user` plus where in the `auth` chain it executes.
- Compare this fixture with other test PAM configs in the same tree to see what is minimally required for reproducible faillog output.
- If reproducing failures, inspect module availability and include-file contents first, then SELinux enabled/disabled state.

