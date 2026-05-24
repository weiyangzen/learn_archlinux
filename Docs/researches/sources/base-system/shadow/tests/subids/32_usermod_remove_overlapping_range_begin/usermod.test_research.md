# Research: sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/usermod.test

Source group: `group-007102-2f3020e2a178`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/config.txt`

**Purpose**
- Declares the initial account/group topology for test user `foo`, including deliberately inconsistent membership/admin state across `/etc/group` vs `/etc/gshadow`.
- Provides fixture metadata for the test directory so account DB edge cases are present while subid ranges are modified.

**Important symbols / configuration**
- Repeated `user foo` lines encode distinct cases:
  - membership only in `/etc/group` (`users`)
  - membership only in `/etc/gshadow` (`tty`)
  - normal membership (`floppy`)
  - group admin only (`disk`)
  - admin + member (`fax`)
  - admin + member only in `/etc/gshadow` (`cdrom`)
- This mix stresses NSS file consistency handling while running `usermod` subid edits.

**Dependencies**
- Consumed indirectly by test harness helpers (`change_config`/fixture setup in common scripts), not by shell logic directly in `usermod.test`.

**Integration role**
- Acts as declarative input for generated `config/etc/{group,gshadow,...}` state used before assertions.
- Ensures subuid/subgid operations are validated without regressing unrelated account/group records.

**Risks**
- If fixture parsers interpret these lines differently, expected `/etc/group`/`/etc/gshadow` state may diverge and cause false failures.
- Cross-file-only entries are fragile if tooling normalizes/group-syncs automatically.

**Study notes**
- Read alongside expected files under `config/etc/` to see how each line maps to concrete group/gshadow entries.
- Useful pattern for testing behavior under partially inconsistent account databases.

---

## FILE: `sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/usermod.test`

**Purpose**
- End-to-end regression test: verifies `usermod` can remove **partial** subuid/subgid ranges that overlap the **beginning** of existing ranges.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `save_config` / `change_config` / `restore_config`: snapshot, apply fixture, restore system files.
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - guarantees cleanup and failure logging on premature exit.
- Core command under test:
  - `usermod -V 10000-100000 -W 5000-109998 -V 110000-209998 foo`
  - `-V` targets subuid removals; `-W` targets subgid removals; multiple `-V` flags test multi-range deletion.
- Validation via `../../common/compare_file.pl` against:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - `/etc/subuid`, `/etc/subgid`

**Dependencies**
- Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`
- Comparator utility: `../../common/compare_file.pl`
- Expected fixture outputs: `config/etc/*`, `data/subuid`, `data/subgid`
- Runtime dependency on `usermod` behavior from shadow tools.

**Integration role**
- Part of shadow test suite’s subid coverage.
- Confirms subid-range mutation does not corrupt primary account/group/shadow databases.
- Complements other overlap-position cases (begin/middle/end) in similar directories.

**Risks**
- Test assumes exact file formatting/content; benign formatting changes can fail comparisons.
- Requires controlled environment where `/etc/*` is test-isolated by harness; unsafe harness behavior could affect host files.
- Hard-coded ranges can become stale if fixture baselines change.

**Study notes**
- Main invariant: only targeted subid/subgid segments are removed; identity/group/shadow files remain as expected.
- The dual `-V` invocation is key for studying cumulative subuid range edits in one command.

