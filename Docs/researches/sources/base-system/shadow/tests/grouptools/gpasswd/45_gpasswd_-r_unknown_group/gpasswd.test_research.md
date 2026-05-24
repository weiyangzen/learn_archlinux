# Research: sources/base-system/shadow/tests/grouptools/gpasswd/45_gpasswd_-r_unknown_group/gpasswd.test

Source group: `group-005914-cad1646d309d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/45_gpasswd_-r_unknown_group/config.txt`
- **Purpose**: Declares the fixture state for this `gpasswd` test scenario, especially user/group relationships used to build expected `/etc/{group,gshadow}` test files.
- **Important symbols/configuration**:
  - Comments document known test credentials (`root`, `myuser`) used across the shadow testsuite.
  - Fixture assertions about `foo` membership/admin roles across multiple groups, including intentionally split presence between `/etc/group` and `/etc/gshadow` for some groups.
- **Dependencies**:
  - Consumed indirectly by test harness setup (`change_config`) that materializes `config/etc/*` baseline files.
  - Depends on suite conventions for synthetic passwd/group/shadow/gshadow data.
- **Integration role**:
  - Provides deterministic account/group topology so post-test file comparisons can confirm no mutation occurred after failure.
- **Risks**:
  - Drift between prose fixture description and actual `config/etc/*` files can mislead debugging.
  - Split group/gshadow membership cases increase fixture complexity and can hide unrelated regressions if not well maintained.
- **Study notes**:
  - Even though this case targets an unknown group error path, fixture richness ensures broader “no side effects” verification across all account DB files.

### `sources/base-system/shadow/tests/grouptools/gpasswd/45_gpasswd_-r_unknown_group/gpasswd.test`
- **Purpose**: Verifies `gpasswd -r <group>` fails correctly when group does not exist (`usersss`), with correct exit code, error output, and zero changes to account databases.
- **Important symbols/configuration**:
  - `set -e` for fail-fast behavior.
  - Sources `../../../common/config.sh` and `../../../common/log.sh` for environment manipulation and logging.
  - `save_config`, `change_config`, `restore_config` manage isolated test filesystem state.
  - Trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup/logging on early exit.
  - Captures command status from failed `gpasswd` call and asserts `status == 3` (`E_BAD_ARG`).
  - Verifies stderr exactly via `diff -au data/gpasswd.err tmp/gpasswd.err`.
  - Uses `compare_file.pl` to assert `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.
- **Dependencies**:
  - Runtime: `gpasswd`, `diff`, shell utilities, Perl comparator script, writable `tmp/`.
  - Test data: `data/gpasswd.err`, `config/etc/*`.
- **Integration role**:
  - Negative-path regression test in `grouptools/gpasswd` suite; protects CLI contract for unknown-group handling and non-destructive behavior.
- **Risks**:
  - Exact stderr diff is brittle across localization/message wording changes.
  - Hardcoded exit code assumption (`3`) may fail if upstream error mapping changes.
  - Relies on harness-controlled `/etc/*` redirection; if setup breaks, could become host-dependent.
- **Study notes**:
  - Key invariant is dual: **semantic failure** (exit code/message) plus **state immutability** (all auth DB files unchanged), which is stronger than checking return code alone.

