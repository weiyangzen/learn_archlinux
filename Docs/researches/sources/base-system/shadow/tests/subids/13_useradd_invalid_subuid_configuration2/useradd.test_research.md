# Research: sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/useradd.test

Source group: `group-007026-5b3111a54a6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config.txt`
- **Purpose**: No content is provided; this file currently contributes no explicit test configuration.
- **Important symbols/config**: None visible in this artifact.
- **Dependencies**: Indirect only, if `../../common/config.sh` expects this file’s presence.
- **Integration role**: Likely a placeholder in the test fixture layout so this case can follow the same directory contract as other tests.
- **Risks**:  
  - Silent ambiguity: readers may assume configuration exists when it does not.  
  - If harness behavior depends on non-empty config metadata, this emptiness could hide setup drift.
- **Study notes**: Confirm whether the framework treats empty `config.txt` as intentional “default behavior” vs. missing test metadata.

### `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/useradd.test`
- **Purpose**: Validates that `useradd foo` fails when subuid configuration is invalid, with the expected exit code and exact error output, and without mutating account databases.
- **Important symbols/configuration**:
  - `set -e`: hard-fail on unexpected command errors.
  - `save_config` / `restore_config` / `change_config`: test harness state management from `../../common/config.sh`.
  - `trap '... restore_config' 0`: ensures cleanup and logs failure unless explicitly cleared at success.
  - Expected failure code: `16` (`test "$status" = "16"`).
  - Output golden file: `data/useradd.err` compared to `tmp/useradd.err`.
  - Invariant file checks: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.
- **Dependencies**:
  - Shell harness: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - System command under test: `useradd`.
  - Fixture files under `config/etc/*` and `data/useradd.err`.
- **Integration role**: Negative-path regression test in shadow’s `subids` suite; ensures invalid subuid config is rejected cleanly and atomically.
- **Risks**:
  - Exact `diff` on stderr is brittle across message wording/localization changes.
  - Hardcoded exit code `16` may be platform/version sensitive.
  - Test assumes direct access to and stable formatting of `/etc/*` files in the test environment.
- **Study notes**:
  - Good pattern for “fail without side effects” validation: assert code, message, and unchanged persistent state.
  - Trap pattern is defensive and worth reusing in similar system-level tests.

