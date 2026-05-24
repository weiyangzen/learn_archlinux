# Research: sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/groupmod.test

Source group: `group-006267-6415cc033517`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/config.txt`

- **Purpose**
  - Defines initial test fixture state for a group entry: `group foo, GID 1000`.
  - Supplies input assumptions for the paired `groupmod` test case.

- **Important symbols / configuration**
  - `foo`: original group name under test.
  - `1000`: existing GID that should remain unchanged after rename.

- **Dependencies**
  - Consumed indirectly by shared test harness helpers (`save_config` / `change_config`) in the shell test.

- **Integration role**
  - Acts as declarative precondition data for scenario “rename group while keeping same GID.”

- **Risks**
  - Minimal fixture can hide edge cases (membership lists, duplicate names/GIDs, system groups).
  - If fixture parsing format changes in harness, this file may silently stop applying as intended.

- **Study notes**
  - This case isolates one behavior: name mutation with stable numeric identity.
  - Useful baseline before testing conflicting GIDs or occupied target names.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/29_groupmod_-g_same_gid_new_name/groupmod.test`

- **Purpose**
  - End-to-end regression test proving `groupmod` can rename a group (`foo` → `bar`) while explicitly reusing the same GID (`-g 1000`).

- **Important symbols / configuration**
  - `set -e`: abort on first failing command.
  - `log_start`, `log_status`: structured test logging.
  - `save_config` / `change_config` / `restore_config`: harness lifecycle for backing up, injecting, and restoring account DB files.
  - `trap '... restore_config' 0`: guarantees cleanup on exit/failure.
  - Core command: `groupmod -n bar -g 1000 foo`.
  - Validation checks:
    - `/etc/passwd` vs `config/etc/passwd` (expected unchanged)
    - `/etc/group` vs `data/group` (expected renamed group)
    - `/etc/shadow` vs `config/etc/shadow` (expected unchanged)
    - `/etc/gshadow` vs `data/gshadow` (expected renamed group metadata)

- **Dependencies**
  - Shell environment (`/bin/sh`), `groupmod` binary from shadow tools.
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Comparator utility: `../../../common/compare_file.pl`.
  - Test data directories: `config/` and `data/`.

- **Integration role**
  - Part of `shadow` grouptools suite; verifies account database consistency across all relevant files after a specific `groupmod` operation.
  - Confirms that explicit `-g` equal to current GID does not cause unintended side effects.

- **Risks**
  - Message says “Check the passwd file...” while operation is group-focused; could mislead readers (though check is valid for non-regression).
  - Test assumes deterministic file ordering/formatting in generated `/etc/group` and `/etc/gshadow`.
  - No explicit assertion of unchanged supplemental memberships beyond full-file comparison expectations.

- **Study notes**
  - Good example of harness pattern in this suite: setup → operation → file-level golden comparisons → cleanup.
  - The strongest signal here is cross-file invariance: only group-name-bearing files should change.

