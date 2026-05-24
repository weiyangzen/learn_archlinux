# Research: sources/base-system/shadow/tests/log/faillog/46_faillog-m-u_range_open/config/etc/pam.d/login

Source group: `group-006474-d7254e7b2fb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/46_faillog-m-u_range_open/config/etc/pam.d/login`

**Purpose**
- PAM stack for the `login` service, staged under a Shadow test fixture.
- In this test context, it explicitly enables failure accounting via `pam_tally.so per_user` (“Added to support faillog”), which is central to `faillog` behavior validation.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: adds auth failure delay.
- `auth ... pam_securetty.so`: root-only-on-secure-tty enforcement with custom control map.
- `auth requisite pam_nologin.so`: blocks non-root login when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: per-user auth failure tallying (key for faillog tests).
- `@include common-auth`, `common-account`, `common-session`, `common-password`: imports distro/common PAM policy layers.
- `session ... pam_selinux.so close` early and `pam_selinux.so open` late: SELinux context handling with strict ordering.
- Session modules for environment, limits, lastlog, motd, and mail: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.

**Dependencies**
- PAM runtime and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced by modules: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, and included `common-*` PAM snippets.

**Integration role**
- Acts as the login auth/session policy consumed by Shadow login-related tests.
- The `pam_tally.so per_user` line ties auth failures to per-user counters that `faillog` commands inspect/manipulate, so test outcomes depend on this stack being active.

**Risks / sensitivities**
- Ordering is security- and behavior-critical (notably SELinux close/open placement).
- `pam_securetty` control behavior can affect prompt/reject flow and user-enumeration exposure (noted in comments).
- Reliance on `pam_tally` may be portability-sensitive on systems where module naming/availability differs.
- Included `common-*` files can introduce host-policy variance if fixture isolation is incomplete.

**Study notes**
- For this test family, verify whether failures are generated through `login` path that actually loads this PAM file.
- Confirm how `per_user` tally state maps to `faillog -m -u <range>` expectations in adjacent test scripts/data.
- Check whether fixture provides deterministic `common-*` includes; otherwise test behavior may drift across environments.

