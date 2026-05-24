# Research: sources/base-system/shadow/tests/usertools/usermod/15_usermod_usage_no_user/usermod.test

Source group: `group-008070-2e9f51f8fc76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `sources/base-system/shadow/tests/usertools/usermod/15_usermod_usage_no_user/config.txt`

- **Purpose**: Declares the fixture state for account/group databases used by this test case.
- **Important symbols/configuration**:
  - Comments indicate known passwords for `root` and `myuser` used by broader test harness conventions.
  - Defines synthetic/inconsistent membership/admin relationships for user `foo` across `/etc/group` and `/etc/gshadow`:
    - membership only in `group` (`users`)
    - membership only in `gshadow` (`tty`)
    - normal membership (`floppy`)
    - admin-only (`disk`)
    - admin+member (`fax`)
    - admin+member only in `gshadow` (`cdrom`)
- **Dependencies**: Consumed indirectly by harness helpers (`change_config`) to populate `config/etc/*` baseline files for comparison.
- **Integration role**: Provides a non-trivial baseline so the test can prove `usermod` with missing username does not mutate any auth/group files.
- **Risks**:
  - Intentional cross-file inconsistencies may confuse maintainers if they assume “realistic” NSS state.
  - If harness generation/parsing changes, this fixture could drift from expected file materialization.
- **Study notes**:
  - This fixture is less about user/group correctness and more about mutation detection under failure paths.
  - Good reference for edge-case group/gshadow divergence coverage in shadow test design.

## `usermod.test` — `sources/base-system/shadow/tests/usertools/usermod/15_usermod_usage_no_user/usermod.test`

- **Purpose**: Verifies `usermod` fails with usage error when target username is omitted (`usermod -l bar`).
- **Important symbols/configuration**:
  - `set -e` enforces fail-fast behavior.
  - Sources harness libs: `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`.
  - Exit-status assertion: expects status `2`.
  - Output assertion: `diff -au data/usage.out tmp/usage.out`.
  - State immutability checks: compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*` via `compare_file.pl`.
- **Dependencies**:
  - External binary: `usermod` from shadow utilities.
  - Harness scripts and Perl comparator in `../../../common`.
  - Expected stderr golden file: `data/usage.out`.
- **Integration role**: Negative CLI-contract test in shadow’s usermod suite; ensures argument validation and no side effects on system account files.
- **Risks**:
  - Usage text is brittle across localization/version changes; strict diff can fail for benign wording updates.
  - Depends on deterministic stderr formatting and exit code semantics.
  - Writes temporary file under `tmp/`; environment/path assumptions must hold.
- **Study notes**:
  - Pattern demonstrates robust failure-path testing: assert code, assert message, assert zero mutation.
  - Trap-based restore is critical because test touches real `/etc/*` within controlled test environment.

