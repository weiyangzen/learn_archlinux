# Research: sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/usermod.test

Source group: `group-007058-317ba433b543`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/config.txt`

**Purpose**
- Defines the initial identity/group-state fixture for test user `foo` before running `usermod` subuid-range creation.
- Focuses on mixed membership/admin records across `/etc/group` and `/etc/gshadow`, including intentionally split definitions.

**Important symbols / configuration**
- `user foo` appears with:
  - Group membership only in `/etc/group` (`users`).
  - Group membership/admin only in `/etc/gshadow` (`tty`, `cdrom`).
  - Regular membership (`floppy`).
  - Admin-only (`disk`).
  - Admin+member (`fax`).
- This matrix is likely used to ensure unrelated group metadata is preserved while subuid state changes.

**Dependencies**
- Consumed by shared test setup logic (`change_config` from common test helpers) to materialize `/etc/{passwd,group,shadow,gshadow}` fixture state.

**Integration role**
- Baseline input for `usermod.test`; expected outputs later compare that core account/group files remain unchanged while `/etc/subuid` changes.

**Risks / edge cases**
- Asymmetric `/etc/group` vs `/etc/gshadow` entries are brittle and intentional; future cleanup scripts might “normalize” them and accidentally break test intent.
- Human readers may misinterpret this as invalid config rather than a compatibility stress case.

**Study notes**
- Treat this file as behavioral fixture, not documentation of recommended system state.
- Cross-check expected `config/etc/group` and `config/etc/gshadow` snapshots when investigating regressions.

---

### `sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/usermod.test`

**Purpose**
- End-to-end regression test: verifies `usermod -v 100000-100500 foo` creates a subuid range without mutating unrelated account/group/shadow files.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- Sources:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup/failure reporting.
- Core operation:
  - `usermod -v 100000-100500 foo`
- Assertions via `../../common/compare_file.pl`:
  - Unchanged: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`
  - Changed as expected: `/etc/subuid` matches `data/subuid`.

**Dependencies**
- Shadow test harness common scripts and Perl comparator.
- System/user-management binaries (`usermod`) and writable test-isolated `/etc/*` context from harness.
- Expected fixture files under `config/etc/*` and `data/subuid`.

**Integration role**
- Part of subids test suite validating that `usermod` subuid allocation is scoped to `/etc/subuid` only.
- Guards against regressions where subuid operations accidentally touch group/shadow data or subgid mappings.

**Risks / edge cases**
- Range semantics (`100000-100500`) rely on tool parsing and policy; if implementation changes (inclusive bounds, normalization), expected file may drift.
- Test assumes deterministic ordering/formatting in output files; non-functional formatting changes can cause false negatives.
- Trap on `EXIT` (`0`) correctly restores config, but debugging failures may require preserving state manually.

**Study notes**
- When failures occur, inspect diff outputs from `compare_file.pl` first to classify: mutation leak vs expected snapshot drift.
- This test is strong for non-regression on side effects, but only covers one user/range scenario; complementary tests should exercise collisions, existing ranges, and invalid ranges.

