# Research: sources/base-system/shadow/tests/usertools/usermod/03_usermod-p_no_shadow_entry_but_shadow_enabled/usermod.test

Source group: `group-008025-79fc86315285`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `sources/base-system/shadow/tests/usertools/usermod/03_usermod-p_no_shadow_entry_but_shadow_enabled/config.txt`

- **Purpose**
  - Declares initial fixture users for this test case: `foo` (UID 1000) and `foo2` (UID 1001).
  - Supports a scenario where `foo` exists in passwd data but is expected to lack a corresponding shadow entry (implied by test name and later checks).

- **Important symbols/configuration**
  - Plain fixture lines:
    - `user foo exists, UID 1000`
    - `user foo2 exists, UID 1001`
  - Minimal input: no groups/password hashes specified here; those are likely synthesized by shared fixture tooling.

- **Dependencies**
  - Consumed indirectly by test harness scripts from `../../../common/` (exact parser not shown in provided files).
  - Relies on broader test framework to materialize `/etc/*` test files from this declarative config.

- **Integration role**
  - Provides baseline account state before `usermod -p foopass foo` runs.
  - Ensures the test can validate behavior when shadow is enabled but user shadow entry is absent.

- **Risks**
  - Very terse fixture format can hide assumptions (default shell/home/groups).
  - If harness semantics change, this file may no longer produce the intended “no shadow entry” precondition.

- **Study notes**
  - Cross-check with generated `config/etc/passwd` and `data/shadow` fixtures to confirm how missing shadow entry is encoded.
  - Verify whether `foo2` is a control user or needed only to ensure multi-user file stability.

---

## `usermod.test` — `sources/base-system/shadow/tests/usertools/usermod/03_usermod-p_no_shadow_entry_but_shadow_enabled/usermod.test`

- **Purpose**
  - Regression/behavior test: `usermod -p` should work even if target user has no shadow entry while shadow support is enabled.
  - Verifies no unintended changes to unrelated account databases.

- **Important symbols/configuration**
  - `set -e`: fail fast on command errors.
  - Shared framework imports:
    - `. ../../../common/config.sh`
    - `. ../../../common/log.sh`
  - Lifecycle helpers:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Core action:
    - `usermod -p foopass foo`
  - Assertions via `../../../common/compare_file.pl` against:
    - `/etc/passwd` (`config/etc/passwd`)
    - `/etc/group` (`config/etc/group`)
    - `/etc/shadow` (`data/shadow`)
    - `/etc/gshadow` (`config/etc/gshadow`)

- **Dependencies**
  - External command: `usermod` from shadow user tools.
  - Perl comparator utility: `compare_file.pl`.
  - Test framework shell libs in `tests/common/`.
  - Expected fixture files under `config/` and `data/`.

- **Integration role**
  - Part of `usermod` test suite validating edge-case compatibility with incomplete shadow data.
  - Guards against regressions where `usermod` would incorrectly require an existing shadow entry.

- **Risks**
  - Uses literal `foopass`; behavior depends on how test environment handles password field writing (hashing vs literal storage expectations are hidden in fixtures).
  - Trap on `EXIT` (`0`) is robust, but relies on explicit `trap '' 0` cleanup at end; future edits could accidentally double-restore/log.
  - Test correctness depends heavily on fixture accuracy (`data/shadow` especially).

- **Study notes**
  - Inspect expected `data/shadow` to confirm whether `foo` is added, updated, or left absent after `usermod -p`.
  - Review `change_config` behavior to understand how “shadow enabled” is enforced in this test context.
  - Compare with neighboring `usermod` tests for contrasting behavior when shadow entry exists.

