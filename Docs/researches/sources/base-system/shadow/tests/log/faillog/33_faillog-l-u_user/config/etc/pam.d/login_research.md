# Research: sources/base-system/shadow/tests/log/faillog/33_faillog-l-u_user/config/etc/pam.d/login

Source group: `group-006423-3938d7c0ac79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/33_faillog-l-u_user/config/etc/pam.d/login`

**Purpose**
- PAM stack template for the Shadow `login` service used in a `faillog` test scenario (`33_faillog-l-u_user`).
- Ensures login attempts go through modules that can generate/update failure accounting state (`pam_tally.so per_user`) so `faillog -l -u <user>` behavior can be validated.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: adds 3s failure delay.
- `auth [...] pam_securetty.so`: restricts root login to secure TTYs with explicit control flags.
- `auth requisite pam_nologin.so`: blocks non-root login when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key hook for per-user failed-login tracking.
- `@include common-auth|common-account|common-session|common-password`: imports distro/default PAM policy.
- `session ... pam_selinux.so close/open`: SELinux context handling at session start/end.
- `session required pam_env.so ...`: environment loading from `/etc/environment` and `/etc/default/locale`.
- Optional session UX/accounting modules: `pam_lastlog`, `pam_motd`, `pam_mail`, plus `pam_limits`.

**Dependencies**
- PAM runtime and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- Included files: `common-*` PAM configs must exist and be compatible.
- External files influencing behavior: `/etc/securetty`, `/etc/nologin`, `/etc/security/*`, `/etc/environment`, `/etc/default/locale`.

**Integration role in tests**
- Acts as test fixture config under `tests/log/faillog/.../config/etc/pam.d/login`.
- Provides realistic login path while explicitly enabling failure logging via `pam_tally.so per_user`, which is likely what the faillog test asserts.

**Risks / fragility**
- `pam_tally.so` is legacy on some modern systems (often replaced by `pam_tally2`/`pam_faillock`); portability risk across PAM versions.
- Behavior may vary with `common-*` include contents, reducing test determinism if those files differ.
- SELinux modules are guarded with `module_unknown=ignore`, but SELinux-enabled vs disabled environments may still change side effects.
- Module ordering is security-sensitive; moving `pam_tally`/`pam_securetty` could change failure-recording semantics.

**Study notes**
- For this test, focus first on auth-phase ordering: `pam_securetty` -> `pam_nologin` -> `pam_tally` -> `common-auth`.
- Verify how `per_user` affects faillog output for existing vs unknown users.
- Cross-check whether the test harness supplies fixed `common-*` configs; if not, that is the biggest source of environment-dependent outcomes.

