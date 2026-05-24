# Research: sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/config.txt

Source group: `group-004845-488720b38ce9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/config.txt`

### Purpose
Defines human-readable test scenario inputs/assumptions for the `07_pwck_sort_NIS_client` case.

### Important symbols / configuration
- Commented credentials:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
  - `# no testsuite password`
- Scenario line: `user foo, in group users`

### Dependencies
- No executable logic here; consumed indirectly by test harness/docs for this case.
- Relies on surrounding test assets (`config/etc/*`, `data/*`) to materialize actual `/etc` files.

### Integration role
- Acts as scenario documentation/config companion for the `pwck` sorting test.
- Helps communicate account/group expectations tied to this NIS-client-labeled test directory.

### Risks
- If this file diverges from actual fixture files, it can mislead maintainers (documentation drift).
- Password comments are plain text; safe in test scope but still sensitive-looking content.

### Study notes
- The path name suggests NIS-related ordering behavior, but this file alone does not expose NIS syntax/details.
- Treat as descriptive metadata unless referenced explicitly by harness scripts.

---

## FILE: `sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/pwck.test`

### Purpose
Automated regression test verifying `pwck -s` can sort passwd entries and leave account databases matching expected fixtures.

### Important symbols / configuration
- Shell strictness: `set -e` (abort on first failing command).
- Harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle functions:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core operation:
  - `pwck -s`
- Assertions:
  - `../../common/compare_file.pl` compares expected vs actual:
    - `data/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `data/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`
- Success path clears trap and restores config.

### Dependencies
- Runtime tools: POSIX `sh`, `pwck`, Perl script `compare_file.pl`.
- Test framework scripts under `tests/common`.
- Writable test environment where `/etc/{passwd,group,shadow,gshadow}` are controlled by harness.

### Integration role
- Case-level check in shadow’s `cktools` suite for passwd sorting behavior.
- Verifies both direct target (`/etc/passwd`) and non-target files remain exactly expected, guarding against unintended side effects.

### Risks
- Mutates system account files via `change_config`; unsafe outside isolated test environments.
- `set -e` + trap means cleanup should run, but abnormal process termination could still leave temporary state.
- Ordering expectations may be sensitive to implementation changes in `pwck -s`.

### Study notes
- Good example of fixture-based golden-file testing with explicit side-effect checks.
- Pattern to reuse: save state -> apply fixture -> run tool -> compare all relevant files -> always restore state.

