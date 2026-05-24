# Research: sources/base-system/shadow/tests/log/faillog/31_faillog-r-u_open_range/config/etc/pam.d/login

Source group: `group-006415-91d7b5f446c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/31_faillog-r-u_open_range/config/etc/pam.d/login`

**Purpose**
- PAM stack for the `login` service, included here as test fixture config.
- It explicitly enables failure accounting (`pam_tally.so per_user`) to support faillog-related behavior under test.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: adds 3s auth failure delay.
- `auth [...] pam_securetty.so`: restricts root login to secure TTYs with explicit control map.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog/tally hook; per-user failure counting.
- `@include common-auth/common-account/common-session/common-password`: delegates most base auth/account/session/password policy.
- `session ... pam_selinux.so close` first, `pam_selinux.so open` last: SELinux context cleanup + reopen ordering.
- Session helpers: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, optional `pam_group`.

**Dependencies**
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced by modules:
  - `/etc/securetty`, `/etc/nologin`
  - `/etc/environment`, `/etc/default/locale`
  - `/etc/security/group.conf`, `limits.conf` (and optional `time.conf`, `access.conf`)
  - Included PAM fragments: `common-*`.

**Integration role**
- Defines how `login` attempts are authenticated and logged in this test environment.
- For faillog-focused tests, `pam_tally.so per_user` is the main integration point that can generate/read failure counters used by shadow/faillog tooling.

**Risks / caveats**
- `pam_tally.so` is legacy on many modern systems (often replaced by `pam_tally2`/`pam_faillock`); behavior may differ by distro/PAM version.
- Control-flag ordering is security-critical; changes around `pam_securetty`, `pam_nologin`, or SELinux placement can alter semantics significantly.
- Reliance on `@include common-*` means test behavior also depends on those included files, not just this file.

**Study notes**
- For this work item, focus on:
  - How `pam_tally.so per_user` affects faillog records and reset/range operations.
  - Whether test expectations assume specific module availability/version.
  - Interactions between hard-fail auth modules (`requisite/required`) and whether failed attempts are still tallied.

