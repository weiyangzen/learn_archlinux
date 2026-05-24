# Research: sources/base-system/shadow/tests/newusers/15_update_new-home/config/etc/gshadow

Source group: `group-006655-30ab471da50e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/15_update_new-home/config/etc/group`
- **Purpose**: Fixture `group` database for a `shadow`/`newusers` test case (`15_update_new-home`), providing baseline group state before/after test actions.
- **Important symbols/config**
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, etc.) with expected low GIDs.
  - `nogroup` uses `65534` (typical nobody-style group).
  - Test-specific tail entry: `foo:x:65535:foo` (group `foo`, GID `65535`, member `foo`).
- **Dependencies**
  - Must align with `passwd` primary GIDs and user names.
  - Expected to pair with `gshadow` entries for group security metadata.
- **Integration role**
  - Acts as authoritative group map consumed by `newusers` and related account-management tools in this test harness.
- **Risks**
  - `foo` uses boundary-like ID (`65535`), useful for edge testing but risky in real systems.
  - If `gshadow` lacks matching `foo`, tools may need to create/repair it; behavior under test may depend on this mismatch.
- **Study notes**
  - Check whether test asserts creation/update of missing `gshadow` entry for `foo`.

### `sources/base-system/shadow/tests/newusers/15_update_new-home/config/etc/gshadow`
- **Purpose**: Fixture `gshadow` database (secure group metadata) accompanying `group`.
- **Important symbols/config**
  - Most entries are locked (`*`) with empty admin/member lists (`::`).
  - `crontab` and `Debian-exim` use `x` instead of `*` in password field.
  - No `foo` entry present, despite `foo` existing in `group`.
- **Dependencies**
  - Should normally mirror group names in `group`.
  - Parsed jointly with `group` by shadow utilities.
- **Integration role**
  - Provides precondition for consistency checks and possible `newusers` reconciliation logic.
- **Risks**
  - Missing `foo` row is an intentional inconsistency candidate; may trigger update paths.
  - Mixed lock markers (`*` vs `x`) can exercise parser/normalization behavior.
- **Study notes**
  - Verify whether test expects `newusers` to append or adjust `foo` in `gshadow`.

### `sources/base-system/shadow/tests/newusers/15_update_new-home/config/etc/passwd`
- **Purpose**: Fixture `passwd` database defining users, UIDs/GIDs, gecos, homes, and shells.
- **Important symbols/config**
  - Standard system users plus `Debian-exim`.
  - Test user: `foo:x:65535:65535:User Foo - Gecos Field::/bin/sh`.
    - Empty home field (`::`) is notable for a test named `update_new-home`.
    - UID/GID both `65535` (edge-value behavior).
- **Dependencies**
  - Must correspond with `shadow` password aging/auth entries.
  - Primary GID references should exist in `group` (here `65535` maps to `foo` group).
- **Integration role**
  - Primary user account source that `newusers` likely updates (especially home directory field).
- **Risks**
  - Empty home for `foo` may expose path/defaulting corner cases.
  - High UID/GID edge values can reveal overflow/validation issues.
- **Study notes**
  - Focus on expected post-test mutation of `foo` home path and whether unchanged fields remain stable.

### `sources/base-system/shadow/tests/newusers/15_update_new-home/config/etc/shadow`
- **Purpose**: Fixture `shadow` database with password hashes/locks and aging policy.
- **Important symbols/config**
  - System accounts mostly locked (`*`), `Debian-exim` explicitly disabled (`!`).
  - `root` has empty password field (`root::...`) in fixture context.
  - `foo` has a concrete hash `eKzSSVkXDoVUM` and aging tuple `13906:0:99999:7`.
- **Dependencies**
  - Must match usernames in `passwd`.
  - Used together with `passwd` during account updates.
- **Integration role**
  - Ensures `newusers` updates account attributes without unintentionally altering auth/aging data unless required.
- **Risks**
  - Empty `root` password is acceptable in test fixtures but insecure outside controlled tests.
  - Legacy-looking short hash format for `foo` may intentionally test compatibility paths.
- **Study notes**
  - Confirm whether `update_new-home` test expects only home-directory updates, with `shadow` content preserved.

