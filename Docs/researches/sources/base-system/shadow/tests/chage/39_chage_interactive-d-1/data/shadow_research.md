# Research: sources/base-system/shadow/tests/chage/39_chage_interactive-d-1/data/shadow

Source group: `group-004656-3afc8b09a4b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/39_chage_interactive-d-1/data/shadow`

- **Purpose**
  - Test fixture emulating an `/etc/shadow` file for `chage` interactive behavior in case `39_chage_interactive-d-1` (likely validating handling of `-d -1`, i.e., unset/clear last password change date).

- **Important symbols/configuration**
  - File uses standard shadow fields: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - Password markers vary by account type:
    - `*` for non-login/system accounts.
    - `!` (`Debian-exim`) for locked password.
    - `$1$...` hashes for real users (`root`, `myuser*`), indicating MD5-crypt test hashes.
  - Key edge-case rows for user accounts:
    - `myuser1` has empty `lastchg` (`::0:99999:7:3::`) to represent unset state.
    - `myuser2` uses non-default policy (`lastchg=12992,min=1,max=99996,warn=5`).
    - `myuser3` sets `expire=0`.
    - `myuser4` sets `expire=1`.
    - `myuser5/6/7` vary `inactive` (`0` or `1`) with/without expire.
  - Most system users share baseline aging values (`12977:0:99999:7`), while test users mostly use `12991`.

- **Dependencies**
  - Consumed by shadow-utils test harness and `chage` parser/writer logic expecting exact field count, separators, and numeric semantics.
  - Behavior depends on Linux shadow aging interpretation (days since epoch for date fields, empty fields meaning “unset”).

- **Integration role**
  - Serves as controlled pre-state for the test case; `chage` likely mutates specific user lines and expected outputs are compared against this baseline.

- **Risks / fragility**
  - Any parser behavior change around empty vs `0` date fields can break this test.
  - Epoch-day literals (`12991`, `12992`) are opaque and easy to misread during maintenance.
  - MD5 hash prefix (`$1$`) is obsolete for real systems; acceptable in tests but may confuse security reviews if not recognized as fixture data.

- **Study notes**
  - Focus on how `myuser1` differs (empty `lastchg`) versus `myuser3/4` (`expire` boundary values) and `myuser5/6/7` (`inactive` boundary values), since these are likely the core assertions around interactive date/unset handling.

