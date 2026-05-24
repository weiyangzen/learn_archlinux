# Research: sources/base-system/shadow/tests/log/faillog/42_faillog-m/config/etc/pam.d/login

Source group: `group-006458-23e6bdaac0f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/42_faillog-m/config/etc/pam.d/login`

**Purpose**
- PAM policy for the Shadow `login` service used in this test fixture.
- Explicitly includes faillog support (`pam_tally.so per_user`) while preserving a fairly complete login stack (auth, account, session, password, SELinux/env/motd/mail/limits).

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: 3s auth failure delay.
- `auth ... pam_securetty.so`: restricts root login to secure TTYs with custom control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog-related line; records/controls failed auth counts per user.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: delegates baseline distro auth/account/session/password behavior.
- SELinux session hooks:
  - close early: `pam_selinux.so close`
  - open late: `pam_selinux.so open`
- Environment setup via `pam_env.so` (`/etc/environment` and `/etc/default/locale`).
- Optional session UX/accounting modules: `pam_lastlog.so`, `pam_motd.so`, `pam_mail.so`, plus `pam_limits.so`.

**Dependencies**
- PAM modules present on system: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, plus included `common-*` PAM snippets.

**Integration role**
- Acts as the test’s `login` PAM stack under `shadow/tests/log/faillog/...`.
- Ensures failed-login tracking behavior is exercised in a realistic stack, not in isolation.
- Bridges older `login.defs` semantics to PAM module equivalents (as comments note).

**Risks / edge cases**
- `pam_tally.so` is legacy in many modern systems (often replaced by `pam_tally2`/`pam_faillock`); module availability/behavior may vary by distro.
- Control-flag choices in `pam_securetty.so` affect user-enumeration vs root-password prompt behavior on insecure lines.
- Ordering is sensitive:
  - SELinux close must remain first session rule.
  - SELinux open should remain near end before user-context session execution.
- `@include common-*` introduces host-specific behavior; test reproducibility depends on those included files.

**Study notes**
- For faillog-focused analysis, trace auth flow order: `pam_faildelay` → `pam_securetty` → `pam_nologin` → `pam_tally` → `common-auth`.
- Compare this fixture with other test variants to see how `pam_tally` options or module order change expected logging/output.
- Validate whether target environment’s PAM stack still supports `pam_tally.so` to avoid false negatives in historical tests.

