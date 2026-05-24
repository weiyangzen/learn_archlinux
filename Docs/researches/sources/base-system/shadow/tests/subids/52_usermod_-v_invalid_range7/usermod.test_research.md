# Research: sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/usermod.test

Source group: `group-007182-5e66695a0a15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/config.txt`

- **Purpose**
  - Defines the synthetic account/group state for this test case (`foo` with mixed membership/admin combinations, including deliberate `/etc/group` vs `/etc/gshadow` asymmetry).
  - Supports regression checks that invalid `usermod -v` input does **not** mutate account databases.

- **Important symbols / configuration**
  - `user foo` relationships:
    - member in `users` only via `/etc/group`
    - member in `tty` only via `/etc/gshadow`
    - member in `floppy`
    - admin of `disk`
    - admin+member of `fax`
    - admin+member of `cdrom` only via `/etc/gshadow`
  - This is intentionally inconsistent metadata to stress parser/update paths.

- **Dependencies**
  - Consumed by test harness setup (`change_config` from shared test utilities) to materialize baseline `/etc/*` files under test environment.

- **Integration role**
  - Baseline fixture for `usermod` negative-range parsing test; paired with post-run file comparisons to prove no side effects.

- **Risks**
  - If fixture-to-system mapping changes in common helpers, this file’s assumptions may silently drift.
  - Group/gshadow asymmetry may mask failures if compare checks are weakened elsewhere.

- **Study notes**
  - Useful example of how shadow tests encode edge-case group state directly in plain-text fixture metadata.
  - Highlights that subid-related tests still validate broad passwd/group/shadow integrity.

---

## FILE: `sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/usermod.test`

- **Purpose**
  - End-to-end shell test verifying `usermod` rejects malformed subordinate-ID range input (`-v 100000--110000`) and exits with expected error status/message without altering account files.

- **Important symbols / configuration**
  - `set -e`: fail-fast except where failure is intentionally captured.
  - Shared harness includes:
    - `. ../../common/config.sh`
    - `. ../../common/log.sh`
  - Lifecycle:
    - `save_config` -> `trap ... restore_config` -> `change_config`
  - Negative test execution:
    - `usermod -v 100000--110000 foo 2>tmp/usermod.err && exit 1 || { status=$?; }`
    - expects `status == 3`
  - Output assertion:
    - `diff -au data/usermod.err tmp/usermod.err`
  - State integrity assertions:
    - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`

- **Dependencies**
  - External binary: `usermod` from shadow suite.
  - Common test framework scripts (`config.sh`, `log.sh`, `compare_file.pl`).
  - Fixture files under `config/etc/*` and expected stderr file `data/usermod.err`.

- **Integration role**
  - Part of `tests/subids` coverage: validates CLI range parser behavior and transactional safety on parse failure.
  - Guards error contract (exit code + diagnostic text), which downstream tooling/tests may rely on.

- **Risks**
  - Brittle stderr diff: minor wording/localization changes can fail test despite correct behavior.
  - Hardcoded exit code `3` can break if project reclassifies error codes.
  - Uses real `/etc/*` paths in test environment; relies heavily on harness isolation correctness.

- **Study notes**
  - Pattern for expected-failure testing in POSIX shell: force command to fail, capture `$?`, then assert.
  - Good reference for “no-op on invalid input” validation via full-file comparisons across all account/subid databases.

