# Research: sources/base-system/shadow/tests/subids/24_usermod_create_subids_overlapping_ranges/usermod.test

Source group: `group-007070-a5ea7f247093`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/24_usermod_create_subids_overlapping_ranges/config.txt`

- **Purpose**: Defines the account/group fixture assumptions for test case `24_usermod_create_subids_overlapping_ranges`.
- **Important symbols/configuration**:
  - User `foo` exists with intentionally uneven group metadata across `/etc/group` vs `/etc/gshadow`.
  - Cases include:
    - membership only in `/etc/group` (`users`)
    - membership/admin only in `/etc/gshadow` (`tty`, `cdrom`)
    - normal membership/admin combinations (`floppy`, `disk`, `fax`)
- **Dependencies**: Consumed by shared test setup logic (`change_config`/fixtures), not executable itself.
- **Integration role**: Provides edge-condition identity/group state so `usermod` subid operations are validated without regressing group/shadow consistency.
- **Risks**:
  - If setup scripts don’t faithfully materialize these asymmetries, test meaning changes.
  - Real systems may normalize group/gshadow differently, causing portability surprises.
- **Study notes**:
  - This file is a scenario description, not expected-output data.
  - Useful to read alongside generated `config/etc/group` and `config/etc/gshadow` fixtures to confirm exact representation.

## FILE: `sources/base-system/shadow/tests/subids/24_usermod_create_subids_overlapping_ranges/usermod.test`

- **Purpose**: Verifies `usermod` behavior when creating multiple subordinate UID/GID ranges with overlaps/adjacency/repetition.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh` and `. ../../common/log.sh`: shared harness functions (`save_config`, `change_config`, `restore_config`, logging).
  - `trap '... restore_config' 0`: ensures cleanup on exit/failure.
  - Core command:
    - `usermod -v ... -w ... foo`
    - `-v` supplies subuid ranges, `-w` supplies subgid ranges.
    - Inputs include overlapping and contiguous ranges (for example `100000-100501` with `100500-101501`, and repeated `100000-*` usage).
  - Post-checks compare `/etc/{passwd,group,shadow,gshadow,subuid,subgid}` against fixture files via `../../common/compare_file.pl`.
- **Dependencies**:
  - Shadow test harness scripts and Perl comparator.
  - Fixture tree under `config/` and `data/`.
  - Requires privileged/system-level test environment where modifying `/etc/*` is allowed.
- **Integration role**:
  - Regression coverage in `tests/subids` for subid allocation semantics under non-trivial range input.
  - Confirms user/group databases remain unchanged while only subid files reflect expected results.
- **Risks**:
  - Sensitive to exact output ordering/normalization policy in `/etc/subuid` and `/etc/subgid`.
  - Environment contamination risk if trap/restore fails.
  - Behavior may differ across distro patches of `shadow` utilities.
- **Study notes**:
  - Inspect `data/subuid` and `data/subgid` to infer intended merge/canonicalization rule.
  - Review `change_config` implementation to understand how `foo` and group edge cases are instantiated before running `usermod`.


