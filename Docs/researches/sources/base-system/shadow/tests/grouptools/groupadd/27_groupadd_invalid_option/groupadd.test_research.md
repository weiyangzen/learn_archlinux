# Research: sources/base-system/shadow/tests/grouptools/groupadd/27_groupadd_invalid_option/groupadd.test

Source group: `group-006114-756cdd86824d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — fixture state description for `27_groupadd_invalid_option`
- **Purpose**: Documents the intended account/group baseline used by this test case before `groupadd` is invoked with an invalid option.
- **Important symbols/configuration**:
  - Commented credentials indicate known test passwords (`root`, `myuser`), likely for shared test harness assumptions.
  - User/group relationship matrix for `foo` includes deliberately split representations:
    - Present only in `/etc/group` (`users`)
    - Present only in `/etc/gshadow` (`tty`, `cdrom` admin/member note)
    - Normal membership/admin combinations (`floppy`, `disk`, `fax`)
  - This suggests the fixture is intentionally nontrivial, with edge-state coverage across `group` vs `gshadow`.
- **Dependencies**:
  - Consumed indirectly by test harness setup (`change_config`) that materializes `config/etc/*` files.
- **Integration role**:
  - Acts as human-readable metadata for fixture intent; helps reviewers interpret why file comparisons after failure path are strict.
- **Risks**:
  - If this description drifts from actual `config/etc/*` fixture files, debugging becomes misleading.
  - Mixed `/etc/group` vs `/etc/gshadow` presence can hide assumptions in tools that expect strict synchronization.
- **Study notes**:
  - Treat this as fixture documentation, not executable config.
  - Useful for validating that failure-path tests preserve unusual preexisting account/group inconsistencies.

---

### `groupadd.test` — regression test for invalid CLI option behavior
- **Purpose**: Verifies `groupadd` fails correctly on an invalid long option (`--zzinvalid`) and does not mutate account databases.
- **Important symbols/configuration**:
  - `set -e`: hard-fail on unexpected command errors.
  - Harness imports:
    - `../../../common/config.sh` (fixture lifecycle: `save_config`, `change_config`, `restore_config`)
    - `../../../common/log.sh` (`log_start`, `log_status`)
  - Exit trap: logs failure and restores config unless explicitly cleared at success.
  - Core assertions:
    - Command must fail, capturing `$status`.
    - Exit status must be exactly `2`.
    - STDERR must match golden file `data/groupadd.err` via `diff -au`.
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must remain byte-equivalent to fixture (`compare_file.pl` checks).
- **Dependencies**:
  - Runtime binaries/files: `groupadd`, `diff`, `cat`, shell, Perl (`compare_file.pl`), writable `tmp/`.
  - Test data: `data/groupadd.err`, `config/etc/*`.
- **Integration role**:
  - Negative-path CLI contract test in `shadow` grouptools suite.
  - Protects both UX (usage/error output) and safety invariant (no side effects on invalid arguments).
- **Risks**:
  - Error-output golden file is brittle across localization/version wording changes.
  - Strict status `2` can fail if implementation or wrapper normalizes error codes differently.
  - Relies on environment/setup correctness; if fixture prep fails silently, false positives/negatives are possible.
- **Study notes**:
  - This test emphasizes **atomic failure semantics**: reject invalid input, emit expected diagnostic, preserve system state.
  - When porting/updating, prioritize preserving semantic checks (fail + no mutation) even if message text needs controlled refresh.

