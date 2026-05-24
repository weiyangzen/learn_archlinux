# Research: sources/base-system/shadow/tests/log/faillog/58_faillog-l_no_failcount/config/etc/pam.d/login

Source group: `group-006518-8e365224338a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/58_faillog-l_no_failcount/config/etc/pam.d/login`

**Purpose**
- PAM stack fixture for Shadow `login` service used in a `faillog` test scenario (`58_faillog-l_no_failcount`).
- Models a realistic Debian-style `/etc/pam.d/login` with explicit faillog-related auth accounting.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: enforces login failure delay.
- `auth [...] pam_securetty.so`: root TTY restriction logic with custom control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key test-relevant line; enables per-user failure counting.
- `session ... pam_selinux.so close/open`: SELinux context handling at session boundaries.
- `session required pam_env.so ...`: environment loading from `/etc/environment` and `/etc/default/locale`.
- `@include common-auth/common-account/common-session/common-password`: defers core auth/account/session/password policy to shared PAM snippets.
- Optional session UX/accounting modules: `pam_lastlog`, `pam_motd`, `pam_mail`, plus `pam_limits`.

**Dependencies**
- PAM framework and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, and `common-*` PAM include files.

**Integration role in this test**
- Provides the authentication/session policy context under which `faillog` behavior is exercised.
- `pam_tally.so per_user` is the central hook connecting login failures to per-user counters, relevant to validating `faillog -l` behavior when no failcount is expected/present.

**Risks / caveats**
- Module order is security-sensitive; moving `pam_selinux` or auth gates can change semantics.
- Behavior depends on included `common-*` files not shown here; test outcomes may vary with those fixtures.
- `pam_tally` is legacy on some systems (often replaced by newer tally/faillock modules), so portability across distros/PAM versions may differ.
- Comments describe alternative control-flag choices that would materially alter root/user enumeration behavior.

**Study notes**
- For this work item, focus on auth-stage failure accounting (`pam_tally per_user`) versus informational session modules.
- Treat this as test fixture policy, not necessarily production-recommended PAM hardening.
- If tracing failures, inspect both this file and referenced `common-auth` stack to see where auth success/failure is finalized.

