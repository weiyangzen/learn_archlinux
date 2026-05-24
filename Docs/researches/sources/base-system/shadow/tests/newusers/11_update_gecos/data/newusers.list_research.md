# Research: sources/base-system/shadow/tests/newusers/11_update_gecos/data/newusers.list

Source group: `group-006641-0b44e488dc47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/11_update_gecos/data/newusers.list`

- **Purpose**: Input fixture for `newusers` in the `11_update_gecos` test case; defines the desired user record update for `foo`.
- **Important symbols/configuration**: Single colon-delimited `newusers` entry:
  - `foo` (login)
  - `fooPass2` (plaintext input password for tool processing)
  - empty UID/GID/home fields (tool/default behavior exercised)
  - `User Foo - Gecos Field - updated` (target GECOS/comment update)
  - `/bin/sh` (shell)
- **Dependencies**: Parsed by `newusers`; expected outputs are validated against fixture `passwd`/`shadow`.
- **Integration role**: Drives the scenario “update existing user GECOS (and password)”, not a full account creation matrix.
- **Risks**: Heavy reliance on positional empty fields; parser behavior differences across builds/options could change semantics.
- **Study notes**: Useful minimal example of how test vectors encode “update only selected attributes” via empty columns.

## FILE: `sources/base-system/shadow/tests/newusers/11_update_gecos/data/passwd`

- **Purpose**: Expected `/etc/passwd`-style post-state for the test environment after running `newusers`.
- **Important symbols/configuration**:
  - Standard baseline system accounts are included to stabilize diff/verification.
  - Key assertion line: `foo:x:65535:65535:User Foo - Gecos Field - updated::/bin/sh`.
  - `x` in password field indicates shadowed password storage.
  - Empty home directory field for `foo` is intentionally preserved/expected in this test data.
- **Dependencies**: Compared by test harness against generated passwd output; coupled with matching `shadow` fixture.
- **Integration role**: Confirms that GECOS for `foo` is updated to the new string and account entry remains structurally valid.
- **Risks**: UID/GID `65535` and empty home may be edge-casey across platforms/policies; fixture assumes deterministic account database ordering/content.
- **Study notes**: The meaningful assertion is the `foo` line; other lines mostly provide realistic surrounding context.

## FILE: `sources/base-system/shadow/tests/newusers/11_update_gecos/data/shadow`

- **Purpose**: Expected `/etc/shadow`-style post-state corresponding to the same `newusers` run.
- **Important symbols/configuration**:
  - Most system accounts use locked/placeholder password markers (`*` or `!`).
  - Key assertion line for `foo`: `foo:@PASS_DES fooPass2@:@TODAY@:0:99999:7:::`.
  - `@PASS_DES ...@` and `@TODAY@` are template tokens, likely expanded by the test harness for hash algorithm output and current day index.
  - Aging fields (`0:99999:7`) assert expected default password-aging policy in this scenario.
- **Dependencies**: Requires harness-side token substitution and deterministic comparison logic with produced shadow file.
- **Integration role**: Verifies that password update path and date/aging metadata are correctly written when processing the `newusers.list` update.
- **Risks**: Time-sensitive token substitution and hash-format expectations can cause brittleness if crypto defaults or test harness macros change.
- **Study notes**: Focus on token semantics and aging columns when debugging failures; those are the non-static parts.

