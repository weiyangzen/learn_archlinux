# Research: sources/base-system/shadow/tests/usertools/useradd/45_useradd-G_UID_name/useradd.test

Source group: `group-007873-a517ef3798dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — Test Fixture Account/Group Topology

- **Purpose**
  - Defines the initial synthetic account/group state for this test case, including where `foo` appears across `/etc/group` vs `/etc/gshadow`.
  - Documents test credentials and expected preconditions before `useradd` runs.

- **Important symbols / configuration**
  - Inline fixture notes:
    - `user foo` is present in mixed ways across groups (`users`, `tty`, `floppy`, `disk`, `fax`, `cdrom`).
    - Several entries are intentionally asymmetric between `/etc/group` and `/etc/gshadow` (e.g., only in one file).
  - Password comments:
    - `root` and `myuser` passwords are declared for the test environment (commented metadata, not executable config).

- **Dependencies**
  - Consumed indirectly by the test harness setup (`change_config` from shared scripts) that materializes `/etc/{passwd,group,shadow,gshadow}` test state.

- **Integration role**
  - Acts as scenario documentation for `45_useradd-G_UID_name`: validates how `useradd -G` handles group names and numeric GID references against pre-existing, potentially inconsistent group/gshadow records.

- **Risks**
  - Because this is descriptive text, drift risk is high: comments can diverge from actual fixture files in `data/`.
  - Asymmetric group/gshadow state can mask whether failures are from `useradd` logic or fixture inconsistency.

- **Study notes**
  - Treat this file as intent/spec, then verify true ground truth in `data/group` and `data/gshadow`.
  - The “only in /etc/group” vs “only in /etc/gshadow” cases are key to understanding edge-condition coverage.

---

### `useradd.test` — Execution Script for Supplementary Group Assignment

- **Purpose**
  - Runs an integration-style test proving that `useradd` adds user `foo` to supplementary groups specified via mixed tokens: names (`bin`, `adm`, `cdrom`) and numeric GID (`12`).

- **Important symbols / configuration**
  - `set -e`: immediate abort on command failure.
  - Shared harness imports:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle controls:
    - `save_config`, `change_config`, `restore_config`
    - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup/failure logging.
  - Core operation:
    - `useradd -G bin,adm,12,cdrom foo`
  - Assertions:
    - `compare_file.pl` compares expected `data/*` with live `/etc/*` for `passwd`, `group`, `shadow`, `gshadow`.

- **Dependencies**
  - External commands/scripts: `useradd`, `compare_file.pl`, shell utilities, and common test harness functions.
  - Requires writable and isolated passwd/group databases in the test environment.

- **Integration role**
  - Validates `shadow` usertools behavior at system-file level, not unit level.
  - Confirms cross-file consistency after user creation (`/etc/passwd` + group/shadow pair files).

- **Risks**
  - Strong dependency on fixture exactness; minor formatting/order differences in `/etc/*` may fail comparisons.
  - Uses real `/etc/*` paths in script logic; safety depends entirely on harness sandboxing/chroot behavior.
  - Numeric group token (`12`) can be environment-sensitive if fixture setup is not deterministic.

- **Study notes**
  - This test is primarily a regression guard for group resolution semantics in `useradd -G`.
  - If failures occur, inspect `data/group` and `data/gshadow` first to distinguish parser/lookup bugs from fixture mismatch.

