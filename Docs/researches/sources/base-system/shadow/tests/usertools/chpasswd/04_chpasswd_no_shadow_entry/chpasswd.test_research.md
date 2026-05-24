# Research: sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/chpasswd.test

Source group: `group-007691-07f3d3f7dd05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/chpasswd.test`

### Purpose
This shell test validates `chpasswd` behavior when target users have no shadow entries. It expects password updates to occur in `/etc/passwd` while `/etc/shadow` remains as defined by test fixtures, and verifies no unrelated account database changes.

### Important symbols / configuration
- `set -e`: aborts on first failing command.
- `cd $(dirname $0)`: runs relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging and lifecycle:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` ensures cleanup on exit/failure.
- Input under test:
  - `echo 'nobody:test\nlp:test2' | chpasswd`
- Assertions via `../../../common/compare_file.pl` against:
  - `/etc/passwd` vs `data/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `data/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`

### Dependencies
- Runtime tools: `sh`, `chpasswd`, `echo`, filesystem access to `/etc/*`.
- Test framework pieces from `common/` scripts and `compare_file.pl`.
- Fixture files in `data/` and `config/etc/`.

### Integration role
Part of the Shadow `chpasswd` usertools test suite; this case targets a specific edge condition (“no shadow entry”). It helps guard expected account-database mutation scope across passwd/group/shadow/gshadow files.

### Risks / caveats
- Inline FIXME documents behavior divergence:
  - PAM builds may create shadow entries when `/etc/shadow` exists.
  - non-PAM builds may only update `/etc/passwd`.
- Because expected files are strict, environment/build differences (PAM vs non-PAM) can cause intended cross-variant failures.
- Test assumes controlled writable `/etc` via harness config swapping; unsafe outside isolated test environment.

### Study notes
- Key behavioral contract here is not only password change success, but *which file* gets modified.
- The test is cleanup-safe due to trap + restore flow; useful pattern for system-file mutation tests.
- To understand expected outcomes fully, inspect fixture deltas in `data/passwd` and `data/shadow` and how `change_config` stages `/etc`.

