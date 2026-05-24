# Research: sources/base-system/shadow/tests/cktools/pwck/27_pwck_usage_3_files/config.txt

Source group: `group-005010-8b5119383e45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/27_pwck_usage_3_files/config.txt`

### Purpose
Placeholder config artifact for this test case; currently empty.

### Important Symbols / Configuration
No content, variables, or directives present.

### Dependencies
None directly in this file.

### Integration Role
Likely exists to satisfy test directory structure conventions used by neighboring tests/tools, but contributes no runtime behavior as-is.

### Risks
- Easy to misread as missing data vs intentionally empty.
- If harness expects non-empty config in future, silent breakage risk until runtime.

### Study Notes
Treat as structural metadata unless other harness code explicitly reads `config.txt` for this case.

---

## `sources/base-system/shadow/tests/cktools/pwck/27_pwck_usage_3_files/pwck.test`

### Purpose
Regression/behavior test asserting `pwck` usage handling when invoked with **three file arguments** (`data/passwd data/shadow data/foo`):  
- must fail with exit code `1`,  
- must emit expected error/usage text,  
- must not mutate account database files.

### Important Symbols / Configuration
- `set -e`: abort on unexpected command failure.
- `save_config` / `change_config` / `restore_config`: test fixture lifecycle from shared helpers.
- `trap 'log_status ...; restore_config' 0`: guarantees cleanup + failure status on premature exit.
- `pwck ... 2>tmp/pwck.err && exit 1 || { status=$?; }`: captures non-zero status while forcing failure if command unexpectedly succeeds.
- `diff -au data/pwck.err tmp/pwck.err`: strict stderr golden-file check.
- `compare_file.pl ... /etc/{passwd,group,shadow,gshadow}`: verifies no side effects on system account files.
- `rm -f /etc/passwd.lock`: cleanup of lock artifact potentially created by `pwck`.

### Dependencies
- Shell environment (`/bin/sh`).
- Shared scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- Test fixtures:
  - `data/passwd`, `data/shadow`, `data/foo`, `data/pwck.err`
  - `config/etc/*` baseline files.
- `pwck` binary in PATH.

### Integration Role
Part of `shadow` cktools/pwck test suite validating CLI argument contract and immutability guarantees during invalid invocation. It hardens behavior around misuse paths, not normal account consistency checking.

### Risks
- Brittle stderr matching (`diff` exactness) can fail on minor wording/localization/version changes.
- Touches real `/etc/*` paths; requires controlled test environment/isolation.
- Exit-code assumption fixed to `1`; upstream semantic change would break test even if behavior is acceptable.
- Lock-file cleanup targets only `/etc/passwd.lock`; other lock artifacts would be unnoticed.

### Study Notes
- The `&& exit 1 || { status=$?; }` idiom is the key logic: success is treated as test failure, error path captures expected status.
- File integrity checks after invocation are as important as message/status assertions; this test validates “fail safely without writes.”

