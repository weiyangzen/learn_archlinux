# Research: sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/usermod.test

Source group: `group-007098-32a3e2ce4930`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config.txt`

**Purpose**
- Test fixture description of user/group state for `foo`, including intentional `/etc/group` vs `/etc/gshadow` asymmetries.

**Important symbols / configuration**
- Declarative lines encode expected membership/admin relationships:
  - `foo` in `users` only in `/etc/group`
  - `foo` in `tty` only in `/etc/gshadow`
  - `foo` member of `floppy`
  - `foo` admin of `disk`
  - `foo` admin+member of `fax`
  - `foo` admin+member of `cdrom` only in `/etc/gshadow`
- This suggests the test stresses split-brain group metadata handling, not just subid files.

**Dependencies**
- Consumed indirectly by test harness setup (`change_config` from shared scripts likely materializes these fixtures into `/etc/*`).

**Integration role**
- Defines the baseline account/group topology that must remain stable after `usermod -V/-W` when ranges are outside existing subid allocations.

**Risks**
- If parser/setup mishandles “only in /etc/group|/etc/gshadow” conditions, unrelated group files may drift and mask the real subid behavior under test.
- Human-readable fixture text (not executable assertions) can diverge from actual `config/etc/*` golden files.

**Study notes**
- Cross-check this narrative fixture against `config/etc/group` and `config/etc/gshadow` to confirm one-sided entries are truly represented.


## `sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/usermod.test`

**Purpose**
- Regression test: verify `usermod` does **not** remove `/etc/subuid` and `/etc/subgid` ranges when requested removal ranges are outside existing ranges.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- Shared harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `usermod -V 1000-99999 -W 110000-199999 foo`
- Assertions via `../../common/compare_file.pl` against:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - `/etc/subgid`, `/etc/subuid`
- Success path logs `SUCCESS`, restores config, clears trap.

**Dependencies**
- System `usermod` behavior (shadow tools).
- Perl comparator script and common test harness functions.
- Prebuilt expected fixtures under `config/etc/*` and `data/sub{uid,gid}`.

**Integration role**
- Part of `shadow/tests/subids` suite validating non-destructive semantics for subid range removal.
- Also guards against collateral mutations in primary account/group databases.

**Risks**
- Runs against real `/etc/*`; safety depends entirely on harness isolation/restore correctness.
- Exact range boundary semantics are assumed by test; implementation changes in `usermod` parsing could cause brittle failures.
- No explicit output/content checks beyond file equality, so nuanced warning behavior is untested.

**Study notes**
- Compare with neighboring subids tests (inside-range, overlap, partial overlap) to map full `-V/-W` expected matrix.
- Inspect `data/subuid` and `data/subgid` to verify “outside range” precondition concretely.

