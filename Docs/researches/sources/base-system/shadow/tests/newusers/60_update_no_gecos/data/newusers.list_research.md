# Research: sources/base-system/shadow/tests/newusers/60_update_no_gecos/data/newusers.list

Source group: `group-006826-32ccb49cc518`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/60_update_no_gecos/data/newusers.list`
- **Purpose**: Test input to `newusers` for updating user `foo` while leaving most account fields unspecified, especially GECOS.
- **Important symbols/configuration**:
  - Entry: `foo:fooPass2:::::/bin/bash`
  - Colon-delimited `newusers` format: login, password, uid, gid, gecos, home, shell.
  - Empty `uid/gid/gecos/home` fields intentionally exercise “do not overwrite unspecified fields” behavior.
- **Dependencies**:
  - Consumed by the `newusers` test harness in Shadow’s test suite.
  - Interacts with fixture `passwd`/`shadow` state for user `foo`.
- **Integration role**:
  - Drives the scenario named `60_update_no_gecos`: update credentials/shell path context without providing a new GECOS value.
- **Risks**:
  - If parser treats empty fields as explicit empty values instead of “unchanged,” existing metadata (like GECOS) could be wiped.
- **Study notes**:
  - This file is the key trigger for the edge case: omission of GECOS on update.

### `sources/base-system/shadow/tests/newusers/60_update_no_gecos/data/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture before/after `newusers` operation in this scenario.
- **Important symbols/configuration**:
  - Existing user under test:  
    `foo:x:65535:65535:User Foo - Gecos Field::/bin/bash`
  - `foo` already has a populated GECOS (`User Foo - Gecos Field`) and empty home directory field.
- **Dependencies**:
  - Parsed by account-management code under test (`newusers`/libmisc-style passwd handling).
  - Must remain consistent with matching `shadow` fixture entry for `foo`.
- **Integration role**:
  - Establishes preexisting account metadata that should be preserved when `newusers.list` omits GECOS.
- **Risks**:
  - Regressions could clear or alter the GECOS field on update.
  - UID/GID `65535` is unusual and may expose assumptions in validation logic.
- **Study notes**:
  - The test’s central assertion likely compares post-update GECOS against this exact string.

### `sources/base-system/shadow/tests/newusers/60_update_no_gecos/data/shadow`
- **Purpose**: `/etc/shadow` fixture paired with `passwd`, including expected password-aging fields and test-time substitutions.
- **Important symbols/configuration**:
  - `foo` entry: `foo:@PASS_DES fooPass2@:@TODAY@:0:99999:7:::`
  - `@PASS_DES ...@` and `@TODAY@` appear to be harness macros for deterministic password-hash/date expansion.
- **Dependencies**:
  - Requires test framework substitution logic for hash/date tokens.
  - Consumed by `newusers` password update path and shadow-writing logic.
- **Integration role**:
  - Validates that password update for `foo` is applied correctly while account metadata behavior is checked via `passwd`.
- **Risks**:
  - If macro expansion fails, test may fail for infrastructure reasons rather than account logic.
  - Algorithm-specific hash token (`PASS_DES`) can make tests sensitive to crypt backend/config changes.
- **Study notes**:
  - Distinguish clearly between password-update assertions (here) and GECOS-preservation assertions (`passwd` fixture).

