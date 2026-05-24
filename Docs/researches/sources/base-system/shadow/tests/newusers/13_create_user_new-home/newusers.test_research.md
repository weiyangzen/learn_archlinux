# Research: sources/base-system/shadow/tests/newusers/13_create_user_new-home/newusers.test

Source group: `group-006646-eb7028435a61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/13_create_user_new-home/config.txt`

### Purpose
Empty per-file config override for this test case.

### Important symbols/configuration
- No entries present.
- Implies this case likely relies entirely on shared defaults loaded via `../../common/config.sh` from the test script.

### Dependencies
- Indirect only: consumed (if at all) by common test harness config logic.

### Integration role
- Acts as a placeholder in the standard test-case layout (`config.txt` + `*.test`), keeping this case structurally consistent with other shadow tests.

### Risks
- If harness expects required keys in `config.txt`, empty content could cause implicit-default behavior that may vary by environment/harness version.

### Study notes
- Verify how `save_config` / `change_config` in `common/config.sh` treat empty case-local config files.

---

## FILE: `sources/base-system/shadow/tests/newusers/13_create_user_new-home/newusers.test`

### Purpose
End-to-end regression test asserting `newusers` creates a user home directory and updates account databases as expected.

### Important symbols/configuration
- `set -e`: fail-fast on command errors.
- `log_start`, `log_status`: test lifecycle reporting (`../../common/log.sh`).
- `save_config`, `change_config`, `restore_config`: temporary system config/account DB setup/rollback (`../../common/config.sh`).
- `trap ... 0`: cleanup + failure logging on exit; trap is updated mid-test to include home dir cleanup.
- `newusers data/newusers.list`: action under test.
- Validation points:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` compared with expected files via `../../common/compare_file.pl`.
  - Home existence check: `test -d /tmp/test-newusers`.
  - Home content/metadata check: `stat --printf "%A %U:%G %N\n" ... | sort` then `diff` against `data/home_ls-a`.

### Dependencies
- Shell utilities: `test`, `rm`, `stat`, `sort`, `diff`.
- Shadow tooling: `newusers`.
- Harness/shared scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Fixture files under `data/` and writable `tmp/`.

### Integration role
- One scenario within `shadow/tests/newusers` focused specifically on “create user + create new home”.
- Confirms both account DB mutation and filesystem side effects, not just command exit status.

### Risks
- Touches real `/etc/*` paths in script logic; safe execution depends on harness isolation/backup-restore correctness.
- Assumes fixed home path `/tmp/test-newusers`; collisions possible with concurrent runs.
- `stat` output format and `--printf` behavior can vary across platforms/coreutils versions.
- Globbing `/tmp/test-newusers/.*` may include `.`/`..`; stderr is silenced, but portability edge cases remain.

### Study notes
- Check `data/newusers.list` to confirm which fields trigger home creation behavior.
- Review expected `data/home_ls-a` to infer required ownership/mode semantics for created home skeleton.
- Inspect `common/config.sh` to understand whether PAM/login.defs options influencing home creation are overridden for this case.

