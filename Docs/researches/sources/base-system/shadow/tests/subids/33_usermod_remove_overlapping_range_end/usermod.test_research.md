# Research: sources/base-system/shadow/tests/subids/33_usermod_remove_overlapping_range_end/usermod.test

Source group: `group-007106-3455be19576e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/33_usermod_remove_overlapping_range_end/config.txt`

**Purpose**
- Scenario fixture describing user/group state for `foo`, including intentionally inconsistent membership/admin records across `/etc/group` vs `/etc/gshadow`.

**Important symbols / configuration**
- Entries encode edge conditions:
  - Membership only in `/etc/group` (`users`)
  - Membership only in `/etc/gshadow` (`tty`)
  - Admin-only group (`disk`)
  - Admin+member groups (`fax`)
  - Admin+member only in `/etc/gshadow` (`cdrom`)
- This mixed state likely stresses account/group file consistency handling during test setup.

**Dependencies**
- Consumed by the surrounding test harness (via shared setup scripts), not directly by shell commands in this file.

**Integration role**
- Acts as declarative precondition data for the test case directory; supports reproducing a specific account/group topology before `usermod` subid operations.

**Risks**
- Cross-file inconsistency is intentional but can make failures ambiguous (group metadata issues vs subid logic).
- If harness parsing rules change, these plain-text semantics may silently drift.

**Study notes**
- Verify how `change_config` maps this file into real `/etc/{group,gshadow}` state in `../../common/config.sh`.
- Correlate with expected `config/etc/*` snapshots to confirm intended normalization behavior.

---

### `sources/base-system/shadow/tests/subids/33_usermod_remove_overlapping_range_end/usermod.test`

**Purpose**
- Regression/integration test asserting `usermod` can remove **partial** `subuid/subgid` ranges when removal overlaps the **upper end** of existing ranges.

**Important symbols / configuration**
- `set -e`: fail-fast on command errors.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: always restore config and mark failure unless cleared.
- Harness calls: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Core action:
  - `usermod -V 100001-109999 -W 105000-120000 -V 209999-210001 foo`
  - From test description/text, `-V/-W` are used for subid range removals (inference from context).
- Validation: byte-level comparisons of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` against expected fixtures.

**Dependencies**
- Shell + root-capable test environment.
- `usermod` binary (shadow suite build/install under test).
- Shared scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Fixture files under `config/etc/*` and `data/{subuid,subgid}`.

**Integration role**
- One case in `tests/subids` validating range-end overlap trimming behavior and ensuring no unintended mutation of non-subid account files.

**Risks**
- Environment-sensitive: requires writable real `/etc/*` in test sandbox/chroot.
- Exact-file comparison is strict; harmless formatting/order changes can fail test.
- Trap-on-exit pattern reports failure by default; success path must reach `trap '' 0` (already done correctly).

**Study notes**
- Read expected `data/subuid` and `data/subgid` to capture exact overlap-removal semantics.
- Check neighboring `tests/subids/33_*` cases for boundary matrix coverage (start overlap, full overlap, disjoint ranges).

