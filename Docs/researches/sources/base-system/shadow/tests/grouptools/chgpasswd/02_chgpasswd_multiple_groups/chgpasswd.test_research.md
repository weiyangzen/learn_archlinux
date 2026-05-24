# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/02_chgpasswd_multiple_groups/chgpasswd.test

Source group: `group-005659-8e98ecd9b0e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/02_chgpasswd_multiple_groups/chgpasswd.test`

**Purpose**
- Regression/integration test verifying `chgpasswd` can update passwords for multiple groups in one invocation (`nogroup`, `disk`).
- Confirms end-state consistency across passwd/group/shadow/gshadow database files after the operation.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- `save_config` / `change_config` / `restore_config`: test harness lifecycle to snapshot, switch into fixture state, and restore system files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: fail-safe cleanup + failure logging on script exit.
- Input payload to `chgpasswd`:
  - `nogroup:test`
  - `disk:test2`
- Validation compares:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

**Dependencies**
- Common harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- External tools: `chgpasswd`, `compare_file.pl`.
- Writable/auth test environment with controlled `/etc/*` files.

**Integration role**
- Part of `shadow` grouptools test suite; specifically covers multi-record processing path in `chgpasswd`.
- Ensures group password changes propagate correctly without unintended modifications to other account databases.

**Risks / edge cases**
- Uses real `/etc/*` paths; unsafe outside isolated test environment (container/chroot/CI sandbox).
- Assumes fixture users/groups (`nogroup`, `disk`) exist in prepared config.
- Duplicate “Check the group file...” message for gshadow check can reduce log clarity.
- `trap ... 0` (EXIT) works in many `/bin/sh` implementations but can be portability-sensitive on strict shells.

**Study notes**
- Good example of fixture-driven golden-file verification in low-level account tooling.
- Multi-line stdin format to `chgpasswd` is central: one `group:password` per line.
- Cleanup discipline is explicit: success path disables trap after manual `restore_config`, preventing double-restore.

