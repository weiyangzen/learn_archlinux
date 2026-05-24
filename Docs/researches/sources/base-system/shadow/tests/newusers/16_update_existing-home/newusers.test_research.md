# Research: sources/base-system/shadow/tests/newusers/16_update_existing-home/newusers.test

Source group: `group-006658-bab02d48f272`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/16_update_existing-home/config.txt`
- **Purpose:** Declares the initial fixture state for this test case: user `foo` already exists with known password `fooPass`.
- **Important symbols/configuration:** Plain-text scenario description only; no executable directives in this file.
- **Dependencies:** Consumed by the surrounding shadow test harness (external to this snippet) to prepare `/etc/passwd`/`/etc/shadow` baseline before `newusers.test` runs.
- **Integration role:** Establishes the “update existing user” precondition so the test validates mutation behavior instead of creation behavior.
- **Risks:** If harness parsing rules change (or this text drifts from fixture data files), test intent can silently mismatch actual setup.
- **Study notes:** Treat this as metadata for fixture orchestration, not as standalone logic.

### FILE: `sources/base-system/shadow/tests/newusers/16_update_existing-home/newusers.test`
- **Purpose:** End-to-end shell test verifying `newusers` updates an existing user and correctly handles home-directory creation/content while preserving expected account database state.
- **Important symbols/configuration:**
  - `set -e`: fail fast on command errors.
  - Sourced helpers: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Trap flow: initial failure trap restores config; later trap also removes `/tmp/test-newusers`; final success clears trap with `trap '' 0`.
  - Core action: `newusers data/newusers.list`.
  - Assertions via `../../common/compare_file.pl` against expected `data/passwd`, `config/etc/group`, `data/shadow`, `config/etc/gshadow`.
  - Home-content assertion: `stat ... | sort > tmp/home_ls-a` then `diff` with `data/home_ls-a`.
- **Dependencies:** `newusers` binary; Perl comparator script; GNU-ish `stat --printf`; writable `/tmp`; fixture files under `data/` and `config/`; shell utilities (`diff`, `sort`, `rm`, `mkdir`, `test`).
- **Integration role:** Regression guard in shadow’s `newusers` test suite for update semantics on existing users, especially filesystem side effects (home directory presence and ownership/entries).
- **Risks:**
  - Uses fixed path `/tmp/test-newusers`; concurrent runs may collide.
  - `stat` output format can vary across platforms/non-GNU environments.
  - Hidden-file globbing (`/tmp/test-newusers/.*`) may be shell-sensitive but stderr is suppressed.
  - Reliance on exact `/etc/*` fixture comparisons can be brittle if unrelated defaults vary.
- **Study notes:**
  - Test validates both account DB files and filesystem artifacts, making it broader than a pure passwd/shadow update test.
  - Trap replacement is intentional: once home dir is created, cleanup responsibility expands to remove it on failure.

