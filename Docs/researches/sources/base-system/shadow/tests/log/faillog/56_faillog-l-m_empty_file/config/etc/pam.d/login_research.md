# Research: sources/base-system/shadow/tests/log/faillog/56_faillog-l-m_empty_file/config/etc/pam.d/login

Source group: `group-006510-8fa55533e82a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/56_faillog-l-m_empty_file/config/etc/pam.d/login`

**Purpose**
- PAM service configuration for `login`, stored under a Shadow test fixture (`tests/log/faillog/...`).
- This fixture explicitly adds faillog-related accounting via `pam_tally.so per_user` to exercise faillog behavior in this test case.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: failure delay control.
- `auth [...] pam_securetty.so`: root login restricted to secure TTYs with custom control flags.
- `auth requisite pam_nologin.so`: blocks non-root login when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: per-user failure tallying (key line for faillog-focused tests).
- `session ... pam_selinux.so close` at top and `pam_selinux.so open` at end: SELinux context handling with order-sensitive placement.
- `@include common-auth/common-account/common-session/common-password`: delegates core auth/account/session/password policy to shared PAM stacks.
- Optional session UX/accounting modules: `pam_lastlog`, `pam_motd`, `pam_mail`, plus `pam_limits` and `pam_env`.

**Dependencies**
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External files referenced by modules/comments: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*.conf`, shared `common-*` PAM configs.

**Integration role**
- Acts as test-controlled login policy input for Shadow’s faillog test scenario.
- Bridges legacy `login.defs` behaviors into PAM modules (as documented in comments), matching realistic distro-style PAM login flow while injecting failure tally behavior.

**Risks / caveats**
- Module order is security-critical; moving SELinux lines or tally/nologin checks can change behavior materially.
- `pam_tally.so` is legacy on some systems (often replaced by newer mechanisms), so portability of this fixture may vary by distro/PAM version.
- Heavy reliance on `@include common-*` means behavior can drift if shared PAM stacks differ from expected test environment.

**Study notes**
- For this test, focus on how `pam_tally.so per_user` interacts with login attempts and faillog output when backing data is empty/corrupt (implied by case name).
- Distinguish fixture-local policy from host-global `common-*` includes when interpreting test outcomes.

