# Research: sources/base-system/shadow/tests/chage/08_chsh_usage_invalid_date/chage.test

Source group: `group-004569-c2206181fab4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/08_chsh_usage_invalid_date/chage.test`

### Purpose
Validates that `chage` rejects invalid date arguments for `-d` and `-E`, returns exit status `2`, prints the expected usage/error text, and does not mutate account database files.

### Important symbols / configuration
- `set -e`: fail-fast behavior for unexpected command failures.
- `log_start`, `log_status`: test lifecycle logging from `../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: test sandbox/config snapshot controls from `../../common/config.sh`.
- `trap '... restore_config' 0`: ensures rollback on exit/failure.
- Test cases loop:
  - `-d 2011-09`
  - `-E 2011-09-09-11`
- Captures stderr to `tmp/usage.out`, then normalizes dynamic date text via:
  - `d=$(echo $opt | cut -d' ' -f2)`
  - `sed -e "s/'$d'/'DATE'/" -i tmp/usage.out`
- Compares against golden output: `diff -au data/usage.out tmp/usage.out`.
- Verifies no changes in `/etc/{passwd,group,shadow,gshadow}` via `../../common/compare_file.pl`.

### Dependencies
- Runtime tools: `chage`, `diff`, `sed`, `cut`, `cat`, POSIX shell.
- Test harness scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Fixtures/artifacts: `data/usage.out`, `tmp/usage.out`, `config/etc/*`.

### Integration role
Acts as a negative CLI-behavior regression test in the `shadow` test suite, specifically for date parsing and usage-message contract, while asserting system account files remain unchanged.

### Risks / fragility
- Output comparison is strict; message format changes can break test.
- `sed -i` behavior may vary across platforms.
- Assumes user `bin` exists in test environment.
- Directory name and log text include `chsh`/`-l` wording mismatch, suggesting copy/paste residue that could confuse maintenance.

### Study notes
- The status check (`2`) is the key semantic assertion for invalid date input.
- The normalization step intentionally removes variable date literals before diffing expected usage output.
- Final file integrity checks make this both a CLI-output and side-effect safety test.

---

## FILE: `sources/base-system/shadow/tests/chage/08_chsh_usage_invalid_date/config.txt`

### Purpose
Empty file in this work item; no local config overrides are defined here.

### Important symbols / configuration
None (zero content).

### Dependencies
None directly observable from file content.

### Integration role
Likely a placeholder within this test directory structure; provides no active behavior as-is.

### Risks / fragility
Low direct risk, but empty placeholder files can obscure whether configuration was intentionally omitted or accidentally removed.

### Study notes
No analyzable logic/content in this file.

