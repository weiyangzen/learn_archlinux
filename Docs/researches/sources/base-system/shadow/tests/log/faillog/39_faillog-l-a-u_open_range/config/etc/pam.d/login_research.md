# Research: sources/base-system/shadow/tests/log/faillog/39_faillog-l-a-u_open_range/config/etc/pam.d/login

Source group: `group-006447-406988336801`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/39_faillog-l-a-u_open_range/config/etc/pam.d/login`

**Purpose**
- PAM stack definition for the `login` service, embedded under Shadow test data for a `faillog` scenario.
- Encodes authentication, account, password, and session behaviors that affect login flow and failure accounting.

**Important symbols / configuration**
- `pam_faildelay.so delay=3000000`: adds 3s auth failure delay.
- `pam_securetty.so` with explicit control map: restricts root login to secure TTYs; behavior differs for unknown users and insecure lines.
- `pam_nologin.so` (`requisite`): blocks non-root logins when `/etc/nologin` exists.
- `pam_tally.so per_user` (`auth required`): key line “Added to support faillog”; enables per-user failure counting path used by this test fixture.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: imports distro-wide baseline PAM policies.
- Dual `pam_selinux.so` session hooks (`close` first, `open` last): SELinux context lifecycle handling.
- Session environment and UX modules: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, optional `pam_group`.

**Dependencies**
- PAM runtime and module set: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, `pam_group`.
- External files referenced by modules: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, plus included `common-*` PAM files.

**Integration role**
- Acts as the effective login policy input for the test case, especially around failed-login tracking (`pam_tally`) and `faillog`-related behavior under realistic auth/session ordering.
- Demonstrates interaction between legacy/login.defs-replaced controls and PAM-based policy.

**Risks / gotchas**
- `pam_tally.so` is legacy on some systems (often replaced by `pam_tally2`/`pam_faillock`), so portability across modern distros may be limited.
- Control-flag semantics are sensitive: changing `requisite/required` or the `pam_securetty` control map alters prompt/reject behavior and can affect enumeration exposure.
- Included `common-*` files can override practical behavior; this file alone is not the full policy.
- SELinux hook order is important; reordering can cause wrong-domain execution.

**Study notes**
- For this work item, trace auth decision order first: `pam_securetty` → `pam_nologin` → `pam_tally` → `common-auth`.
- When analyzing failures, distinguish module return code effects from include-file behavior.
- Treat comments as intentional test context: many lines map old `login.defs` semantics to PAM equivalents.

