# Research: sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/config/etc/gshadow

Source group: `group-007443-b404db235686`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/config/etc/group`
- **Purpose**: Fixture for `/etc/group` in a `shadow` usertools test case (`34_usermod-u-o_existing_UID`), providing baseline group database state before `usermod` runs.
- **Important symbols/config**:
  - Format: `group:passwd:GID:members`.
  - Test users/groups present: `foo` (UID/GID-aligned account context), `foo2`, plus many standard system groups.
  - Membership anchors for `foo`: `adm`, `lp`, `fax`, `floppy`, `users`.
  - `foo` and `foo2` private groups exist (`foo:x:1000:`, `foo2:x:1001:`).
- **Dependencies**:
  - Parsed with `/etc/passwd` for account/group linkage.
  - Cross-checked with `/etc/gshadow` for member/admin consistency.
  - Consumed by `usermod`/libshadow group update paths.
- **Integration role**:
  - Establishes whether UID changes with `-u -o` should or should not touch group membership text (normally name-based memberships remain stable even when numeric UID changes).
- **Risks**:
  - Potential drift with `gshadow` member lists can make failures ambiguous (tool behavior vs fixture inconsistency).
  - Presence of many system groups increases noise when diffing expected vs actual.
- **Study notes**:
  - Key observation target is whether entries containing `foo` remain intact after UID mutation to an existing UID.
  - Non-unique UID semantics (`-o`) are exercised at passwd/shadow level, not primarily group membership level.

### `sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/config/etc/gshadow`
- **Purpose**: Secure-group fixture paired with `group`, representing `/etc/gshadow` state for the same test.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most entries locked (`*`), some use `x` (`crontab`, `Debian-exim`), and explicit memberships include `foo` in a subset (`tty`, `fax`, `cdrom`, `floppy`).
  - `foo`/`foo2` groups exist with empty admin/member fields.
- **Dependencies**:
  - Must align with `/etc/group` names and semantics.
  - Used by shadow suite code paths that update/check group security records.
- **Integration role**:
  - Verifies `usermod` operations do not corrupt secure group metadata while processing UID changes.
- **Risks**:
  - Apparent intentional inconsistencies vs `group` (for example `tty`/`users` membership mismatch) can affect interpretation of strict consistency checks.
  - If test harness runs validation tools, mismatch behavior may depend on whether warnings are tolerated.
- **Study notes**:
  - Track whether `usermod` touches `gshadow` at all for UID-only operations; expected impact is usually minimal unless name/group edits are also triggered.

### `sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/config/etc/passwd`
- **Purpose**: Primary account fixture defining user identities and numeric UID/GID mappings for the test.
- **Important symbols/config**:
  - Format: `name:passwd:UID:GID:GECOS:home:shell`.
  - Critical test actors: `foo:x:1000:1000:...` and `foo2:x:1001:1001:...`.
  - System accounts provide realistic background population; `nobody`/service users included.
  - `foo`/`foo2` shells set to `/bin/false` (non-login fixture accounts).
- **Dependencies**:
  - Tightly coupled with `/etc/shadow` for password/aging metadata.
  - GID references depend on `/etc/group`.
  - Directly consumed by `usermod -u -o` logic.
- **Integration role**:
  - Core state for testing duplicate-UID allowance (`-o`): operation likely attempts to assign `foo` or `foo2` to an already-used UID without rejection.
- **Risks**:
  - Duplicate UID post-change can create ownership ambiguity in tools that resolve by first match.
  - If expected output assertions assume unique UID ordering, behavior may vary by lookup implementation.
- **Study notes**:
  - This file is the main oracle for success/failure of the `-o` behavior; compare pre/post UID fields and ensure only intended records change.

### `sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/config/etc/shadow`
- **Purpose**: Password/aging fixture for accounts in `passwd`, enabling full-account mutation tests with realistic shadow data.
- **Important symbols/config**:
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most system users are locked (`*`), some explicitly disabled (`!`), root has a hash.
  - `foo` and `foo2` are present and locked (`!`), matching non-login test-account posture.
- **Dependencies**:
  - Must remain name-synchronized with `/etc/passwd`.
  - Updated through shadow-aware account modification paths.
- **Integration role**:
  - Ensures UID changes via `usermod` do not break shadow entry alignment (same username key, stable aging fields unless explicitly changed).
- **Risks**:
  - Any rename/record mismatch between passwd and shadow would be catastrophic for account integrity in test outcomes.
  - Fixtures with mixed lock markers (`*`, `!`, hash) can mask accidental edits unless assertions are precise.
- **Study notes**:
  - For a UID-only test, expected shadow changes are usually none; useful as a regression guard for unintended write paths.

