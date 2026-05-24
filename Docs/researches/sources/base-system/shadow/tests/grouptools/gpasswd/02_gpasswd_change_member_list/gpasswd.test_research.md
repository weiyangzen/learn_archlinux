# Research: sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/gpasswd.test

Source group: `group-005750-1b72073202a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/config.txt`

**Purpose**
- Defines test fixture assumptions for the `gpasswd` member-list change case (removing all members from a group).

**Important symbols / configuration**
- Comments document credential context:
  - root password: `rootF00barbaz`
  - user password: `myuserF00barbaz`
- Declares initial state: `user foo, in group users`.
- Indicates no testsuite password is set.

**Dependencies**
- Consumed indirectly by the test harness/scripts in this case directory (not executable itself).
- Works with companion expected-output files (`data/group`, `data/gshadow`, and `config/etc/*` used by test script).

**Integration role**
- Acts as human-readable fixture metadata for the scenario “2 -> 0 groups” (title in test script), specifically validating behavior when membership list is cleared.

**Risks**
- Drift risk: if real fixture setup changes but this text is not updated, readers may misinterpret expected preconditions.
- Security hygiene risk: plaintext password hints in repo comments (even for test-only context).

**Study notes**
- Treat as documentation, not authoritative runtime config.
- Validate actual fixture state from files compared in the test (`config/etc/*`, `data/*`) when behavior seems inconsistent.

---

### `sources/base-system/shadow/tests/grouptools/gpasswd/02_gpasswd_change_member_list/gpasswd.test`

**Purpose**
- End-to-end test ensuring `gpasswd -M "" users` can clear a group’s member list and only expected account/group databases change.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`
  - `change_config`
  - `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Core operation under test:
  - `gpasswd -M "" users`
- Verification steps via:
  - `../../../common/compare_file.pl` against:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `data/group`
    - `/etc/shadow` vs `config/etc/shadow`
    - `/etc/gshadow` vs `data/gshadow`

**Dependencies**
- Runtime tools: `sh`, `gpasswd`, Perl script `compare_file.pl`.
- Harness functions from shared `common` scripts.
- Expected fixture files under local `config/` and `data/`.

**Integration role**
- One scenario in shadow’s grouptools/gpasswd suite, validating member-removal semantics and file-level side effects.
- Enforces regression guard that passwd/shadow stay unchanged while group/gshadow match expected updates.

**Risks**
- Test mutates `/etc/*`; correctness depends on reliable `save_config/restore_config`.
- `trap ... 0` runs on shell exit; if helper scripts are broken, cleanup may fail and pollute environment.
- Exact file comparison can be brittle if unrelated formatting/order differences occur.

**Study notes**
- This test is stateful/system-level, not unit-level.
- To debug failures, inspect diffs from `compare_file.pl` outputs first, then confirm initial fixture setup applied by `change_config`.

