# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/25_chpasswd-e_no_shadow_file/chpasswd.test

Source group: `group-007642-160a10ccc4db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/25_chpasswd-e_no_shadow_file/chpasswd.test`

### Purpose
Validates `chpasswd -e` behavior when `/etc/shadow` is absent: password hashes should be written to `/etc/passwd`, while shadow-related files remain unchanged or absent as expected.

### Important symbols / configuration
- `set -e`: abort on first failing command.
- `cd $(dirname $0)`: run relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging + lifecycle:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure.
- Test input to `chpasswd -e`:
  - `nobody:test`
  - `lp:test2`
  (`-e` means encrypted passwords are provided.)

### Dependencies
- Runtime tools: `sh`, `rm`, `test`, `echo`, `chpasswd`.
- Project helper script: `../../../common/compare_file.pl`.
- Expected fixture files:
  - `data/passwd`
  - `config/etc/group`
  - `config/etc/gshadow`

### Integration role
Part of Shadow’s PAM/usertools test suite, specifically a negative/edge filesystem-state case (missing `/etc/shadow`) for `chpasswd`. It checks correct fallback path and guards against unintended edits to group databases.

### Risks / fragile points
- Requires permission to modify `/etc/*` in the test environment; unsafe outside isolated test roots/chroots.
- Assumes fixture users (`nobody`, `lp`) and deterministic passwd/group file formatting.
- `set -e` + pipeline/command behavior can hide intermediate diagnostics if a step fails early.
- `trap ... 0` (EXIT) is shell-dependent style; works in this context but can be less explicit than `trap ... EXIT`.

### Study notes
- This test explicitly models systems without shadow passwords and confirms legacy passwd-field updates.
- It verifies both positive state changes (`/etc/passwd`) and non-changes (`/etc/group`, `/etc/gshadow`) plus shadow absence.
- Useful companion topic: compare with tests where `/etc/shadow` exists to understand expected split between passwd vs shadow updates.

