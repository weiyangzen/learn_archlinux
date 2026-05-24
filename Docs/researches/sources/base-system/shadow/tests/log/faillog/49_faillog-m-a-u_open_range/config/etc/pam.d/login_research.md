# Research: sources/base-system/shadow/tests/log/faillog/49_faillog-m-a-u_open_range/config/etc/pam.d/login

Source group: `group-006486-6a91acc72f2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/49_faillog-m-a-u_open_range/config/etc/pam.d/login`

- **Purpose:** PAM stack definition for the `login` service, used here as test fixture data for Shadow’s faillog-related test case (`49_faillog-m-a-u_open_range`). It models authentication/session behavior with faillog counting enabled.
- **Important symbols/configuration:**
  - `auth optional pam_faildelay.so delay=3000000`: 3s auth failure delay.
  - `auth [...] pam_securetty.so`: restrict root login to secure TTYs with explicit control-map behavior.
  - `auth requisite pam_nologin.so`: block non-root logins when `/etc/nologin` exists.
  - `auth required pam_tally.so per_user`: key faillog-related line; per-user failure accounting.
  - `@include common-auth/common-account/common-session/common-password`: defers core policy to shared PAM snippets.
  - `session ... pam_selinux.so close/open`: SELinux context handling at session boundaries.
  - `session required pam_env.so ...`, `pam_limits.so`; optional `pam_lastlog.so`, `pam_motd.so`, `pam_mail.so`.
- **Dependencies:** Linux-PAM module set (`pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, etc.), and external config files like `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, PAM `common-*` includes.
- **Integration role:** Acts as a realistic login-policy input for the Shadow test harness, specifically to exercise failure logging/count behavior (`pam_tally`) alongside normal login flow and control-flag interactions.
- **Risks / sensitivity:**
  - Module ordering is security-critical (notably `pam_selinux` close first, open near end; `pam_securetty` control semantics).
  - `pam_tally.so` behavior can vary by distro/PAM version; some systems favor newer tally/failure modules, so fixture portability may be limited.
  - Heavy reliance on `@include common-*` means effective behavior depends on external files not shown in this chunk.
- **Study notes:**
  - For this test, prioritize tracing auth path decisions from control flags before/after `pam_tally`.
  - Validate whether the test expects accounting side effects from `pam_tally` specifically versus generic PAM failure counting.
  - Treat comments as part of expected fixture intent: they document legacy `login.defs` replacement mapping and security tradeoffs.

