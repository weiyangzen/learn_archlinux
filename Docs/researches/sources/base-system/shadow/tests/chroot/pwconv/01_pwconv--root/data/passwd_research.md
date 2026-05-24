# Research: sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/data/passwd

Source group: `group-004738-c28984f9b04f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/data/passwd`

**Purpose**
Baseline `passwd` fixture for a `pwconv` chroot test case (run as root). It defines account metadata (`name:passwd-field:uid:gid:gecos:home:shell`) for system and test users.

**Important symbols / configuration**
- Password field is `x` for all entries, meaning password hashes are expected in `shadow`.
- Mix of standard system accounts (`root`, `daemon`, `www-data`, `nobody`, etc.) plus test-focused users:
  - `myuser` with high UID/GID `424242`
  - `testsuite` with high UID/GID `424243`
- Shell/home variety used for behavior coverage:
  - service-style shells (`/bin/false` for `Debian-exim`)
  - interactive shell (`/bin/bash` for `root`, `testsuite`)
  - slight home-path variation (`/home/` vs `/home`)

**Dependencies**
- POSIX/Linux account file format expectations.
- `pwconv` reading `/etc/passwd` semantics inside test chroot.
- Companion `shadow` fixture must stay username-aligned.

**Integration role**
Acts as the authoritative account list that `pwconv` should reconcile into `/etc/shadow` entries (or validate against existing shadow rows) during this test scenario.

**Risks**
- Username order or presence drift relative to `shadow` can cause false failures.
- Unusual path/shell combinations may be intentional edge coverage; changing them may reduce test value.
- High UIDs/GIDs may expose assumptions in scripts that expect “normal” user ranges.

**Study notes**
- Verify whether this file is test input, expected output, or both by checking the test driver around `01_pwconv--root`.
- Confirm how the harness treats account ordering (strict diff vs semantic check).

---

### `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/data/shadow`

**Purpose**
Shadow-file fixture paired with the above `passwd`, used to validate `pwconv` behavior with pre-existing shadow state.

**Important symbols / configuration**
- Date token `@TODAY@` appears in last-change field; likely substituted by test harness at runtime.
- Password field coverage includes multiple states:
  - hashed passwords (`root`, `myuser`) using `$1$...` (MD5-crypt format)
  - locked/service markers (`*`, `!`)
  - empty password field (`testsuite::...`) as a distinct edge case
- Standard aging tuple repeated: `0:99999:7` with empty optional fields.

**Dependencies**
- Linux `/etc/shadow` field semantics.
- Template substitution mechanism for `@TODAY@`.
- Must remain synchronized with `passwd` usernames for `pwconv` reconciliation logic.

**Integration role**
Provides expected/seed credential-aging state so the test can observe whether `pwconv` preserves, creates, or normalizes shadow entries correctly when run as root in chroot.

**Risks**
- If `@TODAY@` replacement fails, comparisons become invalid/noisy.
- Weak hash format (`$1$`) is acceptable for fixtures but unsuitable for real security contexts.
- Empty `testsuite` password entry is high-risk in production but useful as a test edge condition.

**Study notes**
- Check whether assertions verify exact hash preservation or only structural validity.
- Inspect neighboring test cases to see which password-state transitions (`*`, `!`, empty, hash) are intentionally covered.

