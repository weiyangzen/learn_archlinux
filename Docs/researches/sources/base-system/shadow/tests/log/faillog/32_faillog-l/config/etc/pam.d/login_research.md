# Research: sources/base-system/shadow/tests/log/faillog/32_faillog-l/config/etc/pam.d/login

Source group: `group-006419-09909df45d31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/32_faillog-l/config/etc/pam.d/login`

**Purpose**
- PAM stack fixture for Shadow `login` service in a `faillog`-focused test scenario.
- Models a realistic distro-style `/etc/pam.d/login` with explicit faillog-related counting via `pam_tally.so per_user`.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: login failure delay (3s).
- `auth [...] pam_securetty.so`: root login restriction on insecure TTYs with strict control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key test hook for per-user failed-auth tally behavior.
- `@include common-auth|common-account|common-session|common-password`: delegates core auth/account/session/password logic to shared PAM includes.
- `session ... pam_selinux.so close/open`: SELinux context cleanup then re-open in correct user context.
- Session extras: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, optional `pam_group`.

**Dependencies**
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, plus `common-*` PAM include files.
- SELinux presence affects session control path but is guarded with `module_unknown=ignore`.

**Integration role**
- Acts as test input config under Shadow test tree, not necessarily production system PAM.
- Validates login-path interactions where failed authentication should be recorded consistently while preserving common distro behaviors through include chains.

**Risks / edge cases**
- `pam_tally.so` is legacy in some ecosystems (often replaced by `pam_tally2`/`pam_faillock`), so portability across modern distros may be limited.
- Control-flag behavior in `pam_securetty` can influence user-enumeration vs root-password exposure tradeoffs.
- Module ordering is security-sensitive: moving SELinux or tally directives may change semantics.
- Reliance on `@include common-*` means final behavior depends heavily on surrounding test fixture or host PAM include content.

**Study notes**
- Compare this fixture to other test variants in `shadow/tests/log/faillog/*` to isolate what `32_faillog-l` is specifically asserting.
- Trace `auth` phase flow with PAM control flags to confirm exactly when `pam_tally` increments.
- Verify whether test harness provides stubbed/controlled `common-*` includes; otherwise results can drift by environment.

