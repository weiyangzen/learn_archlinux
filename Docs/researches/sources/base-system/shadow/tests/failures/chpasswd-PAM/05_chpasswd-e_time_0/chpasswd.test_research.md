# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/05_chpasswd-e_time_0/chpasswd.test

Source group: `group-005214-708fd03b616c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/05_chpasswd-e_time_0/chpasswd.test`

**Purpose**
- Regression/failure test for `chpasswd -e` under a simulated “time not set” condition.
- Verifies password updates do not corrupt related account databases and that aging behavior matches expected snapshot (`data/shadow`).

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `log_start`, `log_status`: test lifecycle logging from shared harness.
- `save_config` / `change_config` / `restore_config`: test fixture setup/teardown from `../../../common/config.sh`.
- `trap '... restore_config' 0`: ensures cleanup and failure logging on exit.
- `LD_PRELOAD=../../../common/time_0.so chpasswd -e`: injects a time shim so time appears as zero/unset.
- Comparison checks:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shell + core utils.
- Shadow tool: `chpasswd`.
- Shared test helpers: `config.sh`, `log.sh`, `compare_file.pl`, `time_0.so`.
- Expected fixture files under `config/` and `data/`.

**Integration role**
- Part of `shadow/tests/failures/chpasswd-PAM/...`; specifically targets a PAM-related failure/regression path when system time is effectively unavailable.
- Uses repository-wide common test harness conventions for setup, logging, and deterministic file comparisons.

**Risks / fragility**
- Requires `LD_PRELOAD` to function; constrained environments may block it.
- Hard dependency on exact `/etc/*` content after `change_config`; any fixture drift breaks test.
- `2>/dev/null` suppresses `chpasswd` stderr, reducing debugging visibility on failures.

**Study notes**
- The test’s key assertion is encoded indirectly via full-file snapshots, especially `data/shadow`.
- Useful follow-up: inspect `time_0.so` behavior and `data/shadow` expected semantics to confirm what “disables aging” means concretely.

---

## FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/05_chpasswd-e_time_0/config.txt`

**Purpose**
- Documents required preconditions for test environment users.

**Important symbols / configuration**
- Declares expected existing accounts:
  - `foo` (UID 1000)
  - `foo2` (UID 1001)

**Dependencies**
- Consumed by surrounding test infra/process (not directly sourced by `chpasswd.test` in the shown snippet).

**Integration role**
- Acts as scenario metadata for fixture provisioning/validation in this failure test directory.

**Risks / fragility**
- If environment account state diverges from this declaration, setup or comparisons may fail non-obviously.

**Study notes**
- Keep aligned with `change_config` behavior and fixture files; stale precondition docs can mislead debugging.

