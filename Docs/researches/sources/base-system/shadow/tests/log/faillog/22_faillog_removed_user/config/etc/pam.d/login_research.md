# Research: sources/base-system/shadow/tests/log/faillog/22_faillog_removed_user/config/etc/pam.d/login

Source group: `group-006379-97aa4eb08eb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/22_faillog_removed_user/config/etc/pam.d/login`

**Purpose**
- PAM stack fixture for the `login` service, used in Shadow test data for a `faillog` scenario (`22_faillog_removed_user`).
- Models a realistic distro-style `/etc/pam.d/login` with faillog-related accounting enabled.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: adds 3s auth failure delay.
- `auth [...] pam_securetty.so`: root TTY restriction with explicit control-map behavior.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog/tally hook; per-user failure counting.
- `session ... pam_selinux.so close/open`: SELinux context handling at session boundaries.
- `@include common-auth/common-account/common-session/common-password`: defers core auth/account/session/password policy to shared PAM snippets.
- Optional/session modules: `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, `pam_group`, `pam_env`.

**Dependencies**
- PAM runtime and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, etc.
- External config/files referenced by modules: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*.conf`, and `common-*` include files.

**Integration role**
- Acts as test input/config baseline to exercise Shadow behavior around login failure tracking and user lifecycle interactions (notably removed-user/faillog edge cases).
- Ensures the test environment includes PAM-side accounting behavior rather than only Shadow defaults.

**Risks / edge cases**
- `pam_tally.so` is legacy on many systems (often replaced by `pam_tally2`/`pam_faillock`), so portability of this fixture to newer PAM stacks may be limited.
- Behavior is sensitive to module order and control flags; small reorderings can change auth flow materially.
- Included `common-*` files can hide significant behavior; test determinism depends on what those files contain in fixture/runtime.
- SELinux module lines are tolerant (`module_unknown=ignore`) but still alter session semantics when present.

**Study notes**
- For this test area, focus on how `pam_tally.so per_user` records and clears counters across account deletion/recreation paths.
- Compare this fixture with other test PAM configs in the same suite to see which module differences are intentional for scenario isolation.
- Validate whether test assertions depend on side effects from `pam_lastlog`/`pam_mail` or only on tally/faillog state.

