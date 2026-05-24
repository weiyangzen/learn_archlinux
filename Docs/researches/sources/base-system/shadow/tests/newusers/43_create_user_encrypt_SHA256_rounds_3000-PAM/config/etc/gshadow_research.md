# Research: sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/config/etc/gshadow

Source group: `group-006764-297aa0e61cb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Baseline `/etc/group` fixture for the `shadow` `newusers` PAM test case (`43_create_user_encrypt_SHA256_rounds_3000-PAM`).
- Defines pre-existing system groups before user creation is exercised.

**Important symbols/configuration**
- Standard group record format: `name:password_placeholder:GID:members`.
- Most entries use `x` as shadow-group marker; member lists are empty.
- Includes distro-specific service groups (`crontab`, `Debian-exim`) and common low-ID system groups (`root`, `daemon`, `sudo`, etc.).

**Dependencies**
- Must stay consistent with `/etc/gshadow` and with primary GIDs referenced in `/etc/passwd`.
- Consumed indirectly by `newusers`/NSS/PAM account and group resolution during test execution.

**Integration role**
- Provides deterministic group namespace so test-created users can be assigned groups reproducibly.

**Risks**
- Any GID drift vs `passwd` or `gshadow` can cause nondeterministic failures.
- Fixture assumes Debian-like baseline groups; portability across distros may be limited.

**Study notes**
- Verify that expected test output does not depend on host group defaults outside this fixture.

---

### `config/etc/gshadow`
**Purpose**
- Shadowed group credential fixture paired with `config/etc/group`.

**Important symbols/configuration**
- Format: `group:passwd:admins:members`.
- Most groups are locked with `*`; `crontab` and `Debian-exim` use `x`.
- Admin/member lists are empty throughout.

**Dependencies**
- Name/GID set must align with `/etc/group`.
- Read by shadow/PAM tooling when group password/admin semantics are relevant.

**Integration role**
- Completes the group database pair so tests run against a realistic `/etc` layout.

**Risks**
- Inconsistency with `/etc/group` entries can break group operations in subtle ways.
- `x` vs `*` handling may vary by tooling if tests unexpectedly touch group-password paths.

**Study notes**
- Confirm whether this specific test ever evaluates group-password behavior; if not, this is mostly structural scaffolding.

---

### `config/etc/passwd`
**Purpose**
- Baseline `/etc/passwd` for the test environment before `newusers` adds accounts.

**Important symbols/configuration**
- Standard fields: `user:x:UID:GID:gecos:home:shell`.
- Contains root + service/system accounts only; no target test user yet.
- Notable shells: many service accounts `/bin/sh`, `Debian-exim` uses `/bin/false`, root uses `/bin/bash`.

**Dependencies**
- Primary GIDs must exist in `/etc/group`.
- Password placeholders (`x`) require corresponding `/etc/shadow` entries.

**Integration role**
- Provides starting account namespace; `newusers` should append/modify from this state.

**Risks**
- UID/GID collisions with test-created users could invalidate assertions.
- Debian-centric account set may encode assumptions not true in other base images.

**Study notes**
- Check the test input for chosen UID/GID/home/shell to ensure no conflict with fixture IDs.

---

### `config/etc/shadow`
**Purpose**
- Baseline `/etc/shadow` containing password-aging and lock state before user creation.

**Important symbols/configuration**
- Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
- Most system accounts are locked with `*`; `Debian-exim` uses `!`.
- `root` has an empty password field (`root::...`), likely intentional for isolated fixture use.
- Aging values are static (`min=0`, `max=99999`, `warn=7`) for deterministic behavior.

**Dependencies**
- Must match usernames from `/etc/passwd`.
- Hash generation behavior for new users is influenced by PAM/shadow config outside this file (implied by test name: SHA256 + rounds=3000).

**Integration role**
- Baseline state against which the test can validate that `newusers` writes new encrypted entries correctly via PAM.

**Risks**
- Empty root password is unsafe outside test isolation.
- If expected hash format is strict (`$5$rounds=3000$...`), any PAM/config mismatch will fail the scenario.

**Study notes**
- Next files to inspect: PAM stack config, `login.defs`/`pam_unix` options, and expected post-run `shadow` output for the created user hash format.

