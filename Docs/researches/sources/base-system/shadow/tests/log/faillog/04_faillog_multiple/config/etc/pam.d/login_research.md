# Research: sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/config/etc/pam.d/login

Source group: `group-006319-6fd40a3dc03e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/config/etc/pam.d/login`

### Purpose
PAM stack for the Shadow `login` service used in this test fixture. It defines authentication, account/session setup, logging behavior, and security controls relevant to faillog/tally behavior in `04_faillog_multiple`.

### Important symbols / configuration
- `pam_faildelay.so delay=3000000`: adds 3s auth failure delay.
- `pam_securetty.so` with explicit control map: restricts root login to secure TTYs and defines failure semantics (`user_unknown=bad`, `default=die`).
- `pam_nologin.so` (`requisite`): blocks non-root logins when `/etc/nologin` exists.
- `pam_tally.so per_user` (`auth required`): key faillog-related line; tracks per-user failed auth counts.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: delegates core auth/account/session/password policy to shared PAM includes.
- SELinux session hooks:
  - `pam_selinux.so close` early in session.
  - `pam_selinux.so open` late in session.
- Session environment and UX modules:
  - `pam_env.so` (reads `/etc/environment` and `/etc/default/locale`)
  - `pam_limits.so`, `pam_lastlog.so`, `pam_motd.so`, `pam_mail.so`.
- Optional/commented policy hooks: `pam_issue`, `pam_time`, `pam_access`.

### Dependencies
- PAM runtime and module `.so` files listed above.
- External config/files:
  - `/etc/securetty`, `/etc/nologin`
  - `/etc/environment`, `/etc/default/locale`
  - `/etc/security/limits.conf`, optionally `group.conf`, `time.conf`, `access.conf`.
- Shared PAM include files (`common-*`) must exist in test environment.

### Integration role in this test
Acts as the login-service policy input for shadow test logs, specifically ensuring failed-login accounting is active via `pam_tally.so per_user`. Other modules provide realistic baseline login semantics so tally/faillog behavior is exercised under near-system PAM conditions.

### Risks / edge cases
- `pam_tally.so` is legacy on many systems (often replaced by `pam_tally2`/`pam_faillock`); portability/version mismatch risk.
- Control-flag ordering is critical in PAM; moving modules can change auth outcomes and what gets counted.
- `pam_securetty` behavior for unknown users can affect enumeration resistance vs UX tradeoff (noted in comments).
- SELinux hooks are tolerant (`module_unknown=ignore`) but behavior differs when SELinux modules are missing vs enabled.

### Study notes
- For this fixture, focus on auth-phase ordering around `pam_tally.so` and `@include common-auth` to understand exactly when failure counters increment.
- Compare with other test configs to see whether tally counting is global vs per-user (`per_user` here is explicit).
- If reproducing failures, verify shared `common-*` includes because they can dominate effective auth flow despite this file’s local rules.

