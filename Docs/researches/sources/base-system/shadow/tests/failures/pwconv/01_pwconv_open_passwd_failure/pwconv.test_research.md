# Research: sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/pwconv.test

Source group: `group-005435-6302b9ec8f46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/config.txt`

### Purpose
Defines minimal fixture data for this failure test case: a single group entry (`foo`, GID `1000`).

### Important symbols/configuration
- `group foo, GID 1000`: likely consumed by shared test setup tooling to materialize `/etc/group` content for the scenario.

### Dependencies
- Indirectly depends on the test harness parser used by shared scripts (not shown here).

### Integration role
- Acts as declarative input for environment setup before `pwconv.test` runs.

### Risks
- Very sparse fixture; if test behavior depends on richer account/group state, this file alone may not reveal that coupling.

### Study notes
- Track where `save_config`/`change_config` read this config format to confirm exact mapping into `/etc/*` fixture files.

---

## FILE: `sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/pwconv.test`

### Purpose
Validates that `pwconv` reports failure correctly when it cannot open `/etc/passwd`, and that it does not partially modify account databases.

### Important symbols/configuration
- `set -e`: abort on command failure (with explicit exceptions handled by control flow).
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness for config lifecycle and logging.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure status on exit unless cleared at success end.
- Failure injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/passwd`
  - Runs `pwconv` with stderr captured to `tmp/pwconv.err`.
- Expected status: `4` (`test "$status" = "4"`).
- Output assertion: `diff -au data/pwconv.err tmp/pwconv.err`.
- State assertions after failure:
  - `/etc/passwd` unchanged (`compare_file.pl`)
  - `/etc/group` unchanged
  - `/etc/shadow` absent
  - `/etc/gshadow` unchanged

### Dependencies
- Runtime tools: `pwconv`, `rm`, `diff`, `cat`, shell.
- Test utilities: `common/config.sh`, `common/log.sh`, `common/open_RDWR_failure.so`, `common/compare_file.pl`.
- Fixture/golden files: `config/etc/{passwd,group,gshadow}`, `data/pwconv.err`.

### Integration role
- One negative-path test in Shadow’s failure suite (`pwconv` path), specifically for open failure on passwd.
- Confirms both error signaling (exit code + message) and transactional safety (no unintended file mutations).

### Risks
- Brittle against wording changes in stderr (`diff` on exact file).
- Hard-codes exit code `4`; may fail if upstream code remaps error codes.
- Assumes controlled environment where `/etc/*` is test-scoped; unsafe outside harness isolation.
- `set -e` + complex `&& ... || { ... }` path is subtle and can be fragile if command structure changes.

### Study notes
- Review `open_RDWR_failure.so` behavior to confirm failure point semantics (open flags, target matching).
- Confirm whether exit code `4` is documented contract vs implementation detail.
- Check related `pwconv` failure tests for consistency in cleanup and status handling.

