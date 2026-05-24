# Research: sources/base-system/shadow/tests/subids/60_newusers_no_subgid/newusers.test

Source group: `group-007214-8caf4f560350`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config.txt`
- **Purpose**: Empty in provided snapshot; likely a placeholder for per-test configuration overrides in this test directory.
- **Important symbols/configuration**: None defined.
- **Dependencies**: None directly; any effect would come from test harness logic that may read this file.
- **Integration role**: Presence may be structural (convention-driven) so the test folder matches the shadow test suite layout.
- **Risks**: If the harness expects values here, an empty file could silently rely on defaults, which may hide environment-sensitive behavior.
- **Study notes**: Verify in `tests/common/config.sh` (or related runner) whether `config.txt` is parsed and what defaults apply when empty.

### `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/newusers.test`
- **Purpose**: Regression/behavior test ensuring `newusers` still creates subordinate UIDs (`/etc/subuid`) when `/etc/subgid` is absent.
- **Important symbols/configuration**:
  - `set -e`: abort on command failure.
  - `log_start`, `log_status`: test lifecycle logging.
  - `save_config`, `change_config`, `restore_config`: environment snapshot/mutation/rollback hooks.
  - `trap ... 0`: marks failure unless explicitly cleared at success path.
- **Dependencies**:
  - Shell includes: `../../common/config.sh`, `../../common/log.sh`.
  - Comparator: `../../common/compare_file.pl`.
  - Input fixture: `data/newusers.list`.
  - Expected outputs: `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`, `data/subuid`.
  - System files touched: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subuid`, `/etc/subgid`.
  - External command under test: `newusers`.
- **Integration role**: Part of `tests/subids` coverage validating subordinate-ID behavior in edge conditions (missing `/etc/subgid`), while also asserting core account DB consistency.
- **Risks**:
  - High coupling to mutable `/etc/*` state; correctness depends on robust `save_config/restore_config`.
  - Root/system-level side effects make isolation critical.
  - Assumes deterministic `newusers` output matching fixtures exactly.
- **Study notes**:
  - Confirm whether policy is “create only `/etc/subuid` and not `/etc/subgid`” vs “do not recreate missing `/etc/subgid`”.
  - Check how `change_config` configures subordinate ID ranges; behavior likely defined outside this file.
  - The failure trap pattern is sound: default failure status, then explicit success + trap clear at end.

