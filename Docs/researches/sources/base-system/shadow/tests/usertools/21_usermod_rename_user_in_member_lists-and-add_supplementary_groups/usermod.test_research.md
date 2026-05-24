# Research: sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/usermod.test

Source group: `group-007390-b236885449ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/config.txt`

### Purpose
Defines the initial account/group state used by this `usermod` regression scenario, especially mixed membership/admin entries across `/etc/group` and `/etc/gshadow`.

### Important symbols / configuration
- Commented credentials:
  - root password marker: `rootF00barbaz`
  - test user password marker: `myuserF00barbaz`
- Test user state is expressed in prose for user `foo`:
  - Member in `users` only via `/etc/group`
  - Member in `tty` only via `/etc/gshadow`
  - Member in `floppy`
  - Admin of `disk`
  - Admin + member of `fax`
  - Admin + member of `cdrom` only via `/etc/gshadow`

### Dependencies
- Consumed indirectly by test harness helpers (`change_config` from `../../common/config.sh`) to materialize `/etc/{passwd,group,shadow,gshadow}` fixture state.

### Integration role
- Establishes edge-case coverage for split/inconsistent membership/admin representation between group databases before rename+supplementary-group modification.

### Risks
- If fixture import logic diverges from these prose expectations, assertions in `usermod.test` may fail for the wrong reason.
- Password comments are metadata only; if assumed to be active credentials, debugging can be misleading.

### Study notes
- This fixture is specifically designed to verify rename propagation into both member and admin lists across both group backends, including one-file-only entries.


## FILE: `sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/usermod.test`

### Purpose
Executes and validates a `usermod` operation that both renames user `foo` to `foo2` and appends supplementary groups, ensuring the new login name is used consistently in group member/admin lists.

### Important symbols / configuration
- Shell controls:
  - `set -e` for fail-fast execution.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup + failure logging on exit.
- Harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Main action:
  - `usermod -l foo2 -a -G bin,daemon foo`
- Verification:
  - `../../common/compare_file.pl` against expected fixtures:
    - `data/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `data/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`
- Success path explicitly logs success, restores config, and clears trap.

### Dependencies
- External command: `usermod` (shadow user tools).
- Common test framework functions:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Perl comparator script and expected data files under local `data/`.

### Integration role
- Regression test in shadow’s usertools suite, validating combined behavior of:
  1. login rename (`-l`)
  2. additive supplementary-group update (`-a -G`)
  3. consistency across passwd/group/shadow/gshadow outputs.

### Risks
- Highly environment-sensitive: directly manipulates `/etc/*`; requires isolated test environment.
- Cleanup depends on trap/restore behavior; interrupted runs could leave modified system files.
- `set -e` can mask intermediate context unless logs are sufficient.

### Study notes
- Key behavioral assertion is not just rename, but that post-rename group additions target `foo2` semantics rather than stale `foo`.
- Full-file comparisons imply strict expected formatting/content, catching subtle backend update regressions.

