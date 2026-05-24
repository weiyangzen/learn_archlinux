# Research: sources/base-system/shadow/tests/grouptools/gpasswd/12_gpasswd_change_member_list-no_shadow_group/gpasswd.test

Source group: `group-005790-4156654a7efa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/12_gpasswd_change_member_list-no_shadow_group/config.txt`

**Purpose**
- Defines baseline test account/password context and initial membership state for the `gpasswd` scenario where a group member list is rewritten.

**Important symbols / configuration**
- Comments document test credentials:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Declares initial identity state: `user foo, in group users`.

**Dependencies**
- Consumed indirectly by the shared test harness (`change_config`/`save_config` workflow in common scripts), not executed itself.

**Integration role**
- Serves as scenario metadata + expected precondition for the test case directory `12_gpasswd_change_member_list-no_shadow_group`.
- Aligns with later assertions that compare final `/etc/*` files against fixtures after member changes.

**Risks**
- Credential comments can drift from actual fixture content if updated manually.
- Human-readable statement (“user foo, in group users”) is not machine-validated by this file alone.

**Study notes**
- This file is declarative context, not authoritative state enforcement; real checks occur via file comparisons in the test script.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/12_gpasswd_change_member_list-no_shadow_group/gpasswd.test`

**Purpose**
- End-to-end functional test ensuring `gpasswd -M root,daemon users` correctly rewrites group membership while preserving other account files.

**Important symbols / configuration**
- `set -e`: abort on first failing command.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `change_config` / `restore_config`: test harness state isolation and rollback.
- Trap on exit:
  - Initially: `trap 'log_status "$0" "FAILURE"; restore_config' 0` for failure-safe cleanup.
  - Cleared at end after success.
- Core operation: `gpasswd -M root,daemon users`.
- Assertions via `../../../common/compare_file.pl` against:
  - `config/etc/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shell environment and executable `gpasswd`.
- Shared test libs: `../../../common/config.sh`, `../../../common/log.sh`.
- Comparator utility: `../../../common/compare_file.pl`.
- Fixture files under local `config/` and `data/`.

**Integration role**
- Part of shadow’s grouptools test matrix; validates member-list mutation behavior in the “no_shadow_group” scenario.
- Confirms both targeted mutation (`group`/`gshadow`) and non-regression on unrelated auth files (`passwd`/`shadow`).

**Risks**
- Operates on `/etc/*`; safety depends entirely on harness correctly sandboxing/swapping configs.
- Relative paths assume fixed directory layout; brittle if test tree is reorganized.
- `set -e` can obscure which compare step failed unless logs are reviewed.

**Study notes**
- Test title says “(2 -> 2 groups)”, matching semantic replacement of member list size.
- Strong pattern for future tests: perform one mutation, then assert complete file-level state across all relevant account databases.

