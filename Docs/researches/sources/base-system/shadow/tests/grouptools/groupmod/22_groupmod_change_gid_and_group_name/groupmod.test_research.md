# Research: sources/base-system/shadow/tests/grouptools/groupmod/22_groupmod_change_gid_and_group_name/groupmod.test

Source group: `group-006244-43b4b07da99c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/22_groupmod_change_gid_and_group_name/groupmod.test`

### Purpose
End-to-end regression test for `groupmod` verifying a combined operation: changing both an existing group’s GID and name in one command (`-g 1001 -n foo2 foo`), while ensuring unrelated account databases remain consistent.

### Important Symbols / Configuration
- `set -e`: hard-fail on first command error.
- `. ../../../common/config.sh`: provides test fixture lifecycle helpers:
  - `save_config`
  - `change_config`
  - `restore_config`
- `. ../../../common/log.sh`: logging helpers:
  - `log_start`
  - `log_status`
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: cleanup + failure logging on any non-success exit path.
- Main mutation under test:
  - `groupmod -g 1001 -n foo2 foo`
- Verification:
  - `compare_file.pl` compares expected fixture files vs system files:
    - `config/etc/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- Runtime tools: `groupmod`, POSIX `sh`, `echo`, `dirname`.
- Test harness scripts: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
- Fixture data directories: `config/etc/*`, `data/*`.
- Requires environment where `/etc/{passwd,group,shadow,gshadow}` are safely redirected/mocked by harness (`change_config`), not a real host mutation context.

### Integration Role
Part of shadow suite’s `grouptools/groupmod` coverage; specifically validates multi-attribute group updates and file-level side effects. It checks:
- `group` and `gshadow` are updated as expected.
- `passwd` and `shadow` stay unchanged for this scenario.
This helps guard against regressions in group database rewrite logic and unintended cross-file modifications.

### Risks / Edge Cases
- Test assumes pre-existing group `foo` and target availability (`foo2`, GID `1001`) in fixture state.
- If harness isolation fails, test could interact with real `/etc/*` files (high impact).
- `trap ... 0` pattern relies on explicit `trap '' 0` at success; missing that would mislabel success as failure.
- No explicit checks for diagnostic output/messages, only final file states.

### Study Notes
- Useful pattern: mutate once, then verify all relevant account databases, including ones expected to remain unchanged.
- The split between `config/etc/*` and `data/*` suggests expected outputs differ by file ownership in fixture generation workflow.
- This test is state-based, not behavior-message based; good for deterministic regression but less coverage of CLI UX/error semantics.

