# Research: sources/base-system/shadow/tests/chsh/04_chsh_usage_2_users/config.txt

Source group: `group-004790-a643498846a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chsh/04_chsh_usage_2_users/chsh.test`

### Purpose
Regression test for `chsh` argument validation: verifies that invoking `chsh -s /bin/sh` with **multiple user operands** (`root bin`) is rejected, emits the expected usage text, exits with status `2`, and leaves account databases unchanged.

### Important Symbols / Configuration
- `set -e`: fail fast on unexpected command errors.
- `log_start`, `log_status` (from `../../common/log.sh`): standardized test lifecycle logging.
- `save_config`, `change_config`, `restore_config` (from `../../common/config.sh`): snapshot/redirect system account files for safe mutation testing.
- `trap '... restore_config' 0`: cleanup + failure logging on script exit unless explicitly cleared.
- Test command:
  - `chsh -s /bin/sh root bin 2>tmp/usage.out && exit 1 || { status=$?; }`
  - Enforces failure path; captures stderr for golden comparison.
- Assertions:
  - `test "$status" = "2"`: expected usage error code.
  - `diff -au data/usage.out tmp/usage.out`: exact usage message match.
  - `compare_file.pl ...`: verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Dependencies
- Runtime shell + coreutils (`diff`, `cat`, `rm`, `test`).
- Shadow suite binary under test: `chsh`.
- Local test harness scripts:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- Fixture file: `data/usage.out`.
- Writable `tmp/` directory.

### Integration Role
Part of `shadow` `chsh` test matrix, specifically usage/error handling. Guards CLI contract (single-user semantics) and non-destructive behavior on invalid invocation, helping prevent regressions in option parsing and account-file write paths.

### Risks / Fragility
- Exact stderr diff is brittle to wording/whitespace/localization changes.
- Hard-coded expected status `2` assumes stable error-code convention.
- Depends on environment control from `config.sh`; misconfiguration could accidentally touch real system files.
- Relies on presence/permissions of `tmp/` and fixture paths.

### Study Notes
- This is a negative-path safety test, not functional shell-change coverage.
- The final file-integrity checks are key: they validate that parser errors short-circuit before any passwd/shadow write logic.
- Good candidate to pair with nearby tests for single-user valid calls and other usage failures.

---

## `sources/base-system/shadow/tests/chsh/04_chsh_usage_2_users/config.txt`

### Purpose
No explicit per-test configuration provided (empty file).

### Important Symbols / Configuration
- None present.

### Dependencies
- Likely consumed by surrounding harness convention, but this specific file contributes no directives/content.

### Integration Role
Acts as a placeholder to satisfy test layout consistency across directories.

### Risks / Fragility
- Minimal; only risk is reader confusion about whether omission is intentional.

### Study Notes
- Treat as intentionally empty unless other harness logic documents required keys for `config.txt`.

