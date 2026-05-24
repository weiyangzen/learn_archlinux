# Research: sources/base-system/shadow/tests/grouptools/gpasswd/61_gpasswd_usage/gpasswd.test

Source group: `group-005977-b8abf09569e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/61_gpasswd_usage/config.txt`

- **Purpose**
  - Human-readable fixture notes describing intended account/group relationships for the `gpasswd` usage test environment.

- **Important symbols/configuration**
  - Commented credential hints:
    - root password: `rootF00barbaz`
    - myuser password: `myuserF00barbaz`
  - Group membership/admin matrix for user `foo`, including asymmetric cases:
    - Present only in `/etc/group` (e.g., `users`)
    - Present only in `/etc/gshadow` (e.g., `tty`, `cdrom`)
    - Normal member/admin combinations (`floppy`, `disk`, `fax`)

- **Dependencies**
  - Implicitly tied to generated fixture files under `config/etc/*` used by the test harness.
  - Interpreted by maintainers/readers, not directly executed by shell in this file.

- **Integration role**
  - Documents edge-case group state used when `change_config` installs test files, helping explain why post-test integrity checks matter.

- **Risks**
  - Drift risk: notes can become inconsistent with actual fixture files if edited manually.
  - Password comments are sensitive-like metadata (even in test context), so accidental reuse outside test env is a hygiene risk.

- **Study notes**
  - The asymmetric `/etc/group` vs `/etc/gshadow` entries suggest this fixture is designed to ensure `gpasswd -h` is read-only and does not normalize/repair group databases.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/61_gpasswd_usage/gpasswd.test`

- **Purpose**
  - Regression test verifying `gpasswd -h` prints expected usage text and does not modify account/group databases.

- **Important symbols/configuration**
  - `set -e`: fail fast on command errors.
  - Shared harness imports:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle/harness calls:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Core assertion:
    - `gpasswd -h > tmp/usage.out`
    - `diff -au data/usage.out tmp/usage.out`
  - Side-effect checks:
    - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

- **Dependencies**
  - Requires executable `gpasswd`.
  - Requires baseline expected output file `data/usage.out`.
  - Requires configured fixture tree `config/etc/*`.
  - Depends on `compare_file.pl` and common shell helper scripts.

- **Integration role**
  - Part of shadow’s `grouptools/gpasswd` test suite; validates CLI help behavior and immutability of critical auth files after a non-mutating command path.

- **Risks**
  - Fragile to upstream usage-text changes (localization/format/version differences) due to full-file diff.
  - Writes to real `/etc/*` in test environment; unsafe outside isolated test runner.
  - Uses trap on `EXIT` (`0`), so improper harness context could still affect host config if setup/restore assumptions break.

- **Study notes**
  - This is a “read-only behavior” test: success requires exact help output plus zero filesystem auth-db drift.
  - Good reference for pattern: run command, diff stdout fixture, then verify system files unchanged.

