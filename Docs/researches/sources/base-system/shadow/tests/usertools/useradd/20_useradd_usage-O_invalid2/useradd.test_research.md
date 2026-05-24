# Research: sources/base-system/shadow/tests/usertools/useradd/20_useradd_usage-O_invalid2/useradd.test

Source group: `group-007773-0827fdf4cab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/20_useradd_usage-O_invalid2/config.txt`

- **Purpose**: Defines the fixture state for this `useradd` negative-usage test case. It describes seeded accounts/groups and intentional inconsistencies across `/etc/group` vs `/etc/gshadow`.
- **Important symbols/configuration**:
  - Commented credentials indicate known test passwords (`root`, `myuser`).
  - User/group topology for `foo` includes:
    - membership only in `/etc/group` (`users`)
    - membership only in `/etc/gshadow` (`tty`)
    - normal memberships/admin roles (`floppy`, `disk`, `fax`, `cdrom`)
  - These edge combinations likely stress parser/sync behavior when account tools run.
- **Dependencies**:
  - Consumed by suite setup via `change_config`/`restore_config` logic in shared test harness.
  - Paired with generated `config/etc/*` baseline files used later for file comparisons.
- **Integration role**: Provides a non-trivial but deterministic baseline so the test can prove `useradd` failure paths do not mutate passwd/group databases.
- **Risks**:
  - Cross-file inconsistencies are intentional but can make failures hard to diagnose if other tests assume synchronized group/gshadow data.
  - Password comments are test-only, but still sensitive-looking strings in repo history.
- **Study notes**:
  - This fixture is primarily about **state preservation under invalid CLI usage**, not account creation correctness.
  - The asymmetric group entries are a useful signal that the suite validates robustness under imperfect system files.

## `sources/base-system/shadow/tests/usertools/useradd/20_useradd_usage-O_invalid2/useradd.test`

- **Purpose**: Regression test ensuring `useradd -O 'KEY=VALUE' nobody` is rejected, returns the expected error code, prints expected usage text, and leaves account DB files unchanged.
- **Important symbols/configuration**:
  - `set -e`: immediate failure on unhandled command errors.
  - Harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle controls: `save_config`, `change_config`, `restore_config`, `trap`.
  - Core assertion:
    - command must fail
    - captured `status` must equal `3`
    - stderr must match `data/usage.out` via `diff -au`
  - Post-condition checks:
    - `compare_file.pl` compares `config/etc/{passwd,group,shadow,gshadow}` with live `/etc/*`.
- **Dependencies**:
  - Shared test framework functions from `common/`.
  - Golden output file: `data/usage.out`.
  - Perl comparator script: `../../../common/compare_file.pl`.
  - Writable temp path: `tmp/usage.out`.
- **Integration role**:
  - Fits the `shadow` usertools test matrix as a CLI misuse/usage contract test.
  - Guards interface behavior (`exit 3`, exact usage output) and safety behavior (no persistent file mutation on invalid option).
- **Risks**:
  - Exact stderr diff is brittle across wording/format changes, localization, or minor upstream UX edits.
  - Assumes stable exit code semantics (`3`); upstream changes can break test without functional regression.
  - Touching real `/etc/*` is high-impact unless test harness reliably redirects into isolated test config.
- **Study notes**:
  - The `&& exit 1 || { status=$?; }` pattern intentionally inverts success/failure so unexpected success fails fast.
  - Trap-based rollback is critical here; inspect `common/config.sh` to confirm cleanup guarantees on partial failures.

