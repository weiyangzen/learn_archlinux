# Research: sources/base-system/shadow/tests/grouptools/groupmod/03_groupmod_change_gid_no_gshadow_group/groupmod.test

Source group: `group-006169-d30f37e16a31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/03_groupmod_change_gid_no_gshadow_group/config.txt`

**Purpose**
- Declares initial fixture state for this test case: a group `foo` with GID `1000`.

**Important symbols/configuration**
- `group foo, GID 1000`: key input datum used by the test harness when building temporary `/etc/*` files.

**Dependencies**
- Indirectly consumed by shared test framework scripts (`common/config.sh` via `change_config`), not executed directly.

**Integration role**
- Provides the baseline identity data that `groupmod.test` mutates (`1000 -> 1001`) and then validates.

**Risks / caveats**
- Minimal context in this file alone; behavior depends on how `change_config` interprets this line format.
- “no gshadow group” scenario is implied by test naming, not explicit in this file content.

**Study notes**
- Treat as declarative fixture input, not authoritative system config.
- Confirm parser rules in `common/config.sh` if extending this format.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/03_groupmod_change_gid_no_gshadow_group/groupmod.test`

**Purpose**
- End-to-end regression test ensuring `groupmod -g` can change a group’s GID even in a “no gshadow group” case.

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- `save_config` / `restore_config` / `change_config`: shared harness lifecycle for sandboxing `/etc` state.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on exit unless cleared.
- Core mutation: `groupmod -g 1001 foo`.
- Validation checks:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `compare_file.pl config/etc/shadow /etc/shadow`
  - `compare_file.pl config/etc/gshadow /etc/gshadow`

**Dependencies**
- Shell + `groupmod` binary.
- Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Comparator utility: `../../../common/compare_file.pl`.
- Expected fixture outputs under `config/` and `data/`.

**Integration role**
- Part of Shadow’s grouptools test suite; validates that only expected files change (notably `/etc/group`) and unrelated auth files remain stable.

**Risks / caveats**
- Strongly coupled to fixture files and shared harness behavior; path/layout changes can break test without product regression.
- The check message says “passwd file” but compares `/etc/passwd` against `config/etc/passwd`; correctness depends entirely on expected fixture maintenance.
- Cleanup relies on trap management; early script edits could accidentally bypass `restore_config`.

**Study notes**
- Good example of “mutate then full-file compare” style.
- To understand “no gshadow group” semantics, inspect sibling test data and harness-generated `gshadow` expectations.

