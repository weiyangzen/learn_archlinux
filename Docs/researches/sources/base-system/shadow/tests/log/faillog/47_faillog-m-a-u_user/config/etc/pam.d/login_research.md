# Research: sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/config/etc/pam.d/login

Source group: `group-006478-17f052402783`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/47_faillog-m-a-u_user/config/etc/pam.d/login`

**Purpose**
- PAM stack for the Shadow `login` service, used here as a test fixture in a `faillog`-focused test case.
- Explicitly adds `pam_tally.so per_user` to track per-user authentication failures (comment says “Added to support faillog”).

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: enforces 3s failure delay.
- `auth [success=ok ... default=die] pam_securetty.so`: root-on-secure-TTY policy with detailed control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog/tally behavior under test.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: delegates core auth/account/session/password policy to distro-wide PAM includes.
- SELinux session guards:
  - early close: `pam_selinux.so close`
  - late open: `pam_selinux.so open`
- Session environment and UX modules: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.

**Dependencies**
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced by modules: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, `common-*` PAM include files.

**Integration role**
- Represents realistic login-time PAM behavior while injecting faillog-related accounting.
- Sits between service-specific gatekeeping (`securetty`, `nologin`, `pam_tally`) and shared system policy (`common-*` includes).
- Module order is intentional: pre-auth controls first, then shared auth, then session setup/finalization.

**Risks / edge cases**
- `pam_tally.so` is legacy on many systems (often replaced by `pam_tally2`/`pam_faillock`), so portability across PAM versions can break tests.
- Control-flag semantics on `pam_securetty.so` affect root prompt behavior and user-enumeration tradeoffs.
- SELinux ordering is sensitive; moving `close/open` lines can cause wrong domain/context behavior.
- Behavior depends heavily on included `common-*` files, which may vary by distro/image.

**Study notes**
- For faillog-related tests, inspect interaction between `pam_tally.so per_user` and the `common-auth` chain (success/failure paths).
- Validate expected effects under presence/absence of `/etc/nologin` and insecure TTY conditions.
- If reproducing outside this fixture, confirm module availability and PAM implementation version first.

