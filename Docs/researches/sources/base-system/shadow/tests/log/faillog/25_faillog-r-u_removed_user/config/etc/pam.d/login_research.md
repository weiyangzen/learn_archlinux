# Research: sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/config/etc/pam.d/login

Source group: `group-006391-93bb29ad06e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/config/etc/pam.d/login`

**Purpose**
- PAM stack for the `login` service, placed under a Shadow test fixture for `faillog` behavior (`25_faillog-r-u_removed_user`).
- Models a realistic distro-style `/etc/pam.d/login` so the test can exercise auth/session side effects (especially faillog-related accounting).

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: 3s failure delay.
- `auth ... pam_securetty.so`: root login restriction on insecure TTYs with explicit control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key addition called out as “Added to support faillog”.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: imports baseline PAM policy from shared files.
- `session ... pam_selinux.so close/open`: SELinux context handling at start/end boundaries.
- Session helpers: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, and optional `pam_group`.

**Dependencies**
- PAM modules present on system/test image: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, etc.
- External config/files read at runtime: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`.
- Included PAM snippets (`common-*`) must exist for full stack resolution.

**Integration role**
- Acts as the login-service auth/session policy consumed by Shadow login/faillog tests.
- The `pam_tally.so per_user` line is the direct integration point for per-user failure accounting behavior under test.
- Ordering (SELinux close first, open last) mirrors real-world PAM sequencing and can affect observed test outcomes.

**Risks / gotchas**
- Module availability mismatch can change behavior (`module_unknown=ignore` used only on SELinux lines).
- `pam_tally` behavior can vary by platform/PAM version; portability risk if environments use newer tally modules.
- `pam_securetty` control flags intentionally trade off between root typo UX and user-enumeration exposure (noted in comments).
- Reliance on `@include common-*` means hidden policy from included files may influence test determinism.

**Study notes**
- For this test case, inspect how `faillog -r -u` expectations map to `pam_tally` counters/state.
- Compare with sibling test fixtures to see if only `pam_tally`/faillog-related lines differ.
- Validate whether test harness stubs/provides `common-*` and referenced `/etc/security/*` files to avoid false negatives.

