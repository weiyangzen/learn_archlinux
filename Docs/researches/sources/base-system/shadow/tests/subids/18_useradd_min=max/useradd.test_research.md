# Research: sources/base-system/shadow/tests/subids/18_useradd_min=max/useradd.test

Source group: `group-007046-c126bf8f1ba7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/18_useradd_min=max/config.txt`

- **Purpose**: This file is empty in this work item (`0` bytes), so it contributes no runtime behavior by itself.
- **Important symbols/configuration**: None present.
- **Dependencies**: None directly observable from this file.
- **Integration role**: No direct reference to `config.txt` was found in the local test helpers/scripts inspected for this case; behavior is driven by `useradd.test` plus `config/` and `data/` fixtures.
- **Risks**: Easy to assume this file is meaningful metadata when it currently carries no content.
- **Study notes**: Treat as a placeholder unless the higher-level harness (outside provided files) documents a use for empty `config.txt` markers.

## FILE: `sources/base-system/shadow/tests/subids/18_useradd_min=max/useradd.test`

- **Purpose**: End-to-end regression test for Shadow `useradd` subordinate ID allocation when `SUB_UID_MIN=SUB_UID_MAX` and `SUB_GID_MIN=SUB_GID_MAX` (single-value range), asserting exactly one `subuid` and one `subgid` entry are created.
- **Important symbols/configuration**:
  - `set -e`: fail fast on any command error.
  - `cd $(dirname $0)`: makes relative fixture/helper paths stable.
  - `. ../../common/config.sh`: imports `save_config`, `change_config`, `restore_config` to snapshot/replace system files from local `config/`.
  - `. ../../common/log.sh`: imports `log_start`/`log_status`.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup/logging on script exit.
  - `useradd foo`: action under test.
  - Validation:
    - `../../common/compare_file.pl` for `passwd/group/shadow/gshadow` (supports dynamic tokens like `@TODAY@` in expected shadow data).
    - `diff -au` for `/etc/subuid` and `/etc/subgid`.
- **Dependencies**:
  - External tools: `useradd`, `diff`, Perl runtime for `compare_file.pl`.
  - Test fixtures:
    - `config/etc/login.defs` sets `SUB_UID_MIN/MAX` and `SUB_GID_MIN/MAX` to `100000` with count `1`.
    - `config/etc/subuid` and `config/etc/subgid` start empty.
    - `data/subuid` and `data/subgid` expect `foo:100000:1`.
- **Integration role**:
  - Part of the `tests/subids` suite covering subordinate-ID edge cases.
  - Uses the shared test harness pattern: stage config into live `/etc`, run command, assert exact file outcomes, restore baseline.
- **Risks**:
  - Touches real `/etc/*` paths; requires isolated test environment/root privileges.
  - `trap ... 0` covers normal shell exit paths, but forced termination can still leave mutated system state.
  - Strict whole-file comparisons can be brittle if unrelated defaults/environment differ from fixture assumptions.
- **Study notes**:
  - This test verifies more than subids: it also checks `passwd/group/shadow/gshadow` side effects for the created user/group (`foo`), including default shell/home behavior from `config/etc/default/useradd`.
  - Good reference case for understanding how this suite encodes boundary conditions via fixture `login.defs` values rather than CLI flags.

