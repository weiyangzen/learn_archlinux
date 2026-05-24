# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/01_chgpasswd_invalid_group/chgpasswd.test

Source group: `group-005656-60e0f265dbdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/01_chgpasswd_invalid_group/chgpasswd.test`

### Purpose
Validates `chgpasswd` failure behavior when at least one target group does not exist (`foooo`). It asserts both:
1. Command exits with status `1`.
2. No account database files are modified (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`).

### Important symbols / configuration
- `set -e`: script aborts on unexpected non-zero statuses, with explicit exception around `chgpasswd`.
- `log_start`, `log_status`: lifecycle logging from `../../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: test environment snapshot/sandbox hooks from `../../../common/config.sh`.
- `trap '... restore_config' 0`: always restores config and marks failure unless explicitly cleared at end.
- Input payload:
  - valid groups: `nogroup`, `disk`
  - invalid group: `foooo`
- Golden stderr comparison:
  - expected: `data/chgpasswd.err`
  - actual: `tmp/chgpasswd.err`
  - checked via `diff -au`.

### Dependencies
- Shell helpers: `common/config.sh`, `common/log.sh`.
- External binaries/tools: `chgpasswd`, `diff`, `cat`, `test`, `rm`.
- Perl verifier: `../../../common/compare_file.pl`.
- Baseline config tree under `config/etc/*`.

### Integration role
Part of Shadow’s grouptools test suite; this case enforces transactional/error semantics for `chgpasswd` in mixed-validity batches. It complements positive-path tests by confirming failure on invalid group and guarding against partial writes.

### Risks / fragility
- Hardcoded group names (`nogroup`, `disk`) assume fixture-populated test config; portability depends on `change_config`.
- Exact stderr diff can break on localization/version wording changes.
- `trap` on exit code `0` is used as “EXIT”; behavior is POSIX-sh compatible but subtle for readers.

### Study notes
- Key pattern: temporarily disable `set -e` failure by wrapping command in `&& exit 1 || { status=$?; }` to capture expected non-zero exit.
- Strong invariant: after failed batch update, all auth/account files must byte-compare with saved baselines.
- Useful template for other negative tests: capture stderr, assert status, assert zero state drift, then clear trap on success.

