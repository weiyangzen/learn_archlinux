# Research: sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/usermod.test

Source group: `group-007086-c6364bcef7fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/config.txt`

**Purpose**
- Describes the pre-test account/group state for user `foo`, including deliberately split membership/admin records across `/etc/group` and `/etc/gshadow`.

**Important symbols/configuration**
- `foo` membership/admin cases covered:
- Member in `users` only via `/etc/group`.
- Member in `tty` only via `/etc/gshadow`.
- Member in `floppy`.
- Admin of `disk`.
- Admin+member of `fax`.
- Admin+member of `cdrom`, but only in `/etc/gshadow`.
- This matrix exercises edge cases where group and gshadow are not perfectly symmetric.

**Dependencies**
- Consumed by the test harness setup (`change_config` path in shared test helpers) to seed `/etc/group` and `/etc/gshadow` test fixtures.

**Integration role**
- Provides baseline identity/group metadata so the subid-range mutation test can verify `usermod` changes do not corrupt unrelated account/group state.

**Risks**
- If fixture import logic differs from the assumptions here, expected post-test file comparisons may fail for reasons unrelated to subid logic.
- Asymmetric group/gshadow entries can hide parser/normalization assumptions in helper scripts.

**Study notes**
- This fixture is intentionally about account integrity during subid edits, not only subuid/subgid content.
- Pay attention to “only in …” cases; they are likely regression guards for historical shadow/group sync behavior.

---

## `sources/base-system/shadow/tests/subids/28_usermod_remove_range_partial_begin/usermod.test`

**Purpose**
- End-to-end regression test validating that `usermod` can remove *partial* subuid/subgid ranges when lower boundaries match (`partial_begin` scenario).

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `change_config` / `restore_config`: fixture lifecycle from shared helpers.
- `trap '...restore_config' 0`: guarantees cleanup on exit/failure.
- Core operation:
  - `usermod -V 100000-105999 -W 200000-200000 -V 200000-209998 foo`
- Verification:
  - `compare_file.pl` checks exact expected contents of:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

**Dependencies**
- Shell + shadow utilities (`usermod` with `-V/-W` support).
- Shared test helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - `../../common/compare_file.pl`
- Expected fixture outputs in local `config/` and `data/`.

**Integration role**
- Fits into shadow’s subids test suite as a boundary-focused case ensuring range subtraction logic is correct while preserving other account databases unchanged.

**Risks**
- Assumes deterministic file formatting/order; harmless formatting differences could fail `compare_file.pl`.
- Multiple `-V` options in one invocation depend on exact CLI semantics of the tested `usermod` build.
- Any failure before final success path relies on trap cleanup correctness.

**Study notes**
- This test couples functional mutation (`usermod`) with full-file integrity checks, which increases regression coverage.
- The name `remove_range_partial_begin` suggests the removed interval starts at an existing range’s lower bound and trims from the front.

