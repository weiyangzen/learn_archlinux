# Research: sources/base-system/shadow/tests/chsh/13_chsh_warning_non_executable/data/chsh.err

Source group: `group-004820-b63bfa464ff8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/13_chsh_warning_non_executable/data/chsh.err`

- **Purpose**: Golden stderr fixture for a `chsh` test case validating warning behavior when a selected shell path exists in account data but is not executable.
- **Important symbols/configuration**:
  - Exact expected message: `chsh: Warning: /tmp/bash is not executable`
  - Message text and punctuation are part of the assertion surface (string-level regression target).
- **Dependencies**:
  - Depends on test harness comparing `chsh` stderr output against this file.
  - Coupled to the shell path staged in companion `passwd` fixture (`/tmp/bash`).
- **Integration role**:
  - Serves as the expected diagnostic for `13_chsh_warning_non_executable`; confirms warning path is taken rather than hard failure/silent accept.
- **Risks**:
  - Fragile to wording/localization/prefix changes in `chsh`.
  - Environment differences (if `/tmp/bash` becomes executable in setup) could invalidate the behavioral premise.
- **Study notes**:
  - This fixture implies test intent is warning emission, not command rejection.
  - Keep message contract in mind when changing diagnostics in `chsh`.

### FILE: `sources/base-system/shadow/tests/chsh/13_chsh_warning_non_executable/data/passwd`

- **Purpose**: Synthetic passwd database used by the test; provides user entries and shell fields to drive `chsh` behavior.
- **Important symbols/configuration**:
  - Key trigger entry: `bin:...:/tmp/bash` (non-standard shell path expected to be non-executable).
  - Target users likely include:
    - `myuser` and `myuser2` with regular `/bin/sh` shells (control/actor accounts).
  - Standard `/etc/passwd` 7-field format is preserved, enabling parser realism.
- **Dependencies**:
  - Parsed by test harness or `chsh` under redirected passwd context.
  - Semantically tied to filesystem fixture state for `/tmp/bash` permissions.
- **Integration role**:
  - Supplies account universe for the warning test; isolates shell-validation logic without mutating host passwd.
- **Risks**:
  - UID/GID and account-name assumptions can leak into unrelated checks if reused.
  - If test setup accidentally creates executable `/tmp/bash`, expected warning may disappear.
  - Hardcoded distro-style system accounts are static fixtures; parser changes requiring stricter validation could break tests.
- **Study notes**:
  - The only non-executable-shell signal in this file is the `bin` shell path.
  - Presence of many baseline system users suggests fixture reuse pattern across shadow tests, with one targeted mutation for this case.

