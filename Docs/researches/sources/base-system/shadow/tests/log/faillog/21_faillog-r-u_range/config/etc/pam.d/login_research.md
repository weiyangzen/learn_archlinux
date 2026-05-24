# Research: sources/base-system/shadow/tests/log/faillog/21_faillog-r-u_range/config/etc/pam.d/login

Source group: `group-006375-fdf5d60268ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/21_faillog-r-u_range/config/etc/pam.d/login`

**Purpose**
- PAM stack for the `login` service used in a shadow test fixture (`faillog` range test).
- Models a realistic `/etc/pam.d/login` while explicitly enabling failure accounting (`pam_tally.so per_user`) to support faillog-related behavior.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: enforces 3s auth failure delay.
- `auth [...] pam_securetty.so`: blocks root login on insecure TTYs with explicit control map.
- `auth requisite pam_nologin.so`: denies non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key line for per-user failed-login tracking.
- `@include common-auth|common-account|common-session|common-password`: delegates core auth/account/session/password logic to shared PAM includes.
- SELinux session hooks:
  - `pam_selinux.so close` early in session stack.
  - `pam_selinux.so open` at end for correct user context.
- Session modules for env, limits, lastlog, motd, mail (`pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`).

**Dependencies**
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced by modules:
  - `/etc/securetty`, `/etc/nologin`
  - `/etc/environment`, `/etc/default/locale`
  - shared PAM include files (`common-*`).

**Integration role in tests**
- Acts as the login-service PAM policy inside test config root.
- Ensures failed-login events are recorded in a way `faillog` test cases can exercise (especially user-range operations in this test directory).
- Shared includes keep fixture close to distro-style PAM composition rather than a minimal synthetic stack.

**Risks / edge cases**
- Behavior depends on presence/content of shared include files; fixture may be non-deterministic if those differ.
- `pam_securetty` control flags affect prompt/reject flow and can change observable auth behavior for invalid/root usernames.
- SELinux module availability/state can alter session outcomes despite `module_unknown=ignore`.
- `pam_tally.so` semantics are module/version-sensitive across environments; failure-count behavior may drift.

**Study notes**
- For faillog-focused debugging, inspect auth path ordering around `pam_tally.so` and `@include common-auth`.
- To reason about failures, separate:
  1. pre-auth gate modules (`pam_securetty`, `pam_nologin`),
  2. failure accounting (`pam_tally`),
  3. shared includes where password verification likely occurs.
- Session modules here are mostly orthogonal to faillog, except SELinux/session failures that can mask successful auth.

