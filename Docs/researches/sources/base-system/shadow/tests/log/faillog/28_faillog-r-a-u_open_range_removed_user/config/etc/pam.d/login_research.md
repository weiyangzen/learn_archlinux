# Research: sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/config/etc/pam.d/login

Source group: `group-006403-e62d37e25b5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/28_faillog-r-a-u_open_range_removed_user/config/etc/pam.d/login`

**Purpose**
- PAM stack for the `login` service used by this Shadow test fixture.
- Configures authentication/session behavior relevant to faillog tracking, especially via `pam_tally.so per_user`, in a scenario about removed users and faillog range handling.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: adds 3s failure delay.
- `auth [...] pam_securetty.so`: restricts root login to secure TTYs with explicit control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog-related module in this fixture; per-user failure counting.
- `@include common-auth/common-account/common-session/common-password`: imports distro baseline PAM policy.
- `session ... pam_selinux.so close/open`: SELinux context teardown/setup around session.
- `session required pam_env.so ...`: environment loading from `/etc/environment` and `/etc/default/locale`.
- Optional session modules: `pam_lastlog`, `pam_motd`, `pam_mail`, plus `pam_limits`.

**Dependencies**
- PAM modules must exist in the test environment: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- Included files must be present and coherent: `common-*` PAM includes.
- External config files affect behavior: `/etc/securetty`, `/etc/nologin`, `/etc/security/*`, `/etc/environment`, `/etc/default/locale`.

**Integration role**
- Provides realistic login-path policy for Shadow’s faillog tests instead of minimal mocking.
- Ensures authentication attempts flow through faillog-capable accounting (`pam_tally`) while preserving normal login-side effects and ordering constraints (notably SELinux and common includes).

**Risks / gotchas**
- `pam_tally.so` is legacy on some systems (often replaced by `pam_tally2`/`pam_faillock`), so portability/version drift is a risk.
- Behavior is highly order-sensitive in PAM; moving `pam_tally`, `pam_securetty`, or SELinux lines can change test outcomes.
- Included `common-*` files can introduce host-specific variance if fixture isolation is incomplete.
- `requisite` vs `required` semantics here materially affect prompt/deny flow and can alter expected faillog increments.

**Study notes**
- Focus on control flags and module order, not just module presence.
- For this test family, correlate `pam_tally per_user` outcomes with removed-user handling logic in faillog tooling.
- Validate whether the test harness pins PAM module versions; if not, note potential false failures from distro differences.

