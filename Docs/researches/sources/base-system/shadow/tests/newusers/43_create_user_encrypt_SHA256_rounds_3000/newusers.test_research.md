# Research: sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000/newusers.test

Source group: `group-006762-2d2018abd20f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000/config.txt`

- **Purpose**: Placeholder per-test config file; currently empty.
- **Important symbols/configuration**: None defined in this file.
- **Dependencies**: Indirect only. Test harness likely reads `config.txt` conventionally, but this specific file contributes no overrides.
- **Integration role**: Signals that this test case has no local config customizations beyond shared `../../common/config.sh` behavior.
- **Risks**: Empty file can hide missing intended overrides if maintainers assume values are set here.
- **Study notes**: Verify in common harness code whether empty `config.txt` is expected or accidental.

## `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000/newusers.test`

- **Purpose**: End-to-end regression test ensuring `newusers` supports SHA256 password hashing with an explicit rounds value (`-s 3000`) and writes expected account databases.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `log_start`, `log_status`: structured test logging from `../../common/log.sh`.
  - `save_config` / `change_config` / `restore_config`: environment and system-file setup/teardown from `../../common/config.sh`.
  - `trap '... restore_config' 0`: cleanup on script exit; marks failure unless overwritten.
  - Core command under test: `newusers -c SHA256 -s 3000 data/newusers.list`.
  - Rounds validation: `sed` extracts `rounds` from `foo` entry in `/etc/shadow` using SHA256 prefix `$5$`.
- **Dependencies**:
  - Shared test helpers: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Input/expected fixtures: `data/newusers.list`, `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`.
  - System utilities: `newusers`, `sed`, `grep`.
- **Integration role**: Part of Shadow’s `newusers` test matrix, specifically the SHA256+custom-rounds case (`43_...`). It validates both crypt format details and full file-level side effects.
- **Risks**:
  - Hard-coded target user `foo` assumes fixture stability; fixture drift can break parser check.
  - Exact-file comparisons can be brittle if unrelated default fields/order change across environments.
  - Test touches `/etc/{passwd,group,shadow,gshadow}` via harness; isolation correctness is critical.
- **Study notes**:
  - The test checks algorithm/rounds indirectly via `/etc/shadow` string pattern (`$5$rounds=3000$`), not by invoking a crypto API directly.
  - Success path neutralizes failure trap (`trap '' 0`) only after explicit `restore_config`, reducing cleanup leakage risk.

