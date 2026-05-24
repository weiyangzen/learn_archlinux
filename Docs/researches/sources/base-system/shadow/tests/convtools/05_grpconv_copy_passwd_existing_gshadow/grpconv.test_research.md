# Research: sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/grpconv.test

Source group: `group-005041-abe85106b060`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/config.txt`

- **Purpose**
  - Defines the scenario under test for `grpconv`: a group entry (`foo`) exists in both `group` and `gshadow`, but with mismatched password/membership state.
  - Serves as human-readable intent for the fixture, not executable logic.

- **Important symbols / configuration**
  - `group foo in group with a password`
  - `group foo in gshadow without password`
  - `group foo member of users in group, not in gshadow`
  - These lines encode expected preconditions for conversion behavior.

- **Dependencies**
  - Indirectly depends on fixture files in this test directory (`data/group`, `data/gshadow`, etc.) matching the described setup.
  - Interpreted by humans/maintainers; no parser is shown in this snippet.

- **Integration role**
  - Acts as documentation for the test case `05_grpconv_copy_passwd_existing_gshadow`, aligning expected behavior with `grpconv.test`.

- **Risks**
  - Drift risk: if fixture data changes and this description is not updated, test intent becomes ambiguous.
  - Ambiguity risk: plain text wording may be interpreted differently without strict schema.

- **Study notes**
  - Treat this file as specification text; validate consistency against `data/group` and `data/gshadow` when debugging failures.


### FILE: `sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/grpconv.test`

- **Purpose**
  - End-to-end shell test verifying `grpconv` copies password and membership from `/etc/group` into `/etc/gshadow` when a `gshadow` entry already exists but is incomplete.

- **Important symbols / configuration**
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test helpers.
  - `log_start`, `log_status`: standardized test logging.
  - `save_config` / `restore_config`: backup/restore system account files.
  - `trap '... restore_config' 0`: ensures rollback on exit, including failure.
  - `change_config`: installs test fixture into target `/etc/*`.
  - `grpconv`: command under test.
  - `../../common/compare_file.pl <expected> <actual>`: deterministic file content assertions for:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `data/group`
    - `/etc/shadow` vs `config/etc/shadow`
    - `/etc/gshadow` vs `data/gshadow`

- **Dependencies**
  - Runtime tools: POSIX shell, `grpconv`, Perl (for `compare_file.pl`).
  - Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
  - Fixture files under `config/` and `data/`.
  - Requires ability to modify/read `/etc/{passwd,group,shadow,gshadow}` in test environment.

- **Integration role**
  - One case in the `shadow` convtools test suite; validates conversion correctness and non-regression for mixed existing `group/gshadow` states.
  - Also checks unaffected files (`passwd`, `shadow`) remain exactly as expected.

- **Risks**
  - High environment sensitivity: touches `/etc/*`; unsafe outside isolated test containers/chroots.
  - Privilege dependency: likely requires root or privileged sandbox.
  - `set -e` can mask which assertion failed unless logs are inspected closely.
  - Potential brittle comparisons if fixture formatting differs from tool output conventions.

- **Study notes**
  - Failure triage path: check `data/gshadow` expectation first, then fixture setup via `change_config`.
  - Trap logic indicates strong emphasis on cleanup; preserve this pattern in new tests that mutate account databases.
  - This test’s core claim is specifically **copying from `group` to existing `gshadow`**, not initial `gshadow` creation.

