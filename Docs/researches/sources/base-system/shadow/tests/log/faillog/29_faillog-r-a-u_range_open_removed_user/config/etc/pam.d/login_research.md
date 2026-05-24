# Research: sources/base-system/shadow/tests/log/faillog/29_faillog-r-a-u_range_open_removed_user/config/etc/pam.d/login

Source group: `group-006407-c194c481af08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/29_faillog-r-a-u_range_open_removed_user/config/etc/pam.d/login`

**Purpose**
- PAM stack for the `login` service used by this Shadow test fixture.
- Specifically includes faillog-related accounting (`pam_tally.so per_user`) to exercise behavior around failed-login records in the `faillog` test scenario.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: adds failure delay (3s).
- `auth [...] pam_securetty.so`: root tty restriction with explicit control map (`user_unknown=bad`, `default=die`) affecting failure flow.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key test-relevant line; tracks failures per user.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: delegates core auth/account/session/password handling to shared PAM snippets.
- Dual SELinux session hooks:
  - `pam_selinux.so close` early in session chain.
  - `pam_selinux.so open` late in session chain.
- Session environment and policy modules: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- Optional/commented controls for `pam_issue`, `pam_time`, `pam_access`, `pam_group`.

**Dependencies**
- PAM runtime and module set: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, plus included `common-*` files.
- External policy/config files referenced by modules:
  - `/etc/securetty`, `/etc/nologin`
  - `/etc/environment`, `/etc/default/locale`
  - `/etc/security/*` (limits/group/time/access configs)
  - `/etc/login.defs` interplay noted in comments.

**Integration role**
- Acts as the test’s service-level PAM policy input under `tests/log/faillog/.../config/etc/pam.d/login`.
- Ensures failed-auth behavior is recorded through `pam_tally` so Shadow faillog tooling/tests can validate log/accounting behavior in this scenario.

**Risks / sensitivity**
- Control-flag changes (especially `pam_securetty` and `pam_nologin`) can alter prompt/reject behavior and break expected auth-flow outcomes.
- Reordering/removing SELinux session hooks can change session-domain handling.
- Switching `pam_tally` semantics or module availability may invalidate faillog-related assertions.
- Heavy reliance on `@include common-*` means fixture behavior depends on companion PAM config not shown here.

**Study notes**
- For this test family, prioritize tracing `pam_tally.so per_user` effects and how failed attempts are attributed when users are missing/removed.
- Validate expected module ordering assumptions (auth gates before includes, SELinux close/open bracketing session lifecycle).
- Cross-check whether the test harness provides matching `common-*` and security config files, since they materially affect observed behavior.

