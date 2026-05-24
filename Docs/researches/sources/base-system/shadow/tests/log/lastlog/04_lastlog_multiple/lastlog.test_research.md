# Research: sources/base-system/shadow/tests/log/lastlog/04_lastlog_multiple/lastlog.test

Source group: `group-006529-d04b35a714e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/lastlog/04_lastlog_multiple/config.txt`
- **Purpose**: Declares precondition test data for this scenario: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**: Plain-text requirement line `user foo exists, UID 1000`.
- **Dependencies**: Consumed by the surrounding shadow test harness/config helpers (not directly parsed in the shown shell script).
- **Integration role**: Anchors deterministic UID placement so `lastlog` offsets/entries are stable for comparison.
- **Risks**: If the environment has different UID mapping or missing user `foo`, the test may fail for setup reasons rather than `lastlog` behavior.
- **Study notes**: Check how `save_config/change_config/restore_config` read `config.txt` in `tests/common/*.sh` to confirm exact enforcement semantics.

### `sources/base-system/shadow/tests/log/lastlog/04_lastlog_multiple/lastlog.test`
- **Purpose**: End-to-end regression test validating `lastlog` reports multiple users after simulated logins.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - `log_start`, `log_status`, `save_config`, `change_config`, `restore_config`.
  - Trap on exit: marks failure + restores config unless cleared at success.
  - Reinitializes `/var/log/lastlog` to empty (`> /var/log/lastlog`), then triggers logins for `foo`, `bar`, `baz` via `login.exp`.
  - Validation pipeline: remove `"Never logged in"` lines, extract first space-delimited field, compare with golden `data/lastlog.list`.
- **Dependencies**:
  - System tools: `lastlog`, `grep`, `cut`, `diff`, shell utilities.
  - Expect script `login.exp`.
  - Writable `/var/log/lastlog` and privilege level permitting login simulation.
  - Golden file `data/lastlog.list`.
- **Integration role**: Verifies log subsystem behavior in shadow test suite by combining login path + report path (`lastlog` output correctness).
- **Risks**:
  - Parses username with `cut -d" " -f1`; brittle against varying output spacing/localization.
  - Hard-coded users `bar`/`baz` are not declared in shown `config.txt`; relies on broader fixture setup.
  - Directly truncating `/var/log/lastlog` can be invasive outside isolated test environments.
- **Study notes**:
  - Confirm locale assumptions (`LC_ALL`) to keep output stable.
  - Inspect `data/lastlog.list` to verify expected ordering contract (UID order vs login order).
  - Review harness cleanup guarantees since comment notes `/var/log/lastlog` “will not be restored” by that specific operation.

### `sources/base-system/shadow/tests/log/lastlog/04_lastlog_multiple/login.exp`
- **Purpose**: Helper driver that simulates a login session for a target user to generate lastlog entries.
- **Important symbols/configuration**:
  - Argument handling: one arg selects user, default `foo`.
  - `set timeout 2` and `expect_after default { ... FAIL ... }` for global failure handling.
  - Flow: spawn `/bin/bash` → wait for `# ` prompt → send `login -f $user` → expect `$ ` prompt → send `exit`.
- **Dependencies**:
  - `expect` runtime.
  - `/bin/bash`.
  - `login` command supporting `-f`.
  - Prompt assumptions (`# ` for root shell, `$ ` after user login).
- **Integration role**: Provides deterministic session trigger used by `lastlog.test` for multiple users.
- **Risks**:
  - Prompt matching is environment-sensitive (custom PS1 or non-root shell breaks `expect "# "`).
  - Very short timeout (`2s`) may cause flaky failures on slow CI/VMs.
  - Assumes successful non-interactive `login -f`; PAM/policy differences may alter behavior.
- **Study notes**:
  - For robustness, consider explicit prompt control in spawned shell (`PS1`) if test framework permits.
  - Confirm whether failures are distinguishable (auth vs timeout vs prompt mismatch) from current generic `FAIL` path.

