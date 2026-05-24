# Research: sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/useradd.test

Source group: `group-007006-780861bbeb92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/config.txt`

- **Purpose**: No inline content is provided in this work item, so this file’s concrete role cannot be derived from the snippet itself.
- **Important symbols/configuration**: None visible.
- **Dependencies**: Unknown from provided content.
- **Integration role**: Likely part of per-test fixture/config conventions in this test directory, but that is an inference only.
- **Risks**: Empty/undocumented config files can obscure test setup assumptions and make maintenance harder.
- **Study notes**: Verify whether this file is intentionally empty (sentinel) or expected to be populated by harness tooling.

## `sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/useradd.test`

- **Purpose**: Validates `useradd` failure behavior when no subordinate UIDs are available in `/etc/subuid`.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `save_config` / `change_config` / `restore_config`: fixture lifecycle from `../../common/config.sh`.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure logging on exit.
  - Expected exit code: `16` (`test "$status" = "16"`).
  - Expected stderr golden file: `data/useradd.err`.
  - System file invariants checked post-failure: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.
- **Dependencies**:
  - Common test harness scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Host tools: `useradd`, `diff`, shell utilities.
  - Fixture files under `config/etc/*` and `data/useradd.err`.
- **Integration role**:
  - Negative-path regression test in Shadow’s subid suite.
  - Confirms both API-level contract (exit status + message) and side-effect contract (no account/subid file mutation on failure).
- **Risks**:
  - Exit code `16` is hard-coded; could break if upstream error-code mapping changes.
  - Exact stderr diff is brittle across localization/message wording changes.
  - Test mutates real `/etc/*` via harness indirection; isolation correctness depends heavily on `change_config` implementation.
- **Study notes**:
  - Review `../../common/config.sh` to understand namespace/chroot/mock strategy.
  - Compare sibling subid tests for boundary coverage (e.g., exhausted ranges, partial availability).
  - Treat this test as asserting transactional behavior: failed `useradd` must leave identity databases untouched.

