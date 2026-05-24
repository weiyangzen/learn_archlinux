# Research: sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/useradd.test

Source group: `group-007973-3c72cfd56ad3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/config.txt`

### Purpose
Defines the initial test fixture state for this case: a minimal system with one pre-existing user (`foo`) and documented credential comments.

### Important symbols / configuration
- `user foo`: seeds a user entry before test actions.
- Commented passwords (`root`, `myuser`) indicate known fixture credentials used by the broader harness, but not directly consumed in this file.

### Dependencies
- Parsed by the surrounding Shadow test harness (`change_config`, `save_config`, etc. in common scripts) rather than by `useradd` directly.

### Integration role
Provides baseline account state so `useradd.test` can execute deterministically and compare resulting `/etc/{passwd,group,shadow,gshadow}` against golden files.

### Risks
- If fixture semantics (`user foo`) change in harness code, this setup may no longer produce expected baseline files.
- Password comments can drift from real fixture values and mislead debugging.

### Study notes
- Check how `config.txt` directives are interpreted in `../../../common/config.sh`.
- Confirm whether `foo` is expected to exist before or after `useradd -r foo`; behavior depends on harness reset logic.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/useradd.test`

### Purpose
Regression test ensuring `useradd -r` (system account creation) ignores supplementary groups configured via `GROUPS` in `/etc/default/useradd`.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `change_config` / `restore_config`: harness lifecycle for mutating and restoring system account files.
- `trap '... restore_config' 0`: guarantees cleanup on exit/failure.
- Core operation: `useradd -r foo`.
- Assertions: `compare_file.pl` against golden `data/{passwd,group,shadow,gshadow}`.

### Dependencies
- `../../../common/config.sh`
- `../../../common/log.sh`
- `../../../common/compare_file.pl`
- Golden expected files in local `data/` directory.
- Host tools: `useradd`, shell utilities.

### Integration role
Acts as a focused usertools test in Shadow’s suite, validating policy around system-user group assignment and preventing regressions in default-group handling.

### Risks
- Test implicitly depends on exact file formatting/order in account DB files; harmless upstream formatting changes may cause failures.
- Assumes harness-controlled environment; running outside isolated test setup could produce nondeterministic results.
- Potential ambiguity if `foo` already exists unless harness reset guarantees clean state.

### Study notes
- Trace `change_config` to see how `/etc/default/useradd` is set for this case (especially `GROUPS` content).
- Inspect `data/group` expectation to verify that groups like `bin/adm/man/cdrom` are intentionally absent for `foo`.
- Useful companion area: other `useradd -r` tests for contrast with non-system-user behavior.

