# Research: sources/base-system/shadow/tests/log/faillog/38_faillog-l-a-u_range/config/etc/pam.d/login

Source group: `group-006443-8c07d26d493e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/38_faillog-l-a-u_range/config/etc/pam.d/login`

**Purpose**
- PAM policy for the `login` service, used here as test fixture config in Shadow’s `faillog` test scenario.
- Explicitly enables failed-login counting via `pam_tally.so` (`auth required ... per_user`) to support faillog-related assertions.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: 3s failure delay.
- `auth [...] pam_securetty.so`: root login restriction on insecure TTYs with custom control map (`success=ok ... default=die`).
- `auth requisite pam_nologin.so`: blocks non-root login when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: per-user failure tally hook (key to faillog behavior).
- `session ... pam_selinux.so close` first, and `session ... pam_selinux.so open` last: SELinux context handling around session lifecycle.
- `session required pam_env.so readenv=1` and `... envfile=/etc/default/locale`: environment/locale import.
- Includes shared PAM stacks:
  - `@include common-auth`
  - `@include common-account`
  - `@include common-session`
  - `@include common-password`
- Optional session UX modules: `pam_lastlog`, `pam_motd`, `pam_mail`; limits via `pam_limits`.

**Dependencies**
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*.conf`, common PAM include files.

**Integration role**
- Bridges Shadow login behavior with system PAM policy; in this test path, it specifically ensures failed auth attempts are persisted in a way `faillog` commands can inspect (including user-range queries).

**Risks / sharp edges**
- PAM order/control flags are fragile; moving `pam_tally` or SELinux lines can change behavior significantly.
- `pam_securetty` control choices trade off root UX vs user enumeration exposure (already noted in comments).
- `pam_tally` is legacy on some systems (often replaced by `pam_tally2`/`pam_faillock`), which can affect portability of the fixture.

**Study notes**
- Read this file as a phase pipeline: `auth` -> `account` -> `session` -> `password`.
- For faillog tests, focus first on `auth required pam_tally.so per_user` and whether test harness simulates `login` through PAM or via direct file manipulation.

