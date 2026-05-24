# Research: sources/base-system/shadow/tests/passwd/06_passwd_-l_root_lock_account/data/passwd.out

Source group: `group-006852-8000e59639a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/06_passwd_-l_root_lock_account/data/passwd.out`

- **Purpose**: Expected stdout/stderr text fixture for the `passwd -l root` test case.
- **Important symbols/configuration**:
  - Exact message: `passwd: password expiry information changed.`
  - Wording implies an aging/expiry metadata update, not a direct “password locked” success string.
- **Dependencies**:
  - `passwd` CLI behavior and message text stability.
  - Test harness likely does exact/substring output matching.
- **Integration role**:
  - Acts as a golden output file for regression tests under Shadow’s `passwd` suite.
- **Risks**:
  - Message text is locale/version-sensitive; small upstream wording changes can break tests.
  - If tests require exact match, punctuation/casing changes cause false failures.
- **Study notes**:
  - Verify whether test environment forces `C` locale.
  - Compare with adjacent test cases to determine whether this message is expected on success, warning, or fallback path.

### FILE: `sources/base-system/shadow/tests/passwd/06_passwd_-l_root_lock_account/data/shadow`

- **Purpose**: Shadow database fixture used by the same test case.
- **Important symbols/configuration**:
  - `root` entry has a hash (`$1$...`) **without** leading `!`/`*` in this snapshot.
  - Many system accounts use `*` (non-login/disabled password).
  - `Debian-exim` uses `!` (locked).
  - `foo` uses `!$1$...` (hashed password explicitly locked).
  - Field format follows `/etc/shadow`: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- **Dependencies**:
  - Shadow-utils parsing semantics for lock markers (`!`, `*`) and password-aging fields.
  - Test harness that seeds this file as fixture input and/or expected post-state.
- **Integration role**:
  - Provides controlled account states to validate how `passwd -l root` behaves relative to already-locked and unlocked users.
- **Risks**:
  - Hardcoded day counts (`12977`, `12991`) are legacy-looking and may confuse readers if interpreted as current dates.
  - Test intent can be misread unless it is clear whether this file is pre-state, post-state, or both via copy/compare steps.
- **Study notes**:
  - Check the driving test script to confirm lifecycle of this file (input vs expected result).
  - Pay attention to root-lock policy edge cases: some environments/tools treat root locking specially.

