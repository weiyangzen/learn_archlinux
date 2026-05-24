# Research: sources/base-system/shadow/tests/usertools/usermod/43_usermod-u_reset_new_faillog_entry/config/etc/gshadow

Source group: `group-008184-758625cfe53f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Seed group database for the `usermod` test case `43_usermod-u_reset_new_faillog_entry`; establishes baseline GID mappings before UID-change behavior is exercised.
- **Important symbols/configuration:** Includes standard system groups plus test-facing high IDs: `foo:x:1000:` and `bar:x:10000:`. `users` exists at GID `100`, `nogroup` at `65534`.
- **Dependencies:** Must align with `passwd` primary GIDs and mostly align with `gshadow` group names.
- **Integration role:** Provides the `/etc/group` side of account resolution used by shadow-utils during `usermod` execution in the fixture environment.
- **Risks:** Divergence from `gshadow` (`foo` appears here but not in `gshadow`) may be intentional for edge coverage but can also mask failures unrelated to faillog logic.
- **Study notes:** High numeric IDs and explicit `foo`/`bar` groups suggest this test targets non-system user transitions rather than base system account mutation.

### `config/etc/gshadow`
- **Purpose:** Companion secure group database for the same test fixture.
- **Important symbols/configuration:** Most entries use `*` (locked/unused group passwords). `crontab` and `Debian-exim` use `x`. Contains `bar:*::` but no `foo` entry.
- **Dependencies:** Should correspond to `/etc/group` names for complete group metadata behavior.
- **Integration role:** Lets `usermod` run against realistic group+gshadow state, including minor inconsistencies that may test tool robustness.
- **Risks:** Missing `foo` record can trigger warnings or fallback paths depending on parser strictness; could influence test determinism across implementations.
- **Study notes:** Presence/absence asymmetry vs `group` is likely deliberate fixture design and worth checking against test assertions.

### `config/etc/passwd`
- **Purpose:** Baseline user account table used before running `usermod -u` behavior under test.
- **Important symbols/configuration:** Target-like users: `foo:x:1000:1000:/home/foo:/bin/sh`, `bar:x:10000:10000:/home/bar:/bin/sh`; system accounts included for realism. `Debian-exim` shell `/bin/false`.
- **Dependencies:** GIDs must map to `/etc/group`; password state delegated to `/etc/shadow`.
- **Integration role:** Primary identity source for UID changes; `usermod` reads/writes this file and coordinates with shadow/faillog artifacts.
- **Risks:** UID/GID coupling for `foo`/`bar` can expose side effects if `usermod` updates UID without expected related updates in group-owned resources (outside this fixture scope).
- **Study notes:** The large UID (`10000`) case for `bar` may help validate boundary-ish handling distinct from default first-user ranges.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth state fixture corresponding to `passwd` users.
- **Important symbols/configuration:** `foo` and `bar` are locked (`!`), most system accounts are `*`; root has a hash. Aging fields are present (`lastchg`, `min`, `max`, `warn`).
- **Dependencies:** Entry names must match `/etc/passwd`; auth lock states may affect login-related tools but not core UID rewrite logic.
- **Integration role:** Ensures `usermod` test runs in a complete account-db environment and does not conflate UID-change behavior with password availability.
- **Risks:** If tooling mistakenly treats locked accounts differently during UID migration, results may vary; this fixture can surface that class of bug.
- **Study notes:** Since the work item is about resetting a new faillog entry, shadow data mainly acts as environmental completeness rather than the direct assertion target.

