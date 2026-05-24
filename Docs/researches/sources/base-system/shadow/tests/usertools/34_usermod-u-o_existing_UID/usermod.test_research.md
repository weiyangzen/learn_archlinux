# Research: sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/usermod.test

Source group: `group-007442-f892497fc21b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/config.txt`

**Purpose**
- Human-readable fixture notes for the `usermod` test case that allows changing a user UID to an already-used UID with `-o`.
- Documents intended account/group topology before/around test execution.

**Important symbols / configuration**
- Credential comments:
  - “no testsuite password”
  - root and `myuser` passwords are documented as fixed strings.
- Group-state declarations for user `foo`:
  - Membership/admin combinations split across `/etc/group` and `/etc/gshadow`.
  - Explicit “only in /etc/group” and “only in /etc/gshadow” cases are included, implying intentional cross-file asymmetry.

**Dependencies**
- Indirectly depends on the test harness consuming this fixture directory and preparing account/group files accordingly.
- Semantically tied to expected files under `config/etc/*` and `data/*` used by `usermod.test`.

**Integration role**
- Acts as scenario metadata for test maintainers/readers: it explains why expected outputs may preserve unusual group/gshadow states while UID changes are tested.

**Risks**
- This file is descriptive, not executable; drift risk exists if comments stop matching actual fixture files.
- Password hints in plain text comments may be sensitive in other contexts (though typical in isolated test fixtures).

**Study notes**
- The key test nuance is mixed `/etc/group` vs `/etc/gshadow` membership/admin presence, useful for validating UID changes do not unintentionally normalize or corrupt group metadata.


## FILE: `sources/base-system/shadow/tests/usertools/34_usermod-u-o_existing_UID/usermod.test`

**Purpose**
- End-to-end shell test verifying `usermod -o -u 1001 foo` succeeds when target UID already exists (non-unique UID allowed via `-o`).
- Confirms only intended account change occurs by comparing system files to fixtures.

**Important symbols / configuration**
- `set -e`: immediate failure on command error.
- Harness imports:
  - `../../common/config.sh` (setup/teardown helpers)
  - `../../common/log.sh` (logging/status helpers)
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup-on-exit failure path.
- Core operation:
  - `usermod -o -u 1001 foo`
- Validation:
  - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture files.

**Dependencies**
- Runtime tools: POSIX shell, `usermod`, Perl comparator script.
- Shared test framework scripts in `tests/common`.
- Fixture files in local `data/` and `config/etc/`.

**Integration role**
- One case in Shadow’s usertools regression suite, specifically covering non-unique UID behavior and ensuring collateral files remain expected after mutation.

**Risks**
- Operates on real `/etc/*` paths; safety relies entirely on `save_config/change_config/restore_config` correctness.
- Exit trap uses `0` (EXIT); if helper scripts fail or are missing, host config could be left altered.
- Test assumes deterministic fixture state and existing account `foo`.

**Study notes**
- Strong pattern for destructive-account tests: isolate config, run command, compare four canonical auth files, then restore.
- Inclusion of `group/shadow/gshadow` comparisons indicates concern for side effects beyond `/etc/passwd` when changing UID.

