# Research: sources/base-system/shadow/tests/log/faillog/09_faillog-u_range/config/etc/pam.d/login

Source group: `group-006335-22beb4f02b5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/09_faillog-u_range/config/etc/pam.d/login`

**Purpose**
- PAM stack fixture for the Shadow `login` service used in the `faillog` test scenario.
- Encodes authentication/session behavior expected by the test harness, especially failure accounting (`pam_tally.so per_user`).

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: enforces 3s auth failure delay.
- `auth [...] pam_securetty.so`: root login restricted to secure TTYs with explicit control-map behavior.
- `auth requisite pam_nologin.so`: blocks non-root logins if `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog-related hook; increments/checks per-user failed auth counters.
- `@include common-auth/common-account/common-session/common-password`: imports distro baseline PAM policy.
- `session ... pam_selinux.so close/open`: SELinux context teardown/setup around session lifecycle.
- Session usability modules: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, optional `pam_group`.

**Dependencies**
- PAM runtime and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, `pam_group`.
- External config/files referenced by modules: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, plus included `common-*` PAM files.

**Integration role**
- Acts as test input/config under `tests/log/faillog/.../config/etc/pam.d/login`.
- Ensures the login path used in the test exercises PAM-based failure logging semantics, not just `login.defs` legacy behavior.

**Risks / caveats**
- `pam_tally.so` is legacy in some environments (often replaced by `pam_tally2`/`pam_faillock`), so fixture portability across PAM versions may be limited.
- Behavior heavily depends on included `common-*` files; test determinism can drift if those differ from expected baseline.
- Control flags for `pam_securetty.so` are subtle; changes can alter user-enumeration vs root-password exposure tradeoffs.

**Study notes**
- For this test family, focus on where/when failure counters are updated (`auth required pam_tally.so per_user`) and how control flow reaches it.
- Validate assumptions about module order: pre-auth gates (`securetty`, `nologin`) can prevent or alter tally side effects.
- When debugging failures, inspect both direct lines here and transitive behavior from `@include common-auth`.

