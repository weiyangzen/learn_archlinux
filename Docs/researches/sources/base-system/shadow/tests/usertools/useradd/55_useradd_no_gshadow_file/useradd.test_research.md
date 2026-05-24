# Research: sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/useradd.test

Source group: `group-007913-fd6b70efec1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/config.txt`

- **Purpose**: Defines the fixture state and expected account/group relationships for a `useradd` scenario where `/etc/gshadow` is absent.
- **Important symbols/configuration**:
  - Comments document known passwords for `root` and `myuser` in the test fixture.
  - Describes expected `foo` memberships/admin roles across mixed backends:
    - `users` only in `/etc/group`
    - `tty` only in `/etc/gshadow`
    - normal membership/admin combos in groups like `floppy`, `disk`, `fax`, `cdrom`
- **Dependencies**:
  - Consumed indirectly by test setup helpers (`change_config` from shared test infra) to materialize `/etc/*` baseline files.
- **Integration role**:
  - Acts as declarative input for this test directory, aligning initial database state with expected `data/*` outputs checked in the shell test.
- **Risks**:
  - Fixture comments can drift from actual `data/*` expectations if edited without updating generated files.
  - Mixed “only in group” vs “only in gshadow” cases are subtle; misread can cause false assumptions during maintenance.
- **Study notes**:
  - This fixture is intentionally asymmetric to validate robustness when group and gshadow data are inconsistent or partially missing.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/useradd.test`

- **Purpose**: Regression test ensuring `useradd` still creates user/group updates correctly when `/etc/gshadow` is missing.
- **Important symbols/configuration**:
  - `set -e`: hard-fail on first command error.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle calls:
    - `save_config`, `change_config`, `restore_config`
    - `trap '... restore_config' 0` for cleanup on exit/failure.
  - Core operation: `useradd -G bin,adm,12,cdrom foo` (mixes named groups and numeric GID-style token `12`).
  - Assertions via `compare_file.pl` against `data/passwd`, `data/group`, `data/shadow`, plus `test ! -f /etc/gshadow`.
- **Dependencies**:
  - Shell runtime, shadow tools (`useradd`), shared test harness scripts, and Perl comparator script.
  - Expected reference files under local `data/`.
- **Integration role**:
  - Part of shadow’s usertools test suite, validating behavior under degraded system-account database conditions.
  - Confirms no implicit `/etc/gshadow` recreation in this path.
- **Risks**:
  - Strongly tied to exact textual file outputs; minor formatting/ordering changes in upstream tools may fail test.
  - Requires privileged/system-like test environment manipulating `/etc/*`; unsafe outside isolated test harness.
  - Numeric group entry (`12`) can be environment-sensitive if fixtures/harness are incomplete.
- **Study notes**:
  - Key invariant: successful user creation and expected passwd/group/shadow mutations must occur even with absent gshadow.
  - Cleanup trap pattern is central; verify restoration logic first when debugging suite side effects.

