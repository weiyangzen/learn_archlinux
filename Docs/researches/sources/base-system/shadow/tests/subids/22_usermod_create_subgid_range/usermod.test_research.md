# Research: sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/usermod.test

Source group: `group-007062-7f93f85a6fea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/config.txt`

### Purpose
Defines the group-membership fixture for user `foo` used by this subid/usermod test scenario. It documents mixed membership/admin states and deliberate `/etc/group` vs `/etc/gshadow` asymmetries.

### Important symbols / configuration
- `user foo, in group users (only in /etc/group)`
- `user foo, in group tty (only in /etc/gshadow)`
- `user foo, in group floppy`
- `user foo, admin of group disk`
- `user foo, admin and member of group fax`
- `user foo, admin and member of group cdrom (only in /etc/gshadow)`

These lines encode edge-case identity/group topology before running `usermod -w`.

### Dependencies
- Consumed indirectly by test setup tooling (`change_config`/fixture generation from `../../common/config.sh` flow).
- Depends on shadow test harness conventions for translating this text fixture into concrete `/etc/group` and `/etc/gshadow` state.

### Integration role
Provides preconditions ensuring subgid range creation is validated in presence of nontrivial group/admin relationships, helping catch regressions where usermod operations might unexpectedly alter group metadata.

### Risks
- If fixture-to-system-file conversion logic changes, this declarative config may no longer match actual test state.
- “only in /etc/group` / `only in /etc/gshadow`” cases are fragile and can fail from unrelated sync/normalization behavior.

### Study notes
- This file is scenario data, not executable logic.
- Worth pairing with expected `config/etc/group` and `config/etc/gshadow` outputs for full mapping of each line to concrete file entries.

---

## `sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/usermod.test`

### Purpose
End-to-end test asserting `usermod -w` can create a subgid range for `foo` without altering unrelated account/group files unexpectedly.

### Important symbols / configuration
- `set -e`: hard fail on command errors.
- Harness imports:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure
  - `change_config` to apply fixture state
- Core action:
  - `usermod -w 100000-100500 foo`
- Assertions via `../../common/compare_file.pl`:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`
  - `data/subgid` vs `/etc/subgid` (expected change target)
  - `config/etc/subuid` vs `/etc/subuid` (expected unchanged)
- Success path:
  - `log_status "$0" "SUCCESS"`
  - `restore_config`
  - `trap '' 0`

### Dependencies
- External command: `usermod` with `-w` support.
- Common test harness scripts (`config.sh`, `log.sh`, `compare_file.pl`).
- Fixture directories/files under `config/` and `data/`.

### Integration role
Acts as a regression guard in shadow’s subids test suite: verifies subgid allocation creation behavior and file-level side effects across identity databases.

### Risks
- Environment sensitivity: requires controlled writable `/etc/*` test sandbox from harness.
- Brittle comparisons: exact-file diff checks may fail on harmless formatting/order changes.
- Silent semantic drift if expected files aren’t updated when `usermod` behavior legitimately evolves.

### Study notes
- The test intentionally checks both changed (`/etc/subgid`) and unchanged (`/etc/subuid`, core account files) artifacts.
- Trap-based restore pattern is key for safe destructive system-file tests and is reused across shadow test scripts.

