# Research: sources/base-system/shadow/tests/grouptools/groupadd/10_groupadd_-o_add_existing_GID/groupadd.test

Source group: `group-006046-674f1d72bb4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupadd/10_groupadd_-o_add_existing_GID/config.txt`

- **Purpose**: Human-readable test fixture notes for the `groupadd -o` existing-GID scenario.
- **Important symbols/configuration**:
  - Commented credentials: `rootF00barbaz`, `myuserF00barbaz` (documentation only in this file).
  - State note: `user foo, in group users`.
- **Dependencies**: Indirect fixture dependency for the test harness; this file itself is not executable and shows expected baseline account/group setup assumptions.
- **Integration role**: Acts as scenario metadata alongside `config/etc/*` and `data/*` fixture files used by `groupadd.test` comparisons.
- **Risks**:
  - Credential strings in plaintext comments can be misleading/security-sensitive if reused outside isolated test environments.
  - If fixture assumptions (`foo` in `users`) drift from actual prepared test state, the paired test may fail for setup reasons rather than feature behavior.
- **Study notes**:
  - Treat this as context, not authoritative runtime config.
  - Verify how `change_config`/fixture staging consumes related files in `config/` and `data/`.

## `sources/base-system/shadow/tests/grouptools/groupadd/10_groupadd_-o_add_existing_GID/groupadd.test`

- **Purpose**: End-to-end shell test validating that `groupadd -g 1003 -o bar` succeeds when GID `1003` is already used.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: shared test harness functions.
  - `save_config`, `change_config`, `restore_config`: snapshot/modify/revert system account files for isolated testing.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup and failure logging on exit.
  - Verification via `compare_file.pl`:
    - `/etc/passwd` vs `config/etc/passwd` (expected unchanged)
    - `/etc/group` vs `data/group` (expected changed)
    - `/etc/shadow` vs `config/etc/shadow` (expected unchanged)
    - `/etc/gshadow` vs `data/gshadow` (expected changed)
- **Dependencies**:
  - System tool: `groupadd`.
  - Local harness scripts and comparator: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
  - Fixture files under `config/` and `data/`.
- **Integration role**: Regression test in Shadow’s grouptools suite proving non-unique GID acceptance path (`-o`) and precise file mutation boundaries.
- **Risks**:
  - Relies on fixed GID (`1003`); collisions with unexpected fixture state can make failures noisy.
  - Uses real `/etc/*` paths, so correctness depends on harness isolation/chroot/container behavior.
  - Exit trap on signal/abnormal termination coverage is minimal (`trap ... 0` only).
- **Study notes**:
  - The test encodes an invariant: only group databases should change for this operation.
  - Useful companion checks: equivalent negative test without `-o`, and behavior with explicit `-K`/site policy overrides if present elsewhere.

