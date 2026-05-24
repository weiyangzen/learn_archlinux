# Research: sources/base-system/shadow/tests/usertools/usermod/26_usermod-e-1/usermod.test

Source group: `group-008114-5a4970aa8ffa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/26_usermod-e-1/config.txt`

- **Purpose**: Declares the initial test fixture state for users involved in this case.
- **Important data**:
  - `user foo exists, UID 1000`
  - `user foo2 exists, UID 1001`
- **Dependencies**: Consumed by the surrounding test harness setup (not directly executable itself).
- **Integration role**: Defines preconditions so `usermod -e -1 foo` runs against a known account state.
- **Risks / caveats**:
  - Assumes those users can be created/managed consistently in the isolated test environment.
  - If fixture parsing/setup changes upstream, this plain-text contract can silently drift from actual setup behavior.
- **Study notes**:
  - This file documents **who must exist** before the test, not expected post-state.
  - Presence of `foo2` suggests multi-user environment sanity (ensuring only target account is modified).

---

### `sources/base-system/shadow/tests/usertools/usermod/26_usermod-e-1/usermod.test`

- **Purpose**: Validates that `usermod -e -1` correctly disables a user expiry date without unintended changes to other account DB files.
- **Important symbols / flow**:
  - `set -e`: abort on command failure.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test helpers.
  - `save_config` / `restore_config`: snapshot and rollback system account files.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: fail-safe cleanup/logging on exit.
  - `change_config`: applies test fixture state.
  - Core action: `usermod -e -1 foo`.
  - Verification via `../../../common/compare_file.pl` against:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `data/shadow`
    - `/etc/gshadow` vs `config/etc/gshadow`
- **Dependencies**:
  - Shadow test harness scripts (`config.sh`, `log.sh`), Perl comparator, fixture files under `config/` and `data/`.
  - Requires privileged/system-like environment where modifying `/etc/*` is permitted in test isolation.
- **Integration role**:
  - One scenario in the `usermod` regression suite, specifically the “expiry disable” behavior (`-e -1`).
  - Ensures change is reflected in `/etc/shadow` while other account databases remain as expected.
- **Risks / caveats**:
  - Tight coupling to exact file contents; benign format/order differences can fail test.
  - `trap ... 0` depends on shell semantics; cleanup correctness is critical due to touching account files.
  - If environment isolation is weak, test could affect host account state.
- **Study notes**:
  - Main assertion is state-based file diffing, not command output parsing.
  - Success path explicitly clears trap (`trap '' 0`) after manual `restore_config`, avoiding duplicate restore/log side effects.

