# Research: sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/data/passwd

Source group: `group-008182-6bb8d14b07b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/data/passwd`

**Purpose**
- Static `/etc/passwd` fixture used by the `usermod` test case `42_usermod-u_copy_faillog_entry`.
- Provides a controlled account database so the test can change a user UID (`usermod -u`) and verify related state migration behavior (specifically faillog entry copying).

**Important symbols / configuration**
- Canonical passwd format: `name:passwd:uid:gid:gecos:home:shell`.
- `foo:x:4242:1000::/home/foo:/bin/sh` is the key mutable target user for the test.
- `root` and many low-UID system accounts are present to mimic realistic baseline system state.
- `x` in password field implies shadow passwords are expected (normal for modern systems).

**Dependencies**
- Consumed by shadow test harness components that stage `data/passwd` as test-local account DB.
- Semantically coupled with likely companion fixtures (`shadow`, `group`, `faillog` binary data) in the same test scenario.
- Behavior depends on `usermod` parsing rules and NSS-style passwd semantics.

**Integration role**
- Acts as initial identity state before invoking `usermod -u`.
- Ensures UID namespace contains common reserved/system users while isolating `foo` as non-system account.
- Supports validation that faillog data tied to old UID is copied/mapped to new UID without corrupting other accounts.

**Risks / edge considerations**
- Fixture assumes deterministic UID/GID availability; collisions in other fixtures could invalidate expectations.
- If test logic hardcodes `foo` UID/GID, changing this file can silently break assertions.
- Presence/absence of companion account files can alter behavior (e.g., group resolution, shadow handling).

**Study notes**
- For this test family, treat `foo (uid 4242)` as the primary subject and system users as environmental noise.
- When debugging failures, compare pre/post passwd plus faillog records keyed by UID, not username alone.
- Verify whether test asserts copy vs move semantics for faillog entries after UID change.

