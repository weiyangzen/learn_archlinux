# Research: sources/base-system/shadow/tests/failures/groupmod/02_groupmod_change_gid_change_primary_group_passwd_rename_failure/groupmod.test

Source group: `group-005292-8d1e0bc20062`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/groupmod/02_groupmod_change_gid_change_primary_group_passwd_rename_failure/config.txt`

**Purpose**
- Defines initial fixture state for the failure test: a single group entry `foo` with `GID 1000`.

**Important symbols / configuration**
- `group foo, GID 1000`: baseline group identity before running `groupmod -g 1001 foo`.

**Dependencies**
- Consumed by the surrounding test harness (`save_config` / `change_config` flow in `groupmod.test`).
- Implicitly tied to generated `/etc/group` and user/group fixture files under the test directory.

**Integration role**
- Establishes deterministic precondition so the test can verify behavior when GID change is attempted and a passwd rename failure is injected.

**Risks**
- Minimal standalone risk; main risk is fixture drift if other expected files (`data/group`, `config/etc/*`) are not kept consistent with this starting group state.

**Study notes**
- This file is intentionally sparse; the meaningful logic is in the shell test and shared harness scripts.


### FILE: `sources/base-system/shadow/tests/failures/groupmod/02_groupmod_change_gid_change_primary_group_passwd_rename_failure/groupmod.test`

**Purpose**
- Negative/failure-path test for `groupmod`: when changing group `foo` GID from `1000` to `1001`, and renaming `/etc/passwd` fails, `groupmod` should fail cleanly with expected status/output and no unintended file mutations.

**Important symbols / configuration**
- `set -e`: abort on unhandled command errors.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: default fail-safe cleanup/reporting on exit.
- `LD_PRELOAD=../../../common/rename_failure.so FAILURE_PATH=/etc/passwd`: fault injection hook; forces rename failure for passwd path.
- Command under test: `groupmod -g 1001 foo`.
- Expected exit code: `10` (`test "$status" = "10"`).
- Error output oracle: `diff -au data/groupmod.err tmp/groupmod.err`.
- File integrity checks:
  - `/etc/passwd` vs `config/etc/passwd` (unchanged),
  - `/etc/group` vs `data/group` (expected updated group state),
  - `/etc/shadow` and `/etc/gshadow` vs original config snapshots (unchanged).

**Dependencies**
- Shared harness and logging: `../../../common/config.sh`, `../../../common/log.sh`.
- Fault injector shared object: `../../../common/rename_failure.so`.
- Comparator utility: `../../../common/compare_file.pl`.
- Local fixtures/oracles: `config/etc/*`, `data/group`, `data/groupmod.err`, `tmp/`.

**Integration role**
- Part of `shadow` failure regression suite for `groupmod`, specifically validating error handling/rollback characteristics when primary-group/passwd update path encounters filesystem-level rename failure.

**Risks**
- Heavy reliance on exact stderr text (`diff` against golden file) can make test brittle across message wording changes.
- Exit-code contract (`10`) is strict; useful for regression, but may fail if upstream intentionally remaps codes.
- Uses `LD_PRELOAD`; environment/toolchain differences can affect reliability outside controlled CI/test envs.
- Partial rollback semantics are nuanced: test expects `/etc/group` to match `data/group` while passwd/shadow/gshadow remain baseline, so transactional expectations must stay aligned with implementation intent.

**Study notes**
- The script explicitly captures failing command status via `&& exit 1 || { status=$?; }`, ensuring the failure path is required.
- Final success path disarms trap (`trap '' 0`) only after all assertions and explicit `restore_config`, indicating disciplined cleanup handling.

