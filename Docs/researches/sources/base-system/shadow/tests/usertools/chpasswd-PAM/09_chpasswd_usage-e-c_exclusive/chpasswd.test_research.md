# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/09_chpasswd_usage-e-c_exclusive/chpasswd.test

Source group: `group-007586-200758b85dcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/09_chpasswd_usage-e-c_exclusive/chpasswd.test`

- **Purpose**
  - Validates `chpasswd` rejects mutually exclusive options `-e` (input already encrypted) and `-c` (choose hashing method) when passed together.
  - Confirms failure behavior is correct and non-destructive.

- **Important symbols / configuration**
  - `set -e`: fail-fast for unexpected command errors.
  - `log_start`, `log_status`: test lifecycle logging from `common/log.sh`.
  - `save_config`, `change_config`, `restore_config`: fixture isolation from `common/config.sh`.
  - `trap '... restore_config' 0`: ensures cleanup/logging on exit.
  - Core assertion path:
    - `echo 'nobody:test' | chpasswd -c SHA512 -e ...`
    - expects command to fail, captures `$status`, asserts `status == 2`.
    - diffs stderr against golden file `data/usage.out`.
  - Integrity checks: `compare_file.pl` verifies `/etc/{passwd,group,shadow,gshadow}` unchanged.

- **Dependencies**
  - Shell environment with `chpasswd`, `diff`, `cat`, test harness scripts in `../../../common/`.
  - Perl helper `../../../common/compare_file.pl`.
  - Fixture files under `config/etc/*` and expected output `data/usage.out`.

- **Integration role**
  - Negative/usage test in `chpasswd-PAM` suite; protects CLI contract (error code + exact usage text) and system-file safety under invalid flags.

- **Risks**
  - Brittle against wording/format changes in usage output (`diff -au` exact match).
  - Exit code expectation (`2`) can vary if upstream behavior changes.
  - Relies on environment/control of `/etc/*` via harness; outside harness could be unsafe.

- **Study notes**
  - This is a strict compatibility test, not just functional failure testing.
  - Good example of combining behavior assertion with side-effect verification.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/09_chpasswd_usage-e-c_exclusive/config.txt`

- **Purpose**
  - Documents account/group fixture semantics used by this test directory’s configuration baseline.

- **Important symbols / configuration**
  - Notes indicate no testsuite password and sample known passwords for `root`/`myuser`.
  - Describes user `foo` membership/admin edge cases across `/etc/group` vs `/etc/gshadow` (intentional asymmetries).

- **Dependencies**
  - Not sourced directly by `chpasswd.test`; likely consumed by broader testsuite fixture tooling or as human-readable fixture metadata.

- **Integration role**
  - Provides context for generated/static fixture files under `config/etc/*`, supporting reproducible account database state for user/group/shadow tests.

- **Risks**
  - If fixture generators and this documentation diverge, debugging becomes harder.
  - Comments can become stale because no direct enforcement is visible in this file alone.

- **Study notes**
  - Treat as fixture specification/documentation; verify against actual `config/etc/*` when auditing test correctness.

