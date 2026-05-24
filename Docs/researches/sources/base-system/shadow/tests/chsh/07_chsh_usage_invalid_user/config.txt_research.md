# Research: sources/base-system/shadow/tests/chsh/07_chsh_usage_invalid_user/config.txt

Source group: `group-004798-64a5042a8094`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chsh/07_chsh_usage_invalid_user/chsh.test`

### Purpose
Negative test for `chsh`: verifies behavior when invoked with a non-existent username (`chsh wronguser`).

### Important symbols / configuration
- `set -e`: fail fast on unexpected command errors.
- Shared harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle/harness calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup + failure log unless cleared at end.
- Expected return code check:
  - Captures non-zero exit from `chsh wronguser`, then asserts `status == 1`.
- Output oracle:
  - Compares stderr against `data/usage.out` via `diff -au`.
- State integrity checks:
  - Confirms `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `../../common/compare_file.pl` against `config/etc/*`.

### Dependencies
- Shell runtime (`/bin/sh`), `diff`, `cat`, `test`, `rm`.
- Test harness scripts and Perl helper (`compare_file.pl`).
- Files under test fixture dirs: `data/usage.out`, `config/etc/*`, `tmp/usage.out`.
- System command under test: `chsh`.

### Integration role
Part of Shadow `chsh` test suite; validates error-path UX and non-modification guarantees when user lookup fails.

### Risks / fragility
- Exact stderr diff can be brittle across locale/message wording/version changes.
- Assumes `chsh` returns status `1` for this failure mode.
- Relies on harness-managed environment isolation (`change_config`); failures there could cause misleading results.

### Study notes
- This test checks both interface contract (error text + exit code) and safety contract (no account DB mutation).
- The `&& exit 1 || { status=$?; }` idiom is intentional: treat unexpected success as immediate test failure.

---

## FILE: `sources/base-system/shadow/tests/chsh/07_chsh_usage_invalid_user/config.txt`

### Purpose
Present but empty; likely a placeholder indicating no per-test extra config is required.

### Important symbols / configuration
- No content.

### Dependencies
- None declared in this file.

### Integration role
Serves as structural metadata file in test directory layout; may be consumed by higher-level tooling expecting `config.txt`.

### Risks / fragility
- If framework requires specific keys in `config.txt`, emptiness could matter; no evidence of that requirement in provided snippet.

### Study notes
- Treat as intentionally empty unless parent test runner docs indicate otherwise.

