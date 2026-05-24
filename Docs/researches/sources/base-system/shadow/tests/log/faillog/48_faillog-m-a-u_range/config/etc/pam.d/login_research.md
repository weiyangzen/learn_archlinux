# Research: sources/base-system/shadow/tests/log/faillog/48_faillog-m-a-u_range/config/etc/pam.d/login

Source group: `group-006482-05f0595e0c20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/48_faillog-m-a-u_range/config/etc/pam.d/login`

**Purpose**
- PAM stack definition for the `login` service, stored under a Shadow test fixture path.
- Likely used to exercise `faillog`/failure-count behavior in test scenarios (`pam_tally.so per_user` is explicitly added).

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: enforces 3s failure delay.
- `auth ... pam_securetty.so`: root login restriction on insecure TTYs with custom control map.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog-related hook in this fixture.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: delegates baseline policy to shared Debian-style PAM includes.
- SELinux session guards:
  - `pam_selinux.so close` at session start.
  - `pam_selinux.so open` at session end of stack ordering.
- Session modules for env/limits/logging UX: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.

**Dependencies**
- PAM runtime and module `.so`s referenced in file.
- External policy/config files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, and included `common-*` PAM files.
- Optional SELinux presence (`module_unknown=ignore` handles absence).

**Integration role**
- Bridges legacy `login.defs` behaviors into PAM modules (as comments note replacements).
- Provides a realistic login policy context so Shadow tests can validate faillog-related behavior under PAM-managed authentication/session flow.

**Risks / caveats**
- `pam_tally.so` dependency may be distro/version-sensitive; missing/deprecated module can break fixture portability.
- Heavy reliance on `@include common-*` means behavior can vary by host baseline PAM setup if not isolated in test environment.
- Control-flag choices (especially `pam_securetty.so`) affect enumeration/root-prompt behavior and can subtly alter expected auth flow.

**Study notes**
- Focus first on PAM control syntax (`required`, `requisite`, bracketed control maps).
- Trace auth order: `faildelay -> securetty -> nologin -> tally -> common-auth`.
- For faillog analysis, center on how `pam_tally.so per_user` interacts with downstream `common-auth` success/failure paths.

