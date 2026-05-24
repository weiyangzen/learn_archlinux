# Research: sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/grpck.test

Source group: `group-004851-7d500d4341b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/config.txt`

- **Purpose**: Test fixture metadata indicating a synthetic account setup:
  - `user foo`
  - `group foo with typo in group`
- **Important symbols/configuration**: The phrase “with typo in group” implies the generated `/etc/group` entry for `foo` is intentionally malformed (missing expected fields), matching the test case name `missing_field_group_keep`.
- **Dependencies**: Consumed indirectly by shared test harness logic (`change_config` from common scripts) that materializes `config/etc/*` test files.
- **Integration role**: Defines initial bad state used by the `grpck` expect script to trigger validation and interactive repair prompts.
- **Risks**: File is declarative and terse; behavior depends on external parser/generator conventions not shown here.
- **Study notes**: To fully understand malformed-line construction, inspect common config-generation scripts in `tests/common`.

## `sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/grpck.exp`

- **Purpose**: Drives interactive `grpck` session and asserts expected prompts/choices for malformed group data.
- **Important symbols/configuration**:
  - `set timeout 2`: short timeout, test is timing-sensitive.
  - `expect_after default { ... FAIL ... }`: fail-fast on any unexpected output.
  - Runs `grpck`, expects:
    1. `invalid group file entry`
    2. prompt to delete `foo:x` → answers `no` (keep malformed `/etc/group` line)
    3. `no matching group file entry in /etc/group`
    4. prompt to delete `foo:*::` → answers `yes` (remove `/etc/gshadow` orphan)
    5. `grpck: the files have been updated`
  - Checks exit status is `2`.
- **Dependencies**: `/usr/bin/expect`, shell, `grpck`, root prompt assumption (`expect "# "`).
- **Integration role**: Core behavioral assertion layer for this case: verifies selective remediation logic (keep broken group line, remove inconsistent gshadow entry).
- **Risks**:
  - Prompt text is matched literally; upstream message wording changes will break test.
  - Assumes root shell prompt `# ` and ability to run in a root-like context.
- **Study notes**: Exit code `2` appears to represent “issues found and files updated” for this path; confirm against `grpck` man/source.

## `sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/grpck.test`

- **Purpose**: End-to-end test wrapper that sets up fixture state, runs expect script, then verifies system database files.
- **Important symbols/configuration**:
  - `set -e`: abort on command failure.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config`
    - `trap ... restore_config` on exit
    - `change_config`
    - `./grpck.exp`
    - `compare_file.pl` checks:
      - `config/etc/passwd` vs `/etc/passwd`
      - `config/etc/group` vs `/etc/group`
      - `config/etc/shadow` vs `/etc/shadow`
      - `data/gshadow` vs `/etc/gshadow`
- **Dependencies**: Common test harness scripts, Perl compare utility, writable `/etc/*` test environment.
- **Integration role**: Validates not only interaction flow but final on-disk state across passwd/group/shadow/gshadow, ensuring only intended file changes occurred.
- **Risks**:
  - Directly manipulates `/etc/*`; unsafe outside isolated test environment.
  - Trap-based cleanup is critical; interrupted runs could leave altered system files if harness isolation fails.
- **Study notes**: The expected post-run `gshadow` comes from `data/gshadow` (not `config/etc/gshadow`), which indicates this case expects gshadow mutation relative to initial config.

