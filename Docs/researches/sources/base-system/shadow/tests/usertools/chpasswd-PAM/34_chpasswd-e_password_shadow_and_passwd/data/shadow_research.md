# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/34_chpasswd-e_password_shadow_and_passwd/data/shadow

Source group: `group-007681-6fc28b51621c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/34_chpasswd-e_password_shadow_and_passwd/data/passwd`

- **Purpose**: Test fixture for `/etc/passwd` in a `chpasswd -e` PAM test case focused on behavior when password data may exist in both `passwd` and `shadow`.
- **Important symbols/config**:
  - Standard 7-field passwd entries: `name:passwd:uid:gid:gecos:home:shell`.
  - Most accounts use `x` in field 2 (password expected in shadow).
  - `lp:test2:...` is the key anomaly: password-like value directly in passwd field 2.
- **Dependencies**:
  - Consumed with paired `data/shadow` fixture.
  - Interacts with test harness logic that emulates account DB files and runs `chpasswd`/PAM stack.
- **Integration role**:
  - Provides baseline account map and UID/GID/system-user context.
  - Enables assertions about whether `chpasswd -e` updates or preserves password locations/values across both files.
- **Risks / edge cases**:
  - Mixed password storage (`x` vs literal `test2`) can expose precedence/merge bugs.
  - Hardcoded legacy/system accounts can make tests sensitive to parser assumptions.
- **Study notes**:
  - Compare `lp` here with `lp` in shadow to see intended conflict scenario.
  - This file alone does not indicate expected post-run state; expectations likely live in sibling test scripts/assertions.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/34_chpasswd-e_password_shadow_and_passwd/data/shadow`

- **Purpose**: Companion `/etc/shadow` fixture for the same `chpasswd -e` test scenario.
- **Important symbols/config**:
  - Standard 9-field shadow entries: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `@TODAY@` token appears in `lp` and `nobody` last-change field; likely substituted at runtime.
  - Password markers vary intentionally:
    - Real hash: `root:$1$...` (MD5-crypt style).
    - Locked/system markers: `*`, `!`.
    - Literal values for test pressure: `lp:test2`, `nobody:test`.
- **Dependencies**:
  - Requires token replacement step for `@TODAY@`.
  - Must be interpreted together with `passwd` fixture and test harness expectations.
- **Integration role**:
  - Drives verification of `chpasswd -e` handling of pre-encrypted input and shadow/passwd consistency.
  - Encodes account states (locked, disabled, active) to validate non-target users remain unchanged.
- **Risks / edge cases**:
  - Literal `test`/`test2` in shadow can be misread as plaintext vs already-encrypted input depending on `-e` logic.
  - `@TODAY@` substitution failures can create date-related false negatives.
  - Legacy hash format (`$1$`) may interact with algorithm-policy checks in stricter environments.
- **Study notes**:
  - Focus on `lp` and `nobody` entries: they are the strongest signals of this case’s intent.
  - Cross-check with test driver for how `-e` input is formed and what file (`passwd` vs `shadow`) is expected to change.

