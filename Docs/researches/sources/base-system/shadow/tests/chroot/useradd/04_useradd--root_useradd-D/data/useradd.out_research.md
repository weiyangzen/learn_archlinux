# Research: sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/data/useradd.out

Source group: `group-004765-8c50175adfd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/data/useradd.out`

- **Purpose**
  - Captures expected `useradd -D` default settings output in this chroot test case.
  - Serves as a golden-output fixture for verifying default account-creation policy handling under `--root`.

- **Important symbols / configuration**
  - `GROUP=10`: default primary group ID used when creating users (context-dependent mapping).
  - `HOME=/tmp`: base/default home directory path template root.
  - `INACTIVE=12`: password inactivity period before account disable.
  - `EXPIRE=2007-12-02`: default account expiration date.
  - `SHELL=/bin/sh`: default login shell.
  - `SKEL=/etc/skel`: skeleton directory copied into new home dirs.
  - `CREATE_MAIL_SPOOL=no`: disables automatic mailbox creation.

- **Dependencies**
  - Depends on `useradd` default configuration logic (typically `/etc/default/useradd` plus shadow tools behavior).
  - Depends on deterministic test environment in chroot so values match exactly.

- **Integration role**
  - Used by the test harness as expected stdout comparison data.
  - Helps ensure `useradd -D` correctly reads and reports defaults when run with `--root` in isolated filesystem tests.

- **Risks / fragility**
  - Highly sensitive to upstream behavior changes in output format/order or defaults.
  - Date- and distro-specific defaults can cause false failures if fixture is stale.
  - Line-based strict matching may fail on minor whitespace or key ordering differences.

- **Study notes**
  - Treat this as a fixture, not source of truth for production defaults.
  - When debugging related test failures, compare both value mismatches and output formatting changes.
  - Check neighboring test data/scripts in the same directory to identify how this fixture is consumed.

