# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/chpasswd.test

Source group: `group-007650-9c943114975b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/chpasswd.test`

### Purpose
Regression test for `chpasswd` behavior when `/etc/shadow` is missing and input contains at least one invalid passwd entry.  
It verifies:
- `chpasswd` exits with status `1` (failure path),
- expected error text is emitted,
- `/etc/passwd` is still changed to expected state,
- unrelated account databases (`group`, `gshadow`) remain unchanged,
- `/etc/shadow` is not recreated.

### Important symbols / configuration
- `set -e`: abort on unexpected command failures.
- `log_start`, `log_status` from `../../../common/log.sh`: standardized test lifecycle logging.
- `save_config`, `change_config`, `restore_config` from `../../../common/config.sh`: test fixture setup/teardown for `/etc/*` files.
- `trap '... restore_config' 0`: always restores test config, and marks failure unless explicitly cleared.
- Failure capture idiom:
  - `echo ... | chpasswd 2>tmp/chpasswd.err && exit 1 || { status=$?; }`
  - Ensures test fails if `chpasswd` unexpectedly succeeds; otherwise preserves failing exit code.
- Golden-file checks:
  - `diff -au data/chpasswd.err tmp/chpasswd.err`
  - `compare_file.pl` against `data/passwd` and fixture files.

### Dependencies
- Shell environment with root-like file mutation ability for `/etc/passwd`, `/etc/group`, `/etc/gshadow`, `/etc/shadow`.
- Test harness scripts under `../../../common/`.
- `chpasswd` binary under test.
- Perl helper `../../../common/compare_file.pl`.
- Fixture files: `data/chpasswd.err`, `data/passwd`, `config/etc/group`, `config/etc/gshadow`.

### Integration role
Part of Shadow’s PAM usertools test suite; specifically validates non-shadow fallback/update semantics and error handling for mixed-validity input.  
This test guards against regressions where failure handling might incorrectly roll back or skip passwd updates when `/etc/shadow` is absent.

### Risks / fragility
- Exact stderr diff is brittle across localization, message wording, or minor formatting changes.
- Depends on deterministic fixture content and account ordering in `/etc/passwd`.
- Modifies real `/etc/*` paths in test context; relies heavily on harness isolation correctness.
- `set -e` + pipeline/error-capture pattern is subtle; refactors could accidentally change control flow.

### Study notes
- This case is intentionally a partial-failure scenario: it expects both an error status and a specific final passwd state.
- The test documents a key contract: `chpasswd` may apply some changes even when overall result is failure.
- Trap clearing (`trap '' 0`) after explicit success is important to avoid false failure logging on normal exit.

