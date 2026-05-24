# Research: sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/config.txt

Source group: `group-004873-e217ca2f735f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/config.txt`

### Purpose
Defines test fixture metadata/scenario description:
- `user foo`
- `group foo with typo in group`

This appears to document the intended mismatch case for `grpck` validation around group membership/user existence in `gshadow`.

### Important symbols / configuration
- `user foo`: expected valid user baseline.
- `group ... typo`: indicates intentionally malformed or inconsistent group/member setup (the actual runtime mismatch in the expect script references `foo2`).

### Dependencies
- Consumed indirectly by shared test harness scripts (`change_config`/fixture setup), not by this file alone in the snippet shown.

### Integration role
Acts as scenario descriptor within a numbered `grpck` test case directory (`13_*`), helping drive fixture generation or human understanding of expected corruption.

### Risks
- Ambiguity: text says “typo in group” while runtime checks refer to unknown member `foo2`; if fixture-generation logic depends on exact wording, mismatch can confuse maintenance.
- Not machine-validated in this snippet; drift between description and actual fixture data is possible.

### Study notes
- Verify how `config.txt` is parsed (if at all) in `../../../common/config.sh` flow.
- Compare with `data/` and `config/etc/*` files to confirm this description matches real corrupted state.

---

## FILE: `sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/grpck.exp`

### Purpose
Automates an interactive `grpck` session using Expect to validate behavior when `/etc/gshadow` contains an unknown member (`foo2`) for group `foo`.

### Important symbols / configuration
- `set timeout 2`: short interaction timeout.
- `expect_after default { ... FAIL ... }`: any unexpected output/timeouts fail test.
- Shell prompt bootstrap:
  - sets `PS1` to `# ` for root, `$ ` otherwise.
  - test expects root prompt (`expect "# "`), so root execution is required.
- Core expectations:
  - `"\'foo2\' is a member ... in /etc/gshadow but not in /etc/group"`
  - `"shadow group foo: no user foo2"`
  - prompt `"delete member 'foo2'? "` and answer `yes`
  - `"grpck: the files have been updated"`
  - exit status expected: `2`

### Dependencies
- `expect` runtime.
- System `grpck` binary and mutable `/etc/{group,gshadow}` prepared by surrounding shell harness.
- Root privileges (implied by prompt assertion and system file mutation).

### Integration role
This is the behavioral assertion core of the test case: it verifies interactive diagnostics, remediation prompt, mutation confirmation, and return code semantics.

### Risks
- Brittle string matching: exact messages must match locale/version output.
- Hardcoded root prompt expectation may fail in altered shell environments.
- `timeout 2` can cause flaky failures on slow CI.
- Exit code `2` assumption is version-specific behavior.

### Study notes
- Confirm test environment enforces `LC_ALL=C` to stabilize message text.
- Check `grpck` docs/source for meaning of return code `2` (likely “issues found/fixed”).

---

## FILE: `sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/grpck.test`

### Purpose
Top-level shell test driver: prepares system config sandbox, runs Expect interaction, then verifies resulting account database files against golden files.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure
  - `change_config` to apply test fixture
  - run `./grpck.exp`
  - compare `/etc/{passwd,group,shadow,gshadow}` with expected files using `compare_file.pl`
  - success logging + explicit `restore_config`, then disable trap.

### Dependencies
- Shared test framework scripts/functions (`log_start`, `log_status`, `save_config`, `change_config`, `restore_config`).
- Perl comparator `../../../common/compare_file.pl`.
- Fixture files:
  - `config/etc/passwd`, `config/etc/group`, `config/etc/shadow`
  - `data/gshadow`
- Writable real `/etc/*` in test environment (likely isolated container/chroot).

### Integration role
Provides end-to-end validation: not just `grpck` output, but filesystem state correctness post-fix and test-harness-safe cleanup.

### Risks
- Operates on `/etc/*`; unsafe outside isolated test env.
- Duplicate `restore_config` path (trap + explicit call) depends on idempotent restore.
- Test title string mentions “number of fields” which may be generic/copy-pasted and not specific to unknown user scenario.
- No explicit locale control here either; relies on harness defaults.

### Study notes
- Inspect common harness to confirm isolation strategy and restore idempotency.
- Validate why expected post-run `gshadow` comes from `data/gshadow` while others come from `config/etc/*` (likely only gshadow should change).

