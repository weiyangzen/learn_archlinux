# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/12_chpasswd_usage-s_invalid/chpasswd.test

Source group: `group-007594-4c13f81dc31b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/12_chpasswd_usage-s_invalid/chpasswd.test`

### Purpose
Negative PAM/usertools test for `chpasswd`: verifies invalid `--sha-rounds` argument handling (`12foo`) when combined with `-c SHA512`.

### Important symbols / configuration
- `set -e`: aborts on unexpected command failure.
- `log_start`, `log_status`: test lifecycle logging from shared helpers.
- `save_config` / `change_config` / `restore_config`: snapshot and restore account DB state.
- `trap '...FAILURE...restore_config' 0`: default exit trap ensures cleanup and failure logging unless cleared.
- Core command under test:  
  `echo 'nobody:test' | chpasswd --sha-rounds 12foo -c SHA512`
- Expected behavior:
  - command must fail (script forces failure if it succeeds),
  - exit status must be `2`,
  - stderr usage text must match golden file `data/usage.out`.

### Dependencies
- Shared test infra:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- Runtime command: `chpasswd`
- Fixture/output files: `tmp/usage.out`, `data/usage.out`, `config/etc/{passwd,group,shadow,gshadow}`.

### Integration role
Acts as an argument-validation regression guard in shadow’s `chpasswd-PAM` test suite: confirms invalid rounds syntax is rejected cleanly, with stable diagnostics, and without mutating system account/group files.

### Risks / fragility
- Exact stderr `diff` is brittle to wording/format changes in usage output.
- Hardcoded expected exit code `2` couples test to current CLI error-code contract.
- Relies on environment where test harness safely redirects `/etc/*` handling through its config mechanism.

### Study notes
- Pattern used for negative tests: run command with `&& exit 1 || { status=$?; }` to capture non-zero status under `set -e`.
- Final file comparisons are the key “no side effects” assertion.

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/12_chpasswd_usage-s_invalid/config.txt`

### Purpose
Human-readable fixture description for account/group topology used by this test case directory.

### Important symbols / configuration
- Comments document known plaintext test passwords (testsuite password omitted).
- Declares user/group membership/admin edge cases for `foo`, including asymmetric presence across:
  - `/etc/group` only,
  - `/etc/gshadow` only,
  - both files.

### Dependencies
- Consumed indirectly by the shared test configuration tooling (`config.sh` workflow) for building expected account DB fixtures.

### Integration role
Provides context and intended fixture semantics so test data in `config/etc/*` can model realistic and corner-case group/gshadow states while running `chpasswd` validation tests.

### Risks / fragility
- It is descriptive text; drift can occur if underlying fixture files change without updating comments.
- Password comments are informational and may mislead if no longer aligned with actual hashes/fixtures.

### Study notes
- Useful for understanding why post-test integrity checks compare all four DB files (`passwd`, `group`, `shadow`, `gshadow`) even though this test targets CLI parsing.

