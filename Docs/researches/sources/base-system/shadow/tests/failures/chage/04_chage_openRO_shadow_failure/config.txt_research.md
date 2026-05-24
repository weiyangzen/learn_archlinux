# Research: sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/config.txt

Source group: `group-005181-3e7e474d3899`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/chage.test`

### Purpose
Negative test for `chage -l bin` when `/etc/shadow` cannot be opened read/write (simulated via preload hook). Verifies:
- `chage` exits with status `1`
- expected error text is emitted
- system account files remain unchanged

### Important symbols / configuration
- `set -e`: abort on unexpected command failures.
- `log_start`, `log_status`: test lifecycle logging from shared helpers.
- `save_config` / `change_config` / `restore_config`: snapshot/mutate/revert passwd/group/shadow fixtures.
- `trap '...; restore_config; chmod g+s /usr/bin/chage' 0`: always restore environment and setgid bit on exit.
- `chmod g-s /usr/bin/chage` before run, then `chmod g+s` after run: explicitly controls privilege behavior of `chage`.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDONLY_failure.so`
  - `FAILURE_PATH=/etc/shadow`
- Status capture pattern:
  - `chage ... && exit 1 || { status=$?; }`
  - ensures success path becomes failure, while expected command failure records real exit code.

### Dependencies
- Shared test infra:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/open_RDONLY_failure.so`
  - `../../../common/compare_file.pl`
- Local fixtures:
  - `data/chage.err` (expected stderr)
  - `config/etc/{passwd,group,shadow,gshadow}` (baseline files)
- Host binary and permissions:
  - `/usr/bin/chage` must exist and allow mode toggling
  - writable test temp path `tmp/chage.err`

### Integration role
Part of Shadow’s failure-path test suite for `chage`. This case specifically validates robust error handling around shadow-file open failures and guards against unintended account DB mutation during failure.

### Risks / fragility
- Requires permission to `chmod` `/usr/bin/chage`; environment-dependent.
- Uses `LD_PRELOAD`, which may be blocked in hardened environments.
- Assumes exact stderr match via `diff`; message drift/localization can break test.
- `trap` resets setgid to `g+s` unconditionally; could mask preexisting mode deviations if suite is interrupted mid-run.

### Study notes
- This is a classic fault-injection test: force a syscall-level failure and assert both behavior (`exit=1`, stderr) and no side effects (file compare).
- The explicit post-failure integrity checks across all four account DB files are central to regression prevention.

---

## FILE: `sources/base-system/shadow/tests/failures/chage/04_chage_openRO_shadow_failure/config.txt`

### Purpose
Declares fixture input for this test scenario.

### Important symbols / configuration
- `group foo, GID 1000`: test-local group definition used by shared config setup tooling.

### Dependencies
- Consumed indirectly by `change_config`/config framework in `../../../common/config.sh`.

### Integration role
Provides minimal deterministic identity/group state so the failure test runs against a known account DB layout.

### Risks / fragility
- Possible GID collision (`1000`) if test harness doesn’t isolate properly.
- Very small fixture; any hidden assumptions in helper scripts may not be obvious from this file alone.

### Study notes
- Keep in sync with `config/etc/*` generated/expected account files for reproducibility.

