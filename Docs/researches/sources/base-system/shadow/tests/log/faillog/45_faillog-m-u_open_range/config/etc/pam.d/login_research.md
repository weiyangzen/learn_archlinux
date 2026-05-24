# Research: sources/base-system/shadow/tests/log/faillog/45_faillog-m-u_open_range/config/etc/pam.d/login

Source group: `group-006470-06242aafd9bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/45_faillog-m-u_open_range/config/etc/pam.d/login`

### Purpose
PAM stack fixture for the Shadow `login` service used by this `faillog` test case.  
It models a realistic distro-style `login` policy while explicitly enabling faillog-related counting via `pam_tally.so per_user`.

### Important symbols / configuration
- `auth optional pam_faildelay.so delay=3000000`
  - Enforces 3s auth failure delay.
- `auth [...] pam_securetty.so`
  - Restricts root login to secure TTYs with explicit control flags.
- `auth requisite pam_nologin.so`
  - Blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`
  - Key test-relevant line: per-user failed-auth accounting.
- `@include common-auth|common-account|common-session|common-password`
  - Pulls in shared PAM policy from system defaults.
- `session ... pam_selinux.so close/open`
  - SELinux context handling at session boundaries.
- Session extras: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, optional `pam_group`.

### Dependencies
- PAM core + module `.so` files:
  - `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced:
  - `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, and `common-*` PAM include files.

### Integration role
- Acts as test input under `tests/log/faillog/.../config/etc/pam.d/login`.
- Provides the authentication/session flow that the faillog test (`45_faillog-m-u_open_range`) exercises, especially the failed-login accounting path through `pam_tally`.

### Risks / edge cases
- `pam_tally.so` is legacy on many systems (often superseded by `pam_tally2`/`pam_faillock`), so portability of this fixture may vary.
- Behavior depends on included `common-*` files; test outcomes can drift if those fixtures differ from expected baseline.
- `pam_securetty` control flags are security-sensitive; small control changes alter prompt/deny semantics for root/unknown users.
- SELinux modules are conditionally tolerant (`module_unknown=ignore`) but still alter flow on SELinux-enabled environments.

### Study notes
- For this test family, trace auth order up to and including `pam_tally.so` to understand when counters increment.
- Verify how the test harness supplies `common-*` and referenced `/etc/security/*` files; those may materially affect observed faillog behavior.
- Compare with neighboring test fixtures to see what this case changes specifically for “`-m -u` open range” coverage.

