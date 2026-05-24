# Research: sources/base-system/shadow/tests/grouptools/groupmod/14_groupmod_change_group_name_error_used_name/groupmod.test

Source group: `group-006213-57f98e4f3121`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/14_groupmod_change_group_name_error_used_name/config.txt`

- **Purpose**: Defines initial group database fixture for this test case: `foo` (GID 1000) and `bar` (GID 1001).  
- **Important symbols/config**:
  - `group foo, GID 1000`
  - `group bar, GID 1001`
  - Key condition: target rename name (`bar`) already exists.
- **Dependencies**:
  - Consumed by shared test setup logic (`change_config` from `../../../common/config.sh`), which appears to materialize `/etc/group` and related files from `config/`.
- **Integration role**:
  - Supplies the precondition that should force `groupmod --new-name bar foo` to fail.
- **Risks**:
  - If fixture parsing format changes in common helpers, this file could silently stop producing intended state.
  - Test validity depends on deterministic isolation of system account files.
- **Study notes**:
  - This is a minimal conflict fixture focused only on name collision behavior, not GID collisions or membership migration.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/14_groupmod_change_group_name_error_used_name/groupmod.test`

- **Purpose**: Verifies `groupmod` rejects renaming a group to an already used name and returns the expected exit code and error output, while leaving account databases unchanged.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: cleanup + failure logging on exit unless cleared.
  - `groupmod --new-name bar foo`: operation under test.
  - Expected status: `9` (`test "$status" = "9"`).
  - Golden stderr diff: `diff -au data/groupmod.err tmp/groupmod.err`.
  - Integrity checks after failure:
    - `compare_file.pl config/etc/passwd /etc/passwd`
    - `compare_file.pl config/etc/group /etc/group`
    - `compare_file.pl config/etc/shadow /etc/shadow`
    - `compare_file.pl config/etc/gshadow /etc/gshadow`
- **Dependencies**:
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - External tools/utilities: `groupmod`, `diff`, `cat`, Perl script `compare_file.pl`.
  - Golden file `data/groupmod.err` and generated temp path `tmp/groupmod.err`.
- **Integration role**:
  - Negative-path regression test in Shadow’s grouptools suite, asserting both API contract (exit code) and user-facing diagnostics.
  - Also enforces transactional safety: failed mutation must not alter auth/group files.
- **Risks**:
  - Error-message diff is brittle across localization/text wording changes.
  - Exit-code coupling (`9`) may break if upstream code remaps error classes.
  - Requires controlled environment with writable test-managed `/etc/*`; host leakage could cause false failures.
- **Study notes**:
  - Good pattern for failure tests: assert command fails, assert exact stderr, then assert no file mutations.
  - Captures stderr only (`2>tmp/groupmod.err`), so stdout behavior is intentionally ignored here.

