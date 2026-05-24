# Research: sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/groupadd.test

Source group: `group-006023-cb1240eecf4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/config.txt`

### Purpose
Fixture metadata for the `groupadd -p` test scenario. It documents baseline credential assumptions and expected user/group context before test execution.

### Important symbols / configuration
- Commented notes:
  - “no testsuite password”
  - root and `myuser` password hints
- Active scenario line:
  - `user foo, in group users`

### Dependencies
- Consumed implicitly by surrounding test harness/humans; no executable logic in this file.
- Tied to fixture trees under this test directory (`config/`, `data/`) used by `groupadd.test`.

### Integration role
Defines/communicates preconditions for deterministic comparison of system account files after running `groupadd`.

### Risks
- Drift between these notes and actual fixture files can mislead debugging.
- Plaintext password comments are test-only but still sensitive-looking and can cause confusion if reused outside isolated test environments.

### Study notes
Use this file as scenario context, not as authoritative runtime state; actual pass/fail is driven by file comparisons in the shell test.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/groupadd.test`

### Purpose
End-to-end functional test verifying `groupadd` can create a group with a password (`-p`) and correctly update account databases.

### Important symbols / configuration
- Shell safety: `set -e`
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core command under test:
  - `groupadd -p password foo`
- Assertions via:
  - `../../../common/compare_file.pl` against:
    - `config/etc/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- System binaries: `groupadd`, POSIX `sh`.
- Test framework scripts in `tests/common`.
- Golden fixture files in local `config/` and `data/`.

### Integration role
Part of Shadow’s group-tools regression suite; validates both group creation behavior and side effects across `/etc/group` and `/etc/gshadow` (and unchanged/expected state for passwd/shadow files).

### Risks
- Uses `groupadd -p password` with cleartext input; behavior depends on how target `groupadd` handles hashing/acceptance, which may vary by build/config.
- Direct comparison of full system files can be brittle if environment isolation is incomplete.
- Echo label says “Check the passwd file...” while comparing `/etc/passwd`; correct but easy to misread in logs when diagnosing unrelated failures.

### Study notes
Read this test with `config.sh` semantics in mind: correctness depends heavily on how filesystem redirection/sandboxing is implemented there. The explicit restore+trap pattern is key to preventing test contamination.

