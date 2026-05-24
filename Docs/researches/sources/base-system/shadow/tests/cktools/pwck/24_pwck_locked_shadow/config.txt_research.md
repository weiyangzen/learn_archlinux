# Research: sources/base-system/shadow/tests/cktools/pwck/24_pwck_locked_shadow/config.txt

Source group: `group-005001-a2315e4393ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/24_pwck_locked_shadow/config.txt`
### Purpose
Placeholder config file for this test case; currently empty.

### Important symbols/configuration
- None defined in this file.
- Behavior is therefore fully driven by `pwck.test` and shared test harness scripts.

### Dependencies
- Indirect only: test harness likely reads `config.txt` conventionally, but no local overrides are present.

### Integration role
- Keeps directory structure consistent with other `shadow` test cases that may require per-test config material.

### Risks
- Empty file can hide missing intended per-test settings if contributors assume it is populated.
- No inline documentation explaining why it is empty.

### Study notes
- Check sibling test directories to confirm whether empty `config.txt` is intentional pattern vs omission.

---

## `sources/base-system/shadow/tests/cktools/pwck/24_pwck_locked_shadow/pwck.test`
### Purpose
Validates that `pwck` detects a locked shadow database (`/etc/shadow.lock`), exits with expected failure code, emits expected error output, and does not mutate account database files.

### Important symbols/configuration
- `set -e`: fail fast on unexpected non-zero exits.
- `trap '...; restore_config; rm -f /etc/shadow.lock' 0`: cleanup and failure logging on script exit.
- Harness calls:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Core assertions:
  - `pwck 2>tmp/pwck.err && exit 1 || { status=$?; }` ensures command must fail.
  - `test "$status" = "4"` expects lock-related exit status `4`.
  - `diff -au data/pwck.err tmp/pwck.err` checks exact stderr text.
  - `compare_file.pl` verifies `/etc/{passwd,group,shadow,gshadow}` unchanged.

### Dependencies
- Runtime tools: `pwck`, `touch`, `diff`, `cat`, `rm`, POSIX shell.
- Project scripts: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
- Fixture files:
  - `data/pwck.err` (expected stderr)
  - `config/etc/*` baseline account DB snapshots
- Requires permission to create/remove `/etc/shadow.lock` and read `/etc` account files in test environment.

### Integration role
- Part of `shadow` cktools/pwck regression suite.
- Guards lock-handling behavior and non-destructive failure semantics in system account consistency checks.

### Risks
- Global path side effects: touches real `/etc/shadow.lock`; unsafe outside isolated test environment.
- Message diff is brittle across localization or wording changes in `pwck`.
- Exit code contract (`4`) may vary across versions/patches; strict assertion can cause false failures.
- `set -e` plus compound command relies on careful control flow; edits can accidentally change failure capture semantics.

### Study notes
- Confirm expected stderr fixture (`data/pwck.err`) for exact lock message text and locale assumptions.
- Review `common/config.sh` to understand how `/etc` files are sandboxed/restored during tests.
- Compare with nearby `pwck` tests to map full exit-code taxonomy and error-handling conventions.

