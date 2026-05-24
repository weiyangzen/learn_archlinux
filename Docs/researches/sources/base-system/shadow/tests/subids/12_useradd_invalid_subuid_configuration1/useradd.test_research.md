# Research: sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/useradd.test

Source group: `group-007022-c9e6b95f7723`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config.txt`

- **Purpose**
  - No content is provided in this file (empty in the supplied work item), so its runtime role cannot be confirmed from this snippet alone.
  - In this test layout, it is likely a placeholder or metadata companion file for the test case directory.

- **Important symbols / configuration**
  - None visible.

- **Dependencies**
  - None visible.

- **Integration role**
  - Potentially part of the test harness’s per-test configuration convention, but that cannot be verified from the provided content.

- **Risks**
  - Empty config files can be ambiguous: if the harness expects parsed directives, silent defaults may mask misconfiguration.

- **Study notes**
  - Check sibling tests to see whether `config.txt` is normally populated and how the harness consumes it.

---

### `sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/useradd.test`

- **Purpose**
  - Regression/behavior test ensuring `useradd` fails when subordinate UID configuration is invalid, with a specific exit code and error output, and with no account database mutation.

- **Important symbols / configuration**
  - `set -e`: aborts on unexpected command failures.
  - `log_start`, `log_status`: structured test logging from `../../common/log.sh`.
  - `save_config`, `change_config`, `restore_config`: environment/file fixture lifecycle from `../../common/config.sh`.
  - `trap '... restore_config' 0`: guarantees cleanup and marks failure unless explicitly cleared.
  - Expected failure code: `status == 16`.
  - Golden output check: `diff -au data/useradd.err tmp/useradd.err`.
  - State integrity checks:
    - Perl comparator: `../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
    - Direct `diff` for `/etc/subgid` and `/etc/subuid`.

- **Dependencies**
  - Shell test harness files: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - System command under test: `useradd`.
  - Fixture/golden files under `config/etc/*` and `data/useradd.err`.
  - Writable `tmp/` directory for captured stderr.

- **Integration role**
  - Fits into Shadow’s subids test suite as a negative-path test validating both:
    - user-visible diagnostics/exit behavior, and
    - transactional safety (no partial writes to auth/subid files).

- **Risks**
  - Exit code `16` is hard-coded; could be brittle across platform/package variants.
  - Exact stderr diff is sensitive to wording/locale changes.
  - Relies on harness properly sandboxing `/etc/*`; unsafe if run outside intended isolated test environment.
  - `set -e` plus compound command style is correct here but can hide intent for maintainers unfamiliar with shell short-circuit patterns.

- **Study notes**
  - Compare with neighboring `subids` tests to map the full exit-code/error contract for `useradd`.
  - Verify whether locale is forced in harness; if not, stderr string comparisons may flake.
  - Confirm `change_config` injects the invalid `/etc/subuid` state this test expects.

