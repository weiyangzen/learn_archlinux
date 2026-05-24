# Research: sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/config.txt

Source group: `group-005217-c9b85d1a349c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/chsh.test`

### Purpose
Negative test for `chsh`: verifies behavior when opening `/etc/passwd` fails. It ensures:
- `chsh` exits with status `1`
- expected error text is emitted
- no account database files are modified

### Important Symbols / Configuration
- `set -e`: abort on unexpected command failures.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test harness functions.
- `save_config` / `restore_config`: snapshot and restore system account files.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees cleanup on early exit.
- `change_config`: applies fixture-defined local account setup before running test.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/passwd`
  This forces open/read-write failure for `/etc/passwd`.
- Command under test: `chsh -s /bin/sh bin`.
- Expected stderr baseline: `data/chsh.err`.
- File integrity checks via `../../../common/compare_file.pl` against saved `config/etc/{passwd,group,shadow,gshadow}`.

### Dependencies
- Runtime tools: `chsh`, `diff`, `cat`, shell.
- Shared harness assets:
  - `common/config.sh`
  - `common/log.sh`
  - `common/open_RDWR_failure.so`
  - `common/compare_file.pl`
- Fixture files/directories:
  - `data/chsh.err`
  - `config/etc/*`
  - writable `tmp/` directory.

### Integration Role
Part of Shadow’s failure-path tests for `chsh`. It validates robustness and non-destructive behavior under low-level file open errors, complementing normal-path tests.

### Risks / Fragility
- Highly environment-sensitive: relies on `LD_PRELOAD` and libc loader behavior.
- Assumes exact exit code (`1`) and exact stderr diff; message wording/localization changes can break test.
- Uses real `/etc/*` paths; safety depends on harness isolation and correct `save_config`/`restore_config`.
- `set -e` plus compound command style can make failures harder to diagnose if harness helpers change behavior.

### Study Notes
- The `cmd && exit 1 || { status=$?; }` pattern captures expected failure while forcing failure if command unexpectedly succeeds.
- File comparison after fault injection is the key invariant: failed `chsh` must not partially mutate account databases.
- Test demonstrates a reusable pattern for syscall-failure simulation with `LD_PRELOAD`.

---

## FILE: `sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/config.txt`

### Purpose
Fixture declaration used by shared `change_config` logic to create required account/group state for this test case.

### Important Symbols / Configuration
- `group foo, GID 1000`: defines a group entry expected to exist during test setup.

### Dependencies
- Parsed by harness code in `common/config.sh` (exact parser behavior not shown in provided context).

### Integration Role
Provides minimal config input so the test environment has deterministic group data before running `chsh` failure scenario.

### Risks / Fragility
- Depends on undocumented mini-DSL semantics in `change_config`; format changes in parser could invalidate this fixture.
- Fixed GID (`1000`) may collide in non-isolated environments if harness does not fully virtualize state.

### Study Notes
- Sparse fixture suggests this case does not need extensive user/group topology, only enough baseline for `chsh` execution path.

