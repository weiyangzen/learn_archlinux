# Research: sources/base-system/shadow/tests/log/faillog/40_faillog-l-a-u_range_open/config/etc/pam.d/login

Source group: `group-006451-a079ad5c2873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/40_faillog-l-a-u_range_open/config/etc/pam.d/login`

**Purpose**
- PAM stack for the `login` service used in a Shadow test fixture (`faillog` scenario).
- Models real-world login policy while explicitly enabling failure counting (`pam_tally.so per_user`) for test coverage around `faillog` behavior.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: enforces 3s auth failure delay.
- `auth [...] pam_securetty.so`: blocks root login on insecure TTYs with nuanced control flags (`user_unknown=bad`, `default=die`).
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key test-relevant hook; tracks auth failures per user.
- `@include common-auth|common-account|common-session|common-password`: delegates core auth/account/session/password behavior to distro defaults.
- `session ... pam_selinux.so close/open`: SELinux context cleanup before, and proper context setup after, session stack.
- Session UX/environment modules: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.

**Dependencies**
- PAM runtime and module set: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, and `common-*` PAM include files.
- Optional behavior depends on SELinux availability/state.

**Integration role in this test area**
- Acts as fixture input under `tests/log/faillog/...`, shaping how login attempts are counted/logged.
- Ensures per-user tally semantics are present so `faillog -a/-u` range-open test scenarios exercise meaningful failure state.

**Risks / edge cases**
- `pam_tally.so` is legacy on some systems (often replaced by `pam_tally2`/`pam_faillock`), so behavior portability may vary.
- Control-flag choices in `pam_securetty.so` affect user enumeration vs root-password exposure tradeoff.
- `optional` modules (`pam_lastlog`, `pam_motd`, `pam_mail`) can differ across environments without hard failure, potentially masking fixture drift.
- SELinux module ordering is critical; reordering can produce wrong-context execution.

**Study notes**
- For this test, prioritize tracing auth path order and control flags in `auth` stack, especially around `pam_tally.so`.
- Compare with host distro PAM defaults to detect fixture-vs-runtime differences when reproducing failures.
- If investigating regressions, verify whether the environment still supports `pam_tally.so` semantics expected by the test.

