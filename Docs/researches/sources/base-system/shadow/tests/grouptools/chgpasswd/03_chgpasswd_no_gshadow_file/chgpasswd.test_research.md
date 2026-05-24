# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/03_chgpasswd_no_gshadow_file/chgpasswd.test

Source group: `group-005662-db01b7b58460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/chgpasswd/03_chgpasswd_no_gshadow_file/chgpasswd.test`

### Purpose
Validates `chgpasswd` behavior when `/etc/gshadow` is missing: group password updates should still be applied (to `/etc/group`) without recreating `gshadow` or mutating unrelated account files.

### Important symbols / configuration
- `set -e`: hard-fail on first command error.
- `. ../../../common/config.sh`:
  - `save_config`, `change_config`, `restore_config` manage isolated test fixture state for `/etc/*`.
- `. ../../../common/log.sh`:
  - `log_start`, `log_status` for harness-visible lifecycle reporting.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`:
  - Ensures cleanup + failure log on abnormal exit; later disabled via `trap '' 0` on success path.
- Input to `chgpasswd`:
  - `nogroup:test`
  - `disk:test2`
  - Confirms multi-line batch update path.
- Validation checks:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `compare_file.pl config/etc/shadow /etc/shadow`
  - `test ! -f /etc/gshadow`

### Dependencies
- Runtime tools: `rm`, `test`, shell builtins, `chgpasswd`.
- Test harness shared scripts: `common/config.sh`, `common/log.sh`.
- Comparator: `../../../common/compare_file.pl`.
- Fixture files: `config/etc/passwd`, `config/etc/shadow`, `data/group`.

### Integration role
This is a regression/behavioral test in `shadow` group tools suite, specifically a negative-environment scenario (`no gshadow`). It guards fallback logic and file-touch boundaries:
- `/etc/group` should change as expected.
- `/etc/passwd` and `/etc/shadow` should remain unchanged.
- `/etc/gshadow` must remain absent.

### Risks / edge considerations
- Requires permission to manipulate `/etc/*`; brittle outside controlled test environment.
- `set -e` means any transient harness issue (pathing, missing fixtures, absent `chgpasswd`) aborts early.
- Assumes deterministic hash/content expectations in fixture `data/group`; upstream format changes can break test.
- Uses fixed group names (`nogroup`, `disk`), so fixture mismatch can produce false failures.

### Study notes
- This test documents intended fallback semantics: `chgpasswd` should not implicitly recreate `gshadow`.
- Good reference for identifying file ownership boundaries in group-password operations.
- Useful companion when reviewing code paths that branch on `gshadow` presence (`/etc/group` vs `/etc/gshadow` update flow).

