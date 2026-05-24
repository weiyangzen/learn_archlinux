# Research: sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/config/etc/pam.d/login

Source group: `group-006399-1423dff8a8f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/config/etc/pam.d/login`

**Purpose**
- Test fixture PAM stack for the `login` service in Shadow test data, with explicit faillog-related behavior enabled.
- Models a full distro-style `/etc/pam.d/login` so tests run against realistic auth/session ordering.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: login failure delay (3s) to slow brute force.
- `auth [...] pam_securetty.so`: root TTY restriction with custom control flags (`user_unknown=bad`, `default=die`) affecting failure semantics.
- `auth requisite pam_nologin.so`: blocks non-root login when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog/tally line; per-user failure accounting is explicitly enabled (“Added to support faillog”).
- `session ... pam_selinux.so close/open`: SELinux context handling at session start/end.
- `@include common-auth/common-account/common-session/common-password`: delegates core policy to shared PAM includes.
- Optional session UX/accounting modules: `pam_lastlog`, `pam_motd`, `pam_mail`, plus `pam_limits`, `pam_env`.

**Dependencies**
- PAM modules must exist in test/runtime environment: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, shared `common-*` PAM include files.

**Integration role**
- Supplies the login auth/session policy for this specific faillog test case (`27_faillog-r-a-u_range_removed_user`).
- The `pam_tally.so per_user` line is likely the direct hook producing/consulting failure counters that `faillog`-related test assertions depend on.

**Risks / compatibility**
- `pam_tally.so` is legacy on many modern systems; module availability/behavior may differ (replaced in some stacks), causing fixture drift.
- Heavy reliance on `@include common-*` means behavior can vary by base image if these include files are not pinned.
- Control-flag semantics on `pam_securetty.so` are subtle; small changes can alter root/unknown-user handling and test outcomes.
- SELinux module presence/state changes session path behavior (though flags try to tolerate unknown modules).

**Study notes**
- For this test family, inspect how `pam_tally` output is consumed by `faillog` assertions, especially around removed users and range filtering.
- Validate whether test harness provides deterministic `common-*` includes; if not, this file may not be fully self-contained.
- If porting tests to newer PAM stacks, map `pam_tally` expectations to the platform’s current failure-tracking module behavior.

