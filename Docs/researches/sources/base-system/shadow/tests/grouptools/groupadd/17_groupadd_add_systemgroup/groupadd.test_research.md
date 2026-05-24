# Research: sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/groupadd.test

Source group: `group-006074-969df3ddd997`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config.txt`

### Purpose
Test fixture notes describing the initial account state for this test scenario.

### Important Symbols / Configuration
- Comments indicate test passwords exist for:
  - `root` (`rootF00barbaz`)
  - `myuser` (`myuserF00barbaz`)
- Declares baseline relation: `user foo, in group users`.

### Dependencies
- Consumed indirectly by the test harness/config setup (not executable itself).
- Relies on surrounding `config/` and `data/` fixture layout used by `groupadd.test`.

### Integration Role
Provides human-readable baseline assumptions for identity/group state before `groupadd --system foo` is executed.

### Risks
- If fixture comments drift from actual fixture files, debugging can be misleading.
- Password comments are sensitive-style data patterns (even if test-only), so accidental reuse outside test contexts is risky.

### Study Notes
- Treat this file as scenario documentation, not authoritative enforcement.
- Verify actual expected state from `config/etc/*` and `data/*` files, which are what comparisons enforce.

---

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/groupadd.test`

### Purpose
End-to-end test that validates `groupadd --system foo` behavior under a specific login.defs policy (`GID_MIN=1000`, `SYS_GID_MIN=500` per log message).

### Important Symbols / Configuration
- `set -e`: abort on first failing command.
- `cd $(dirname $0)`: run relative to test directory.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `groupadd --system foo`
- Assertions via `compare_file.pl`:
  - `config/etc/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- Shadow test harness common scripts and Perl comparator.
- System tools/files: `groupadd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Expected fixture files under `config/` and `data/`.

### Integration Role
Acts as a regression test in the shadow `grouptools/groupadd` suite, confirming system-group creation updates group databases correctly without unintended passwd/shadow changes.

### Risks
- Test mutates live `/etc/*` state; safety depends on harness isolation and reliable `restore_config`.
- Trap on exit status `0` is repurposed for cleanup/failure logging; correctness depends on explicit success path resetting trap.
- Hardcoded expectations can fail when distro defaults or `login.defs` behavior differs.

### Study Notes
- Key validation intent: system group allocation path (SYS_GID range) and file-level side effects.
- Compare files reveal exact expected mutations; inspect `data/group` and `data/gshadow` for precise postconditions.

