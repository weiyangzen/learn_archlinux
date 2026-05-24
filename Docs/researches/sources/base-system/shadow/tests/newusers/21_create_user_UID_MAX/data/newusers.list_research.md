# Research: sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/data/newusers.list

Source group: `group-006681-28f69ffddb64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/data/group`
- **Purpose:** Group database fixture for the `newusers` test case focused on `UID_MAX` behavior.
- **Important symbols/config:** Standard system groups plus `foo1:x:60000:` and `foo2:x:1000:`; these IDs mirror user IDs in other fixtures, implying user-private groups.
- **Dependencies:** Must stay consistent with `passwd` (primary GID field) and `gshadow` (same group names/order).
- **Integration role:** Provides group state used by the test harness when validating account/group creation and ID allocation outcomes.
- **Risks:** Any mismatch of group names/GIDs across files can produce false failures unrelated to `UID_MAX`; high numeric ID `60000` is boundary-relevant and easy to regress.
- **Study notes:** Check whether this file is treated as input state or expected post-state in the specific test driver.

### FILE: `sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/data/gshadow`
- **Purpose:** Shadow-group companion fixture to `group`.
- **Important symbols/config:** Mostly locked entries (`*`), with `crontab:x::` and `Debian-exim:x::`; includes `foo1` and `foo2`.
- **Dependencies:** Must align 1:1 with `group` group names; parsed by shadow utilities alongside `group`.
- **Integration role:** Ensures group security metadata exists so `newusers` processing is validated against realistic `/etc/gshadow` presence.
- **Risks:** Divergence from `group` can cause parser/update failures that mask UID/GID logic under test.
- **Study notes:** The password marker variety (`*` vs `x`) appears intentional fixture realism, not necessarily test focus.

### FILE: `sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/data/newusers.list`
- **Purpose:** Direct input list for `newusers`.
- **Important symbols/config:**  
  - `foo1:foo1Pass:60000::...` sets explicit UID `60000`, empty GID field.  
  - `foo2:foo2Pass:::...` leaves UID/GID unspecified for allocator behavior.
- **Dependencies:** Consumed by `newusers`; expected outcomes reflected in `passwd`, `shadow`, `group`, `gshadow`.
- **Integration role:** Core stimulus for the test scenario: explicit high UID vs auto-assigned IDs.
- **Risks:** Field-position errors in colon-delimited format can silently change semantics; empty fields are significant.
- **Study notes:** This file is the clearest indicator of what behavior is being exercised in `21_create_user_UID_MAX`.

### FILE: `sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/data/passwd`
- **Purpose:** `/etc/passwd`-style fixture containing system accounts plus test-created users.
- **Important symbols/config:**  
  - `foo1:x:60000:60000:...`  
  - `foo2:x:1000:1000:...`  
  Both use `/bin/sh` and empty home field.
- **Dependencies:** Must match `group` primary GIDs and `shadow` usernames; used by account-management code paths.
- **Integration role:** Represents expected/resolved identity mapping after processing `newusers.list` (or baseline state, depending harness convention).
- **Risks:** If allocation policy changes (e.g., first regular UID), `foo2` value `1000` is likely a sensitive assertion point.
- **Study notes:** Presence of both users here indicates the test verifies concrete numeric assignment, not just creation success.

### FILE: `sources/base-system/shadow/tests/newusers/21_create_user_UID_MAX/data/shadow`
- **Purpose:** `/etc/shadow`-style fixture with password-aging fields for all accounts.
- **Important symbols/config:**  
  - `foo1:@PASS_DES foo1Pass@:@TODAY@:0:99999:7:::`  
  - `foo2:@PASS_DES foo2Pass@:@TODAY@:0:99999:7:::`  
  Macros `@PASS_DES ...@` and `@TODAY@` indicate harness-time substitution for hash generation/date.
- **Dependencies:** Usernames must align with `passwd`; macro expansion depends on test framework utilities/config.
- **Integration role:** Validates that `newusers` sets password hashes and aging metadata for newly created users.
- **Risks:** Hash algorithm expectations (`PASS_DES`) and date substitution make this fixture environment-sensitive; wrong expansion can fail tests even with correct UID logic.
- **Study notes:** Confirm where macros are expanded in the test pipeline before interpreting raw fixture text as literal expected output.

