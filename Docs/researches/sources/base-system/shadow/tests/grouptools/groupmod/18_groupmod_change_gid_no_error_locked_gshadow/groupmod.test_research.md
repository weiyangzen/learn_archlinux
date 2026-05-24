# Research: sources/base-system/shadow/tests/grouptools/groupmod/18_groupmod_change_gid_no_error_locked_gshadow/groupmod.test

Source group: `group-006228-883c64ecc7b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `18_groupmod_change_gid_no_error_locked_gshadow/config.txt`

- **Purpose**: Defines initial fixture state for the test scenario: a group `foo` with `GID 1000`.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: baseline group entry expected before `groupmod -g` runs.
- **Dependencies**:
  - Consumed by the test harness setup (`change_config`/fixture loader from shared test infra), not directly executable.
- **Integration role**:
  - Provides deterministic input so the test can verify a GID change from `1000 -> 1001` without touching `gshadow`.
- **Risks**:
  - If fixture parsing logic changes, this minimalist line may fail silently or mis-seed `/etc/group`.
  - Assumes no conflicting preexisting `foo` entry in test environment after setup.
- **Study notes**:
  - Compare this fixture with `data/group` expected output to confirm the exact post-change line format and whether only GID mutates.

---

## `groupmod.test` — `18_groupmod_change_gid_no_error_locked_gshadow/groupmod.test`

- **Purpose**: Regression test that `groupmod` does **not** error on `/etc/gshadow.lock` when only changing group GID (i.e., when `gshadow` content should remain unchanged).
- **Important symbols/configuration**:
  - `set -e`: fail fast on any command error.
  - Sources shared helpers:
    - `../../../common/config.sh` (environment/fixture manipulation, `save_config`, `change_config`, `restore_config`)
    - `../../../common/log.sh` (`log_start`, `log_status`)
  - Trap:
    - On exit/failure: logs failure, restores config, removes `/etc/gshadow.lock`.
  - Core action:
    - `touch /etc/gshadow.lock`
    - `groupmod -g 1001 foo`
  - Assertions via `compare_file.pl`:
    - `/etc/passwd` unchanged vs `config/etc/passwd`
    - `/etc/group` matches `data/group`
    - `/etc/shadow` unchanged vs `config/etc/shadow`
    - `/etc/gshadow` unchanged vs `config/etc/gshadow`
- **Dependencies**:
  - Runtime tools: `groupmod`, `touch`, `rm`, POSIX shell.
  - Test utilities: `compare_file.pl`, common shell libraries.
  - System files under `/etc` (requires privileged or sandboxed test environment that permits mutation).
- **Integration role**:
  - Validates lock-check behavior boundary in Shadow’s `groupmod`: lock sensitivity should be conditional on whether `gshadow` is modified.
  - Guards against regressions where `groupmod` unnecessarily requires `gshadow` lock availability for non-`gshadow` updates.
- **Risks**:
  - Environment-coupled: direct writes to `/etc/*` can be hazardous outside isolated test roots.
  - Trap is set to always log `"FAILURE"` unless cleared; correctness depends on the explicit success path resetting trap near end.
  - Test verifies final file contents, not syscall-level lock-check internals; behavior could pass while implementation changes internally.
- **Study notes**:
  - Review neighboring `groupmod` tests for cases where `gshadow` *is* changed to contrast expected lock failure behavior.
  - Check shared `config.sh` to confirm whether operations are done in chroot/tmp rootfs or host `/etc`, which affects reproducibility and safety.

