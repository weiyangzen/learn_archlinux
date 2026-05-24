# Research: sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/useradd.test

Source group: `group-007857-709f5737e311`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/config.txt`

- **Purpose**: Scenario fixture notes for the `41_useradd_default_default_SKEL` test case. It documents expected account/group state and test credentials used by the harness environment.
- **Important symbols/configuration**:
  - Commented passwords for `root` and `myuser` indicate deterministic test credentials.
  - Multiple lines describe `user foo` with mixed membership/admin states across `group` and `gshadow`, including intentional asymmetry:
    - “only in `/etc/group`”
    - “only in `/etc/gshadow`”
- **Dependencies**: Implicitly depends on shadow-utils test harness conventions for parsing/using `config.txt` alongside `config/etc/*` fixtures.
- **Integration role**: Defines baseline identity/group topology that downstream file comparisons (`/etc/group`, `/etc/gshadow`) validate after running `useradd`-related actions.
- **Risks**:
  - Divergent `group` vs `gshadow` entries are fragile; environment/tools that auto-normalize group databases could invalidate expectations.
  - Password comments may be stale if external setup scripts change defaults.
- **Study notes**:
  - Treat this as scenario documentation, not executable logic.
  - The asymmetry hints this test family checks behavior under imperfect real-world group DB consistency.

### `sources/base-system/shadow/tests/usertools/useradd/41_useradd_default_default_SKEL/useradd.test`

- **Purpose**: Shell test verifying `useradd -D` output and final account database files for the “default SKEL when SKEL is empty” scenario.
- **Important symbols/configuration**:
  - `set -e`: immediate failure on command errors.
  - Sources shared harness files: `../../../common/config.sh`, `../../../common/log.sh`.
  - `save_config`, `change_config`, `restore_config`: lifecycle hooks controlling test environment.
  - `trap '... restore_config' 0`: ensures cleanup and failure logging on exit unless cleared.
  - `useradd -D > tmp/defaults` and `diff -au data/defaults tmp/defaults`: validates reported defaults.
  - `compare_file.pl` checks exact expected state of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Common harness scripts and Perl comparator.
  - Fixture files under `data/defaults` and `config/etc/*`.
  - Writable `/etc/*` test environment (likely isolated/containerized).
- **Integration role**:
  - Acts as a regression test in the shadow `usertools/useradd` suite, combining CLI-output verification and system-file state validation.
- **Risks**:
  - High coupling to exact `useradd -D` formatting; benign upstream output changes can cause failures.
  - Direct comparison of system auth files is sensitive to ordering/default-field differences.
  - Trap-on-exit pattern is correct but easy to break if future edits add early `exit`/trap changes.
- **Study notes**:
  - There is a typo in log text: “is SKEL is set to empty”.
  - The test itself does not show `useradd` user creation; that behavior is likely embedded in `change_config` or preloaded fixtures, so related logic should be reviewed in common harness files for full understanding.

