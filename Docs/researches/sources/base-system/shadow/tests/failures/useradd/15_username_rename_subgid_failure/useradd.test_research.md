# Research: sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/useradd.test

Source group: `group-005519-7e5077d29b3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/config.txt`
### Purpose
Defines a minimal pre-test fixture: ensure group `foo` exists with `GID 1000`.

### Important symbols/config
- `group foo, GID 1000`: input consumed by the shared test harness setup (`change_config` path).

### Dependencies
- Indirectly depends on `../../../common/config.sh` parsing/applying this file format.

### Integration role
- Establishes deterministic state before running `useradd foo` in the failure-injection test.

### Risks
- If fixture parser semantics change, this line may not produce the intended baseline.
- Hardcoded GID can collide if harness isolation is weak.

### Study notes
- Confirm how `save_config/change_config/restore_config` interpret `group ...` entries to understand baseline guarantees.

---

## `sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/useradd.test`
### Purpose
Validates `useradd` behavior when writing `/etc/subgid` fails (simulated rename failure), including:
1. Non-zero failure path.
2. Exact exit status (`18`).
3. Expected stderr text.
4. No unintended mutations in account databases.

### Important symbols/configuration
- `set -e`: abort on unexpected command failures.
- `trap '... restore_config' 0`: always restore system files; marks failure unless explicitly cleared.
- Failure injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/subgid`
- Expected status check: `test "$status" = "18"`.
- Output validation: `diff -au data/useradd.err tmp/useradd.err`.
- State validation via `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

### Dependencies
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Shared tools/artifacts: `rename_failure.so`, `compare_file.pl`, fixture files under `data/` and `config/`.
- Runtime dependency on `useradd` behavior and numeric exit code conventions.

### Integration role
- Regression test in the Shadow failure suite ensuring transactional integrity when subordinate-ID file update fails.
- Guards against partial account creation or inconsistent `/etc/*` state under I/O failure.

### Risks
- Brittle to exact stderr wording (`diff` on full file).
- Hardcoded exit code (`18`) may vary across versions/patch sets.
- Requires controlled test environment with isolated `/etc` (or harness-managed sandbox) to avoid host contamination.

### Study notes
- Read `data/useradd.err` for exact expected diagnostic contract.
- Inspect common harness scripts to map lifecycle (`save/change/restore`) and failure logging behavior.
- If failures appear, first check whether `LD_PRELOAD` injection is active and whether `FAILURE_PATH` matching is exact.

