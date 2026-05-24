# Research: sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/config/etc/gshadow

Source group: `group-007826-55e708759a52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/config/etc/group`

**Purpose**
- Baseline `/etc/group` fixture for the `useradd` invalid-username usage test.
- Provides a realistic pre-existing group namespace so the test runs against non-empty system state.

**Important symbols/configuration**
- Standard group record format: `name:x:GID:members`.
- Includes common system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus service groups (`www-data`, `Debian-exim`).
- GID coverage includes low system IDs and high sentinel (`nogroup:65534`).

**Dependencies**
- Must align with `gshadow` group names.
- Referenced indirectly by `useradd`/NSS logic when validating account creation side effects.

**Integration role**
- Acts as control input: since scenario is “invalid username,” expected behavior is typically no mutation to group database.

**Risks**
- If entries diverge from `gshadow`, failures may reflect fixture inconsistency instead of username validation logic.
- Distro-specific assumptions (Debian-style groups) may reduce portability if test harness expects different defaults.

**Study notes**
- Check whether test asserts file immutability after invalid input.
- Verify no implicit primary-group allocation path is triggered when username parsing fails.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/config/etc/gshadow`

**Purpose**
- Shadowed group credential/admin fixture paired with `/etc/group`.

**Important symbols/configuration**
- Format: `group:passwd:admins:members`.
- Most groups locked with `*`; `crontab` and `Debian-exim` use `x` placeholder.
- Group list mirrors `/etc/group` names.

**Dependencies**
- Logical one-to-one name correspondence with `/etc/group`.
- Used by shadow tooling when group updates are attempted.

**Integration role**
- Supports verification that invalid `useradd` usage does not cause partial writes to privileged group metadata files.

**Risks**
- Any mismatch with `/etc/group` can create false negatives/positives in test outcomes.
- Password field style (`*` vs `x`) may matter if parser behavior is strict in some builds.

**Study notes**
- Confirm test harness checks both group and gshadow unchanged, not just return code/stdout.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/config/etc/passwd`

**Purpose**
- Baseline account database fixture used before invoking `useradd` with invalid username.

**Important symbols/configuration**
- Format: `user:x:UID:GID:gecos:home:shell`.
- Contains only system/service users (no regular interactive users except root).
- Notable sentinel account: `nobody` with UID/GID `65534`.

**Dependencies**
- UID/GID references depend on matching group IDs in `/etc/group`.
- Paired with `/etc/shadow` for authentication metadata consistency.

**Integration role**
- Primary target for mutation in normal `useradd`; here it should remain unchanged due to invalid input.

**Risks**
- UID/GID inconsistencies vs group fixture can obscure actual failure cause.
- Presence of distro-specific service accounts (e.g., `Debian-exim`) ties fixture to Debian-like defaults.

**Study notes**
- For this test family, key assertion is “no appended passwd entry” on invalid username.
- Compare pre/post snapshots rather than only line counts to catch subtle corruption.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/33_useradd_usage_invalid_username/config/etc/shadow`

**Purpose**
- Baseline shadow password/aging database corresponding to `passwd` fixture.

**Important symbols/configuration**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- System accounts mostly locked with `*`; `Debian-exim` uses `!`; `root` has an actual hash.
- Aging fields are populated (`0:99999:7`) consistently.

**Dependencies**
- Username set must match `/etc/passwd`.
- Consumed by shadow library routines during account creation/update flows.

**Integration role**
- Ensures invalid-username path does not create orphan shadow entries or alter existing credentials.

**Risks**
- Real-looking root hash in fixture could be sensitive if reused outside isolated test context.
- Parser/behavior differences around lock markers (`*` vs `!`) can affect cross-platform reproducibility.

**Study notes**
- Validate that failed `useradd` leaves shadow file byte-identical when possible.
- If test only checks exit status, add integrity assertions on passwd/shadow/group/gshadow as stronger guardrails.

