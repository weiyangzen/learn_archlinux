# Research: sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/userdel.test

Source group: `group-005531-1bd273ad8bd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/config.txt`

**Purpose**
- Declares initial test fixture data: a group entry `foo` with `GID 1000`.

**Important symbols/configuration**
- `group foo, GID 1000`: input seed used by shared test setup (`change_config`) to materialize `/etc/group` state.

**Dependencies**
- Consumed indirectly by common test harness scripts (`../../../common/config.sh`) and fixture generation logic.
- Expected to align with snapshot files under `config/etc/*` used for post-test comparisons.

**Integration role**
- Supplies baseline identity/group state for a failure-injection `userdel` test, ensuring deterministic system files before deletion attempt.

**Risks**
- Minimal standalone context; if fixture parser format changes, this line may silently stop producing expected `/etc/group` content.
- Name collision risk if other fixtures also define `foo` inconsistently.

**Study notes**
- This file is data-only; behavior is defined by harness scripts, not here.
- Verify parser semantics in common config tooling when debugging unexpected `/etc/group` diffs.

---

## FILE: `sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/userdel.test`

**Purpose**
- Validates `userdel foo` failure path when writing `/etc/shadow` fails (simulated rename failure), and checks no account database files are mutated.

**Important symbols/configuration**
- `set -e`: aborts on unhandled command failures.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared setup/logging utilities.
- `save_config` / `restore_config`: snapshot and rollback of system files.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: fail-safe cleanup on exit.
- Failure injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/shadow`
  - Runs `userdel foo`, captures stderr to `tmp/userdel.err`.
- Expected exit status: `1`.
- Golden-output check: `diff -au data/userdel.err tmp/userdel.err`.
- State invariants checked with `compare_file.pl`:
  - `data/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shared harness scripts and helper binaries/libs under `../../../common/`.
- Prebuilt `rename_failure.so` implementing libc `rename` failure behavior.
- Fixture/golden files in local `data/` and `config/etc/`.
- `userdel` from shadow suite, plus shell tools (`diff`, `cat`, `test`, `rm`).

**Integration role**
- Part of shadow’s negative/failure regression suite for transactional safety during account deletion.
- Ensures failure in shadow update is surfaced to caller and does not partially corrupt `/etc/{passwd,group,shadow,gshadow}`.

**Risks**
- Golden stderr match is strict; legitimate wording/localization changes can fail test without semantic regression.
- Assumes failure path specifically triggered on `/etc/shadow`; internal implementation changes (different temp file/rename path) may break injection targeting.
- Requires reliable cleanup; trap handling is critical to avoid polluted test environment.

**Study notes**
- Key correctness property is atomicity/rollback across account DB files under injected I/O failure.
- The `&& exit 1 || { status=$?; }` pattern intentionally treats success as test failure and captures expected non-zero status.

