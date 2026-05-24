# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/26_chgpasswd_no_gshadow_file_invalid_group/chgpasswd.test

Source group: `group-005728-970a6cc85780`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/26_chgpasswd_no_gshadow_file_invalid_group/chgpasswd.test`

### Purpose
Regression-style shell test for `chgpasswd -e` behavior when `/etc/gshadow` is missing. It verifies group password updates still apply to `/etc/group` and that no unexpected `gshadow` file is recreated.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- `log_start`, `log_status`: test lifecycle logging from `../../../common/log.sh`.
- `save_config` / `restore_config` / `change_config`: fixture setup/teardown from `../../../common/config.sh`.
- `trap '... restore_config' 0`: ensures cleanup on exit; later cleared on success.
- Test input piped to `chgpasswd -e`:
  - `nogroup:test`
  - `lp:test2`
- File checks via `../../../common/compare_file.pl` against expected fixtures:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `data/group`
  - `/etc/shadow` vs `config/etc/shadow`
- Explicit assertion: `test ! -f /etc/gshadow`.

### Dependencies
- Shell environment with permissions to modify `/etc/*` in test context.
- Shared harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- `chgpasswd` binary under test.

### Integration role
Part of shadow “grouptools/chgpasswd” test suite; this case targets missing-`gshadow` handling and invalid/mixed group update path robustness. It complements other chgpasswd scenarios by validating fallback behavior to `/etc/group` only.

### Risks / edge considerations
- Test title mentions “invalid group,” but the shown input uses `nogroup` and `lp`; ambiguity depends on fixture contents.
- Hard dependency on exact fixture state; brittle if baseline files or group entries change.
- Uses real `/etc` paths, so isolation/sandboxing is critical to avoid host contamination.

### Study notes
- Good example of fixture-driven system file mutation tests with strict post-state comparisons.
- Cleanup pattern (`trap` + explicit `restore_config`) is central; verify similar tests consistently clear traps on success.
- The key expected behavior here: no `/etc/gshadow` recreation and no side effects on passwd/shadow files.

