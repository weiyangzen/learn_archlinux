# Research: sources/base-system/shadow/tests/failures/usermod/18_usermod_-w_rename_subgid_failure/usermod.test

Source group: `group-005652-f6bc2b5e7a91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (`sources/base-system/shadow/tests/failures/usermod/18_usermod_-w_rename_subgid_failure/config.txt`)

### Purpose
Defines minimal test fixture data: a single group entry `foo` with `GID 1000`.  
This supports the failure-path `usermod` test setup for user/group state.

### Important symbols / configuration
- `group foo, GID 1000`: declarative input used by the shadow test harness to build `/etc/group` (and likely related baseline files) before running the scenario.

### Dependencies
- Consumed by the surrounding shadow test framework (via shared setup in `common/config.sh` and related generators), not directly executable itself.

### Integration role
- Provides deterministic baseline identity data so the `usermod -w` failure case can be validated without unrelated account-state noise.

### Risks
- Very sparse fixture; if harness assumptions change (e.g., needing explicit user `foo` definition in this file), test could fail for setup reasons rather than the intended `/etc/subgid` rename failure.

### Study notes
- This file is data-only; behavior is defined by harness scripts and `usermod.test`.

---

## `usermod.test` (`sources/base-system/shadow/tests/failures/usermod/18_usermod_-w_rename_subgid_failure/usermod.test`)

### Purpose
Validates that `usermod -w` correctly reports and handles a write/rename failure on `/etc/subgid`, including:
- non-zero exit behavior (`status 18` expected),
- correct error message output,
- no unintended modifications to account databases.

### Important symbols / configuration
- `set -e`: aborts on unhandled command failures.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees cleanup + failure logging unless explicitly cleared.
- `save_config` / `change_config` / `restore_config`: harness-controlled system-file snapshot/restore.
- Fault injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/subgid`
- Command under test: `usermod -w 100000-100000 foo`.
- Expected status: `18`.
- Golden stderr comparison: `diff -au data/usermod.err tmp/usermod.err`.
- Postcondition checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

### Dependencies
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Shared helpers/binaries: `rename_failure.so`, `compare_file.pl`.
- Test data files: `config/etc/*` baselines and `data/usermod.err` expected stderr.
- Requires a test environment where shadow tools and `/etc/*` fixture swapping are permitted.

### Integration role
- Part of shadow’s failure-regression suite for `usermod`.
- Specifically exercises transactional robustness/error reporting when subordinate ID file update fails during rename.

### Risks
- Hard-coded exit code `18` may be brittle across versions/platform variants.
- Error text diff is strict; minor wording/localization changes can fail test despite correct behavior.
- Relies on `LD_PRELOAD`; environments restricting preload/injection can produce false negatives.
- `set -e` plus manual `&& exit 1 || { status=$?; }` logic is subtle; future edits could accidentally change control flow.

### Study notes
- Key assertion pattern: force rename failure, then verify both user-facing diagnostics and full file-state immutability.
- Useful template for other shadow failure tests that must prove “no partial writes” semantics.

