# Research: sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/userdel.test

Source group: `group-005552-efce6651d45d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/config.txt`

- **Purpose**: Minimal fixture input declaring group state (`group foo, GID 1000`) for this failure-path test scenario.
- **Important symbols/configuration**:  
  - `group foo, GID 1000`: ensures a known group exists while testing `userdel` behavior when `/etc/passwd` cannot be opened.
- **Dependencies**: Consumed by the shadow test harness setup logic (via shared test framework scripts, not shown here).
- **Integration role**: Provides deterministic pre-test account database baseline so post-test file integrity checks are meaningful.
- **Risks**: Very sparse fixture; if harness defaults change, this single-line config may no longer fully describe required state.
- **Study notes**: Verify how `config.txt` is parsed in the common framework to confirm whether this line creates only `/etc/group` entries or also related account artifacts.

---

### FILE: `sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/userdel.test`

- **Purpose**: Regression/failure test proving `userdel foo` reports an error and exits with status `1` when opening `/etc/passwd` fails.
- **Important symbols/configuration**:  
  - `set -e`: fail fast, except where failure is intentionally captured.  
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so` + `FAILURE_PATH=/etc/passwd`: injects synthetic open/read-write failure for `/etc/passwd`.  
  - `trap 'log_status ...; restore_config' 0`: guarantees cleanup and failure logging on abnormal exit.  
  - `status` capture block around `userdel foo`: expects command failure and stores exit code.  
  - `diff -au data/userdel.err tmp/userdel.err`: validates exact stderr behavior against golden output.  
  - `compare_file.pl` checks on `passwd/group/shadow/gshadow`: asserts no unintended file mutation.
- **Dependencies**:  
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.  
  - Failure-injection shared object: `open_RDWR_failure.so`.  
  - Perl comparator: `compare_file.pl`.  
  - Expected stderr fixture: `data/userdel.err`.
- **Integration role**: One negative-path test in shadow’s `userdel` failure suite; validates robustness, correct diagnostics, and transactional safety under file-open errors.
- **Risks**:  
  - Error-message diff is brittle to wording/localization changes.  
  - Relies on `LD_PRELOAD` semantics; may be environment/platform sensitive.  
  - Assumes exit status exactly `1`; upstream behavior changes could break test despite acceptable failure handling.
- **Study notes**:  
  - Good pattern for fault-injection tests: induce syscall failure, assert status, assert stderr, then assert full file invariants.  
  - If porting, inspect how `open_RDWR_failure.so` matches `FAILURE_PATH` and which libc/open variants it intercepts.

