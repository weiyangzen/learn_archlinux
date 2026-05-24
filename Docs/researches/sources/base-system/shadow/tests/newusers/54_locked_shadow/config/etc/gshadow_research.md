# Research: sources/base-system/shadow/tests/newusers/54_locked_shadow/config/etc/gshadow

Source group: `group-006805-c28b6661ff8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/54_locked_shadow/config/etc/group`
**Purpose**
- Fixture `group` database for `shadow/tests/newusers/54_locked_shadow`.
- Defines baseline UNIX groups and one custom group `myuser` (`GID 424242`) used by test users.

**Important symbols/config**
- Format: `name:passwd:GID:members`.
- Most entries use `x` in passwd field, meaning group password is delegated to `gshadow`.
- `myuser:x:424242:` is the key custom group for the scenario.

**Dependencies**
- Must stay consistent with `gshadow` group names and GIDs referenced from `passwd`.
- Consumed by tools/libs that parse NSS-style local files (`newusers`, `grp`/`gshadow` handling).

**Integration role**
- Provides group namespace and GID mapping for account creation/update behavior under test.

**Risks**
- Any mismatch with `gshadow` or `passwd` can cause test failures unrelated to target behavior.
- Sparse member lists mean membership is inferred mostly via primary GID in `passwd`.

**Study notes**
- Focus on `myuser` and legacy/system group set; both are likely intentional for realistic parser coverage.

---

### FILE: `sources/base-system/shadow/tests/newusers/54_locked_shadow/config/etc/gshadow`
**Purpose**
- Fixture secure group database corresponding to `group`.
- Encodes lock/password state for groups during `newusers` test execution.

**Important symbols/config**
- Format: `name:passwd:admins:members`.
- Most groups have `*` (effectively locked/unusable password).
- `crontab`, `Debian-exim`, `myuser` use `x` instead of `*`, creating a mixed-state fixture.

**Dependencies**
- Must align 1:1 with group names in `etc/group`.
- Interacts with `newusers`/shadow-utils logic for group password semantics.

**Integration role**
- Supplies the “locked vs delegated password field” conditions likely targeted by `54_locked_shadow`.

**Risks**
- Mixed `*`/`x` values can be misread if code assumes a single canonical form.
- If parser behavior differs across platforms, test portability may vary.

**Study notes**
- Compare how test harness expects `*` and `x` to be preserved or normalized after operations.

---

### FILE: `sources/base-system/shadow/tests/newusers/54_locked_shadow/config/etc/passwd`
**Purpose**
- Fixture account database with system users plus custom test users `myuser1..myuser7`.

**Important symbols/config**
- Format: `name:passwd:UID:GID:GECOS:home:shell`.
- All custom users use primary `GID 424242` (group `myuser`).
- UIDs `424242..424248` create a controlled, high-range custom block.
- Shells vary (`/bin/bash` for custom users, `/bin/false` for `Debian-exim`) to reflect realistic account types.

**Dependencies**
- GID `424242` depends on `group` entry `myuser`.
- Username set must match `shadow` entries for complete account definitions.

**Integration role**
- Drives which `shadow` records are interpreted and updated; provides non-password identity metadata.

**Risks**
- Missing same-name group entries for each custom user is intentional but can break code that assumes user-private groups.
- Realistic system account mix may hide failures if test assertions are too broad.

**Study notes**
- Track custom users as the primary subjects; system users mostly provide background noise for parser robustness.

---

### FILE: `sources/base-system/shadow/tests/newusers/54_locked_shadow/config/etc/shadow`
**Purpose**
- Fixture secure password/aging database; central file for “locked shadow” behavior checks.

**Important symbols/config**
- Format: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- Password field variants:
  - Hash (`$1$...`) for root and `myuser1..7`.
  - `*` for many system accounts (non-login).
  - `!` for `Debian-exim` (explicitly locked).
- Custom users include varied aging/expiry tails:
  - `myuser2` uses non-default min/max/warn.
  - `myuser3..7` vary `expire`/`inactive` fields (`0`, `1`, empty), likely edge-case probes.

**Dependencies**
- Must align with usernames in `passwd`.
- Interpreted by shadow-utils (`newusers`, login/password aging logic).

**Integration role**
- Encodes lock-state and aging matrix that the test likely validates before/after `newusers` operations.

**Risks**
- Uses MD5-style hashes (`$1$`), weak cryptographically (fine for fixture, risky if reused elsewhere).
- Subtle field-position differences (`inactive` vs `expire`) are easy to mis-handle in parser or assertions.

**Study notes**
- This file is the highest-value artifact for this case; pay special attention to `!`, `*`, and trailing aging-field permutations across `myuser1..7`.

