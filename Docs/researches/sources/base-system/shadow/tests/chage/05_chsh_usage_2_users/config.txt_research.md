# Research: sources/base-system/shadow/tests/chage/05_chsh_usage_2_users/config.txt

Source group: `group-004560-7f4c769bedcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/05_chsh_usage_2_users/chage.test`

### Purpose
Negative test for `chage`: verifies that passing **two usernames** (`bin nobody`) triggers a usage error, returns exit status `2`, and does **not** modify account databases.

### Important symbols / configuration
- `set -e`: fail fast on unexpected command failures.
- `log_start`, `log_status`: test lifecycle logging from shared harness.
- `save_config` / `change_config` / `restore_config`: sandbox/fixture setup and teardown via shared helpers.
- `trap '... restore_config' 0`: ensures restoration on any exit path; later cleared on success.
- Expected failure block:
  - `chage -I 12 bin nobody 2>tmp/usage.out && exit 1 || { status=$?; }`
  - Captures nonzero status from `chage`; forces failure if command unexpectedly succeeds.
- Assertions:
  - `test "$status" = "2"` for expected exit code.
  - `diff -au data/usage.out tmp/usage.out` for exact usage text.
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Dependencies
- Shared scripts: `../../common/config.sh`, `../../common/log.sh`.
- Shared checker: `../../common/compare_file.pl`.
- Local fixtures: `data/usage.out`, `tmp/usage.out`, `config/etc/*`.
- Runtime tool under test: `chage`.

### Integration role
Part of shadow test suite’s CLI contract coverage for `chage` argument validation. It couples command behavior (exit code + stderr text) with state-safety checks on account files.

### Risks
- Brittle to wording/format changes in usage output (strict `diff`).
- Assumes stable exit code semantics (`2`) across builds.
- Writes under `tmp/`; requires expected directory permissions/existence.
- Operates against `/etc/*` via harness indirection; misconfigured harness could impact host state.
- Directory name includes `chsh` (`05_chsh_usage_2_users`) while testing `chage`; potential naming confusion.

### Study notes
- Pattern is a good template for negative CLI tests: assert failure code, stderr contract, and no side effects.
- The explicit post-checks for all four account DB files are key to security-sensitive tooling validation.

---

## FILE: `sources/base-system/shadow/tests/chage/05_chsh_usage_2_users/config.txt`

### Purpose
No explicit per-test config content; likely placeholder indicating defaults from shared harness are sufficient.

### Important symbols / configuration
- File is empty.

### Dependencies
- Implicitly depends on harness behavior when `config.txt` is absent vs empty (this case uses empty file).

### Integration role
Acts as a declarative “no overrides” marker in test directory layout conventions.

### Risks
- If harness distinguishes missing vs empty config unexpectedly, behavior could differ; needs harness knowledge to confirm.
- Empty file can be overlooked during maintenance, causing uncertainty about intended test environment.

### Study notes
- Check common harness docs/scripts to confirm semantics of empty `config.txt` and whether it is required for discovery.

