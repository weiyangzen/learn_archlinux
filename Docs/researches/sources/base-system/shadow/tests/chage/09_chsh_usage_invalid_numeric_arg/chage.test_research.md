# Research: sources/base-system/shadow/tests/chage/09_chsh_usage_invalid_numeric_arg/chage.test

Source group: `group-004572-ba6dd01df3a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/09_chsh_usage_invalid_numeric_arg/chage.test`

- **Purpose**
  - Regression/behavior test for `chage`: when invalid numeric arguments are passed to `-I/-m/-M/-W`, `chage` should fail, return exit code `2`, and print a stable usage/error message.

- **Important symbols / flow**
  - `set -e`: fail fast on unexpected nonzero commands.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports test harness helpers.
  - `save_config` / `change_config` / `restore_config`: sandbox and restore account DB files.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure logging on premature exit.
  - Invalid option matrix:
    - Negative integers: `-12` for `-I/-m/-M/-W`
    - Non-integers/alnum: `a`, `12.5`, `12a`, `a12`
  - Command under test: `chage $opt bin 2>tmp/usage.out`
  - Expected failure contract:
    - command must fail (`&& exit 1 || status=$?`)
    - `status == 2`
    - stderr compared to golden file `data/usage.out` after value normalization:
      - `v=$(echo $opt | cut -d' ' -f2)`
      - `sed -e "s/'$v'/'VAL'/" -i tmp/usage.out`
  - Postcondition integrity checks:
    - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` to verify no mutation.

- **Dependencies**
  - Runtime tools: `chage`, `sed`, `cut`, `diff`, `cat`, shell builtins.
  - Harness files/scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`, `data/usage.out`.

- **Integration role**
  - Part of shadow test suite negative-path validation for `chage` argument parsing and user-facing diagnostics consistency.

- **Risks / fragility**
  - Message matching is brittle across localization or wording changes (even with `'VAL'` normalization).
  - In-place `sed -i` behavior can vary across platforms (GNU/BSD differences).
  - Test title string says `"chage displays ... when -l is used..."`, but loop does not test `-l`; likely stale copy text.
  - Directory name includes `chsh` while file tests `chage`; potential naming inconsistency that can confuse maintainers.

- **Study notes**
  - This test validates both functional failure semantics (exit status) and non-functional interface stability (stderr format).
  - The final DB-file comparisons enforce strong “no side effects on invalid input” guarantees.

---

### `sources/base-system/shadow/tests/chage/09_chsh_usage_invalid_numeric_arg/config.txt`

- **Purpose**
  - Per-test configuration override file for harness-driven setup.

- **Observed content**
  - Empty file (no overrides).

- **Integration role**
  - Signals this case runs with default harness config from shared `config.sh`/saved system files.

- **Risks / notes**
  - Empty-on-purpose files can be mistaken for incomplete setup; worth documenting convention in suite docs.

