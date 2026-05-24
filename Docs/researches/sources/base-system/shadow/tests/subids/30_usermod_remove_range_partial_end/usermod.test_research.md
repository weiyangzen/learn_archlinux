# Research: sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/usermod.test

Source group: `group-007094-24c38e8c68f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/config.txt`

**Purpose**
- Declares the synthetic account/group state for test user `foo`, including intentionally inconsistent entries between `/etc/group` and `/etc/gshadow`.

**Important symbols/configuration**
- `foo` appears in multiple group relationship modes:
  - member only in `users` (`/etc/group` only)
  - member only in `tty` (`/etc/gshadow` only)
  - member in `floppy`
  - admin of `disk`
  - admin+member of `fax`
  - admin+member of `cdrom` (`/etc/gshadow` only)
- These lines define edge-case group metadata consistency conditions for the fixture.

**Dependencies**
- Consumed by shared test setup helpers (via `change_config` path in the test harness), not by `usermod` directly.

**Integration role**
- Provides baseline identity/group topology so subid-range mutation can be tested without accidentally masking regressions in account/group file handling.

**Risks**
- Mixed `/etc/group` vs `/etc/gshadow` presence is deliberate; if future maintainers “normalize” this file, coverage for split-database edge cases may be lost.

**Study notes**
- This fixture is about preserving/validating ancillary account files while testing subuid/subgid edits, not about group semantics themselves.

---

## FILE: `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/usermod.test`

**Purpose**
- Verifies `usermod` can remove **partial** subuid/subgid ranges when removal boundaries align with the upper end of existing ranges.

**Important symbols/configuration**
- `set -e`: fail-fast shell behavior.
- Harness includes:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core operation:
  - `usermod -V 100001-109999 -W 105000-109999 -V 209999-209999 foo`
  - Uses repeated `-V` (subuid removals) and `-W` (subgid removal).
- Validation:
  - `../../common/compare_file.pl` against expected snapshots for:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
    - `/etc/subgid`, `/etc/subuid`

**Dependencies**
- Relies on test framework scripts in `tests/common/`.
- Requires functional `usermod` binary and permission/context to modify system-style account files in test environment.
- Uses Perl comparator script for exact file matching.

**Integration role**
- Part of Shadow’s subids regression suite ensuring range-splitting/removal logic works and only intended files change.
- Also checks non-subid account databases remain exactly as expected after operation.

**Risks**
- Echo text and command differ: message mentions `-V 209998-209999`, executed command is `-V 209999-209999`; this can mislead debugging.
- Exact-file comparisons are brittle if unrelated formatting/output behavior changes.
- Cleanup depends on trap + restore; abrupt external interruption could still leave state dirty.

**Study notes**
- Key behavior under test is boundary-sensitive trimming of ranges, especially end-aligned partial removals.
- Multi-file post-checks indicate this test guards both correctness of subid mutation and absence of collateral edits.

