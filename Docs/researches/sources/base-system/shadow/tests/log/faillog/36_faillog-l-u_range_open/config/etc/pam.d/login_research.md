# Research: sources/base-system/shadow/tests/log/faillog/36_faillog-l-u_range_open/config/etc/pam.d/login

Source group: `group-006435-16ecb6c9e0be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/36_faillog-l-u_range_open/config/etc/pam.d/login`

**Purpose**
- PAM stack for Shadow `login` service used in this test fixture; defines auth/account/session/password behavior around console login, including faillog-related tracking (`pam_tally.so per_user`).

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: adds 3s failure delay (microseconds).
- `auth [...] pam_securetty.so`: restricts `root` login to secure TTYs with nuanced control flags (`user_unknown=bad`, `default=die`).
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: explicit faillog/tally integration for per-user failure counting.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: pulls distro-level shared PAM policy.
- SELinux hooks:
  - `session ... pam_selinux.so close` at session start of stack (cleanup old context).
  - `session ... pam_selinux.so open` near end (enter user context).
- Environment/session UX modules: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, optional `pam_group`.

**Dependencies**
- PAM runtime and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, `pam_group`.
- External config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, plus included `common-*` PAM files.

**Integration role in this test area**
- Fixture input for shadow `faillog` test (`36_faillog-l-u_range_open`), likely ensuring login attempts generate tally/faillog side effects under realistic PAM ordering and controls.

**Risks / gotchas**
- `pam_tally.so` is legacy in some PAM ecosystems; behavior may differ vs `pam_tally2`/`pam_faillock`.
- Security/control-flag semantics are order-sensitive; changing `pam_securetty` control type affects root prompt behavior and user-enumeration tradeoff.
- `@include common-*` introduces host-policy variability; test determinism depends on pinned fixture content.
- SELinux module presence/absence changes effective path (`module_unknown=ignore`), which can hide policy issues in non-SELinux environments.

**Study notes**
- For faillog-focused analysis, prioritize interaction between `pam_tally.so per_user`, auth failure flow, and `pam_nologin`/`pam_securetty` short-circuit behavior.
- Verify whether test harness expects historical tally file format and whether module deprecation impacts reproducibility across PAM versions.

