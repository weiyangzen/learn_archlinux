# Research: sources/base-system/shadow/tests/grouptools/groupmod/35_groupmod_set_password_group_without_shadow_pwd_no_gshadow_group/groupmod.test

Source group: `group-006289-3b89e48cf677`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.../35_groupmod_set_password_group_without_shadow_pwd_no_gshadow_group/config.txt`
- **Purpose**: Minimal fixture declaration for the test scenario: a single group `foo` with `GID 1000`.
- **Important symbols/config**: `foo` and `1000` are the only explicit inputs shown; this anchors the target group for `groupmod -p`.
- **Dependencies**: Consumed by the shared test harness (`change_config`/`save_config` flow from common scripts), not directly executable.
- **Integration role**: Establishes initial account database state before running `groupmod.test` in the “no gshadow file” scenario.
- **Risks**: Very sparse fixture can hide assumptions handled elsewhere (e.g., how `/etc/group` and `/etc/gshadow` are synthesized).
- **Study notes**: To fully understand expected mutations, inspect sibling `data/*` and `config/etc/*` fixtures referenced by the test script.

## FILE: `.../35_groupmod_set_password_group_without_shadow_pwd_no_gshadow_group/groupmod.test`
- **Purpose**: End-to-end regression test that verifies `groupmod -p` can set a group password when gshadow support/state is absent in this scenario.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `save_config`, `change_config`, `restore_config`: fixture lifecycle from `../../../common/config.sh`.
  - `trap '...FAILURE...restore_config' 0`: default failure-path cleanup/logging; cleared at end on success.
  - Core action: `groupmod -p foopassw foo`.
  - Verification: `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected files.
- **Dependencies**:
  - Shell runtime (`/bin/sh`), `groupmod` binary from shadow suite.
  - Shared helpers: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - Expected fixture files under local `config/` and `data/`.
- **Integration role**: Part of shadow’s grouptools test matrix; validates cross-file consistency after group password mutation, not just `/etc/group`.
- **Risks**:
  - Environment-coupled: writes/compares real `/etc/*` paths inside test harness context.
  - `-p` password semantics are sensitive (typically pre-encrypted input in many tools); test hardcodes `foopassw`, so behavior is implementation-specific.
  - Broad file comparisons can fail from unrelated fixture drift.
- **Study notes**:
  - Confirm expected post-state in `data/group` to see exactly how password is encoded/stored.
  - Review `common/config.sh` for how “no gshadow file” is emulated and isolated.


