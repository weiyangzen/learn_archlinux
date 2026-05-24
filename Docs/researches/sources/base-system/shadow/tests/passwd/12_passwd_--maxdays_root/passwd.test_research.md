# Research: sources/base-system/shadow/tests/passwd/12_passwd_--maxdays_root/passwd.test

Source group: `group-006868-821eb4248dfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/12_passwd_--maxdays_root/passwd.test`

**Purpose**
- End-to-end regression test verifying that `root` can run `passwd --maxdays 10 foo` successfully.
- Confirms both command output and resulting account database state.

**Important symbols / configuration**
- `set -e`: fail fast on any non-zero command.
- `log_start`, `log_status` (from `../../common/log.sh`): structured test logging.
- `save_config`, `change_config`, `restore_config` (from `../../common/config.sh`): test fixture setup/teardown around system account files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures failure is logged and config restored on exit unless explicitly cleared.
- Golden files used for assertions:
  - Output: `data/passwd.out`
  - Shadow state: `data/shadow`
  - Other account DB baselines: `config/etc/{passwd,group,gshadow}`

**Dependencies**
- Runtime tools: `passwd`, `diff`, `cat`, shell utilities.
- Local test infra: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Writable temp path: `tmp/passwd.out`.

**Integration role**
- Part of the `shadow` passwd test suite; this case specifically validates privileged (`root`) max-days modification behavior.
- Protects against regressions in:
  - CLI output text/format
  - `/etc/shadow` update semantics
  - unintended modifications to `/etc/passwd`, `/etc/group`, `/etc/gshadow`.

**Risks / fragility**
- Output comparison is strict (`diff` against `data/passwd.out`), so locale/message wording/version changes can cause false failures.
- Assumes user `foo` exists in fixture prepared by `change_config`; missing fixture consistency will break test.
- Trap on signal `0` (EXIT) is robust for cleanup, but any failure before fixture setup could still produce confusing logs.

**Study notes**
- Good pattern for privileged command tests: execute command, validate stdout, then validate all relevant account DB files.
- The explicit `trap '' 0` after success prevents false failure logging during normal exit.

