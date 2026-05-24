# Research: sources/base-system/shadow/tests/log/lastlog/06_lastlog-u_name/lastlog.test

Source group: `group-006535-109fb2c3ee68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/06_lastlog-u_name/config.txt`

**Purpose**
- Declares required fixture state for this test case: user `foo` must exist with UID `1000`.

**Important symbols / configuration**
- `user foo exists, UID 1000`: likely consumed by shared test harness setup to provision/verify account state before execution.

**Dependencies**
- Depends on harness logic that parses this config format (not shown here).
- Depends on system account database support (`/etc/passwd` or NSS-backed user resolution).

**Integration role**
- Provides deterministic precondition data for `06_lastlog-u_name` so username/UID lookup behavior is stable during `lastlog -u ...` checks.

**Risks**
- Hard-coded UID can conflict on systems where UID 1000 is already assigned differently.
- If harness does not enforce/repair this state, test outcomes may vary by host/container image.

**Study notes**
- Confirm how `common/config.sh` ingests `config.txt` and whether it creates users or only validates.
- Check whether UID pinning is required by this specific test or inherited convention.

---

### FILE: `sources/base-system/shadow/tests/log/lastlog/06_lastlog-u_name/lastlog.test`

**Purpose**
- Validates `lastlog -u <name>` behavior for a non-existent username (`baz`) against an empty `/var/log/lastlog`, and asserts expected output shape via golden file diff.

**Important symbols / configuration**
- `set -e`: immediate fail on command errors.
- `log_start`, `log_status`: test lifecycle logging from `../../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: environment/user fixture handling from `../../../common/config.sh`.
- `trap '... restore_config' 0`: ensures cleanup and failure status on exit unless explicitly cleared.
- `> /var/log/lastlog`: truncates/creates empty lastlog file.
- `lastlog -u baz > tmp/lastlog.out`: command under test.
- `cut -d" " -f1` + `diff -au data/lastlog.list ...`: compares first “space-delimited” field list to expected output.

**Dependencies**
- Runtime tools: `sh`, `lastlog`, `cut`, `diff`, `cat`, filesystem write access to `/var/log/lastlog`.
- Shared harness scripts under `tests/common/`.
- Expected fixture file `data/lastlog.list`.

**Integration role**
- Part of shadow’s `lastlog` test suite; specifically exercises username selector path (`-u` with name) rather than UID numeric path.
- Uses common harness hooks for consistent setup/teardown across suite.

**Risks**
- Modifies real `/var/log/lastlog` and explicitly says it “will not be restored”; unsafe outside isolated test environments.
- Parsing with `cut -d" " -f1` is brittle if output has variable leading spaces/tabs.
- Minor shell redirection style (`lastlog -u baz> ...`) is valid but easy to misread.
- Test expectation depends on locale/output format stability of `lastlog`.

**Study notes**
- Inspect `data/lastlog.list` to understand exact expected semantics for unknown user on empty database.
- Verify whether other tests rely on `/var/log/lastlog` state after this case.
- Consider whether safer temp-path indirection exists in harness for log files.

